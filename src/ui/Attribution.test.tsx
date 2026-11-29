import { renderToStaticMarkup } from 'react-dom/server'
import { expect, test } from 'vitest'
import { engineSummary, verdictLabel } from '../attribution'
import { createRun, parseHistory, type Result } from '../model'
import Results, { EngineLabels } from './Results'
import type { Workspace } from './common'

const sample: Result = {
  platform: 'Fixture', url: 'https://fixture.example/', category: 'Development', message: '',
  status: 'provider_match', provider: 'Maigret', verdict: 'Claimed',
}
const maigret = { provider: 'Maigret', status: 'provider_match' as const, verdict: 'Claimed' }
const sherlock = { provider: 'Sherlock Original', status: 'provider_match' as const, verdict: 'Claimed' }

test('counts four Maigret positives with three overlaps and one unique contribution', () => {
  const rows = [0, 1, 2, 3].map(i => ({
    ...sample, platform: 'Fixture ' + i, sources: i < 3 ? [sherlock, maigret] : [maigret],
  }))
  const totals = engineSummary(rows)
  expect(totals.get('Maigret')).toEqual({ completed: 4, positive: 4, verified: 0, unique: 1, unresolved: 0 })
  expect(totals.get('Sherlock')?.unique).toBe(0)
})

test('distinguishes source claims, unresolved evidence and final verification', () => {
  const rows: Result[] = [
    { ...sample, status: 'conflict', sources: [maigret, { ...sherlock, status: 'not_found' }] },
    { ...sample, status: 'blocked', sources: [{ ...maigret, status: 'blocked' }] },
    { ...sample, provider: 'HuntWick public lookup', status: 'found' },
  ]
  const totals = engineSummary(rows)
  expect(totals.get('Maigret')).toEqual({ completed: 2, positive: 1, verified: 0, unique: 0, unresolved: 1 })
  expect(totals.get('Native')?.verified).toBe(1)
  expect(['not_found','blocked','inconclusive'].map(s => verdictLabel(s as Result['status']))).toEqual(['Negative','Blocked','Inconclusive'])
})

test('renders saved source verdicts and primary in the desktop table and shared card labels', () => {
  const now = '2026-11-29T00:00:00Z'
  const site = { name: 'Fixture', url: sample.url, category: sample.category, quick: true }
  const run = createRun('test', 'fixture', 'quick', [site], now)
  const [saved] = parseHistory([{ ...run, phase: 'complete', finishedAt: now, checked: 1,
    results: [{ ...sample, sources: [maigret, { ...sherlock, status: 'blocked', http: 429 }] }] }])
  const html = renderToStaticMarkup(<Results ws={{run: saved, hosted: false} as Workspace}/>)
  for (const text of ['<th>Engine</th>', 'Engine contributions', 'Positive · Primary', 'Sherlock', 'Blocked', '2 source verdicts', 'HTTP 429']) {
    expect(html).toContain(text)
  }
  expect(renderToStaticMarkup(<EngineLabels row={{...sample, provider: undefined}}/>)).toContain('Unrecorded')
})
