"""Desktop providers. Sherlock owns its rules, request methods and verdicts."""
import re
from time import monotonic
from types import FunctionType, SimpleNamespace
from urllib.parse import urljoin, urlsplit

import requests
from http_workers import PublicSession, connection_status
from sherlock_project.notify import QueryNotify
from sherlock_project.result import QueryStatus

from evidence import GATE_PATH, GATE_TITLE, ProfileHead

HOST_LABEL = re.compile(r'[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?', re.I)


def sherlock_report(name, rule, username, timeout, network):
    from sherlock_project import sherlock as core
    urls = [rule.get('urlProbe', rule['url']).format(username), rule['url'].format(username)]
    with (network.session(urls) if network else PublicSession(urls)) as session:
        # Sherlock 0.16.2 has no session parameter. Bind only its session factory
        # per invocation. Its futures, request construction and verdict code are upstream.
        context = SimpleNamespace(session=lambda: session)

        original = core.sherlock
        check = FunctionType(original.__code__, {**original.__globals__, 'requests': context},
                             original.__name__, original.__defaults__, original.__closure__)
        return check(username, {name:rule}, QueryNotify(), timeout=timeout)[name]


def http_warning(response):
    code = response.status_code
    if code in {401,403,407,429,451} or response.headers.get('cf-mitigated','').lower() == 'challenge':
        return 'blocked'
    if code in {404,410}:
        return 'not_found'
    if code in {408,504}:
        return 'timed_out'
    if code >= 500:
        return 'error'
    if 300 <= code < 400 and GATE_PATH.search(urlsplit(urljoin(response.url,response.headers.get('Location',''))).path):
        return 'blocked'
    if 300 <= code < 400:
        return 'inconclusive'
    head = ProfileHead()
    if 'html' in response.headers.get('Content-Type','').lower():
        try:
            head.feed(response.text)
        except (ValueError, AssertionError):
            return 'inconclusive'
    if head.gated or GATE_PATH.search(urlsplit(response.url).path) or GATE_TITLE.search(head.title.strip()):
        return 'blocked'
    if 400 <= code < 500:
        return 'inconclusive'
    return None


def api_identity_matches(probe, response, username):
    """Require matching owner data for reviewed public API routes."""
    github = probe == 'https://api.github.com/users/' + username
    gitlab = probe == 'https://gitlab.com/api/v4/users?username=' + username
    if not (github or gitlab):
        return True
    if response.url != probe or response.status_code != 200:
        return False
    try:
        user = response.json()
    except (ValueError, RecursionError):
        return False
    if gitlab:
        user = user[0] if isinstance(user, list) and len(user) == 1 else None
    field = 'login' if github else 'username'
    return (isinstance(user, dict) and isinstance(user.get(field), str)
            and user[field].casefold() == username.casefold()
            and type(user.get('id')) is int and user['id'] > 0)


def sherlock_site(name, definition, username, timeout, network=None):
    started = monotonic()
    rule = dict(definition)
    profile = rule['url'].format(username)
    event = {'type':'result','platform':name,'url':profile,'provider':'Sherlock Original','status':'inconclusive'}
    if any('{}' in urlsplit(url).netloc and not HOST_LABEL.fullmatch(username)
           for url in (rule['url'],rule.get('urlProbe',rule['url']))):
        return {**event,'message':'Handle cannot be used as a public host label.'}
    report = sherlock_report(name, rule, username, timeout, network)
    verdict = report['status'].status
    event['verdict'] = verdict.value
    future = rule.get('request_future')
    try:
        if future is not None:
            response = future.result()
            event['http'] = response.status_code
            warning = http_warning(response)
            if verdict is QueryStatus.CLAIMED:
                event['status'] = 'conflict' if warning else 'provider_match'
            elif warning:
                event['status'] = warning
            elif verdict is QueryStatus.AVAILABLE:
                event['status'] = 'not_found'
            elif verdict is QueryStatus.WAF:
                event['status'] = 'blocked'
            event['message'] = 'Sherlock reported '+verdict.value+'. HTTP '+str(response.status_code)+'.'
            probe = rule.get('urlProbe', rule['url']).format(username)
            if event['status'] == 'provider_match' and not api_identity_matches(probe, response, username):
                event.update(status='inconclusive', message='Response lacked the requested profile identity.')
            if warning and verdict is QueryStatus.CLAIMED:
                event['message'] += ' Conflicting evidence: '+warning.replace('_',' ')+'.'
        else:
            event['message'] = 'Username does not fit this platform rule.'
    except requests.Timeout:
        event.update(status='timed_out',message='Request timed out.')
    except requests.ConnectionError as exc:
        event['status'], event['message'] = connection_status(exc)
    except requests.RequestException:
        event.update(status='error',message='The public request could not be completed.')
    event['elapsedMs'] = round((monotonic()-started)*1000)
    return event

def original(name, definition, username, timeout, network=None):
    deadline = monotonic()+timeout
    row = sherlock_site(name,definition,username,timeout,network)
    aliases = definition.get('aliases',{})
    if not aliases:
        return row
    reports = [row]
    fields = ('url','urlProbe','request_method','regexCheck','errorType','errorMsg','errorCode','headers')
    for alias, rule in aliases.items():
        if all(definition.get(key) == rule.get(key) for key in fields):
            reports.append({**row,'platform':alias})
        else:
            remaining = deadline-monotonic()
            reports.append(sherlock_site(alias,rule,username,remaining,network) if remaining>0 else
                           {'platform':alias,'status':'timed_out'})
    claimed = [r for r in reports if r.get('verdict')=='Claimed']
    merged = dict(claimed[0] if claimed else row,platform=name)
    if claimed and any(r.get('verdict') != 'Claimed' or r['status']=='conflict' for r in reports):
        merged['status'] = 'conflict'
    merged['message'] = 'Sherlock rules: '+', '.join(r['platform']+' '+r.get('verdict',r['status']) for r in reports)+'. '+merged.get('message','')
    return merged
