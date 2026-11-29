"""Offline four-mode benchmark. Run directly to print aggregate measurements."""
import json
import sys
import unittest
from collections import Counter
from pathlib import Path
from time import perf_counter
from urllib.parse import urlsplit

import requests

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from catalog import load_sites
from discovery import directory, modes, run_profile
from http_workers import DnsFailure, NetworkPool

ITEMS = directory(load_sites(), False, False)
CASES = [
    ('GitHub', 'present', True), ('GitHub', 'missing', False),
    ('GitHub', 'generic', False), ('GitHub', 'wrong', False),
    ('GitHub', 'api_dns', True), ('GitLab', 'wrong', False),
    ('GitLab', 'present', True), ('GitLab', 'missing', False),
    ('GitHub', 'limited', None), ('GitHub', 'offline', None),
    ('YouTube', 'present', True), ('YouTube', 'redirect', None),
    ('mastodon.online', 'present', True), ('mastodon.online', 'remote', None),
]


class Fixture:
    session = NetworkPool.session

    def __init__(self, case):
        self.case = case

    def request(self, command):
        case = self.case
        if case == 'offline':
            raise requests.ConnectionError()
        res = requests.Response()
        res.url = command['url']
        host = urlsplit(res.url).hostname
        if host == 'api.github.com' and case == 'api_dns':
            raise DnsFailure()
        res.status_code = {'missing': 404, 'limited': 429, 'redirect': 302}.get(case, 200)
        res.headers['Content-Type'] = 'application/json'
        data = {}
        if host == 'api.github.com' and case in {'wrong', 'present'}:
            data = dict(login='other' if case == 'wrong' else 'fixture', id=12)
        if host in {'github.com', 'www.github.com'} and case in {'generic', 'wrong'}:
            res.status_code = 404
        if host == 'mastodon.online':
            data = dict(id='12', username='fixture', acct='fixture' if case == 'present' else 'fixture@remote.example',
                        url='https://mastodon.online/@fixture')
        if host == 'gitlab.com' and '/api/' in res.url:
            data = [dict(username='other' if case == 'wrong' else 'fixture', id=12)]
            if case == 'missing':
                res.status_code, data = 200, []
        res._content = json.dumps(data).encode()
        if host == 'www.youtube.com':
            res.headers['Content-Type'] = 'text/html'
            if case == 'redirect':
                res.headers['Location'] = '/signin'
            owner = dict(externalId='UC'+'x'*22, vanityChannelUrl=res.url)
            res._content = ('<script>var ytInitialData = '+json.dumps(dict(metadata=dict(channelMetadataRenderer=owner)))+';</script>').encode()
        return res


def measure(mode):
    counts, participation, statuses = Counter(), Counter(), {}
    started = perf_counter()
    for name, case, truth in CASES:
        if mode not in modes(ITEMS[name]):
            continue
        row = run_profile(mode, name, ITEMS[name], 'fixture', 5, Fixture(case), False)
        status = row['status']
        statuses[name, case] = status
        participation.update(s['provider'] for s in row.get('sources', [row]))
        if status in {'found', 'provider_match', 'possible'}:
            counts['TP' if truth is True else 'FP'] += 1
        elif status == 'not_found' and truth is not None:
            counts['TN' if not truth else 'FN'] += 1
        else:
            counts['unresolved'] += 1
        counts['verified'] += status == 'found'
    return counts, participation, statuses, round((perf_counter()-started)*1000)


class SearchMatrix(unittest.TestCase):
    def test_desktop_modes(self):
        for mode in ('sherlock', 'enhanced', 'maigret', 'deep'):
            counts, _, statuses, _ = measure(mode)
            self.assertEqual(counts['FP'], 0, mode)
            self.assertEqual(statuses['GitHub', 'missing'], 'not_found')
            self.assertEqual(statuses['GitLab', 'missing'], 'not_found')
            self.assertIn(statuses['GitLab', 'present'], {'found', 'provider_match'})
            self.assertEqual(statuses['GitLab', 'wrong'], 'inconclusive')
            self.assertNotEqual(statuses['GitHub', 'limited'], 'found')
            if mode == 'deep':
                self.assertEqual(statuses['GitHub', 'api_dns'], 'provider_match')
            if mode in {'deep', 'enhanced'}:
                self.assertEqual(statuses['YouTube', 'present'], 'found')
            if mode in {'deep', 'maigret'}:
                self.assertEqual(statuses['mastodon.online', 'remote'], 'inconclusive')


if __name__ == '__main__':
    for engine in ('sherlock', 'enhanced', 'maigret', 'deep'):
        totals, providers, _, ms = measure(engine)
        print(engine, dict(totals), dict(providers), ms, 'ms')
