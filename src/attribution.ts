import type { Result, Status } from './model'

export function sourceEvidence(row: Result) {
  if (row.sources?.length) return row.sources
  return row.provider ? [{ provider: row.provider, status: row.status, verdict: row.verdict, http: row.http }] : []
}

export function engineLabel(provider: string) {
  if (provider === 'Sherlock Original') return 'Sherlock'
  if (provider === 'HuntWick public lookup') return 'Native'
  return provider
}

function positive(status: Status) {
  return status === 'found' || status === 'provider_match' || status === 'possible'
}

export function verdictLabel(status: Status) {
  if (positive(status)) return 'Positive'
  if (status === 'not_found') return 'Negative'
  if (status === 'blocked') return 'Blocked'
  if (status === 'conflict') return 'Conflict'
  if (status === 'cancelled') return 'Cancelled'
  return 'Inconclusive'
}

export function engineSummary(rows: Result[]) {
  const totals = new Map<string, { completed: number; positive: number; verified: number; unique: number; unresolved: number }>()
  for (const row of rows) {
    const contributors = new Set<string>()
    for (const source of sourceEvidence(row)) {
      const name = engineLabel(source.provider)
      const total = totals.get(name) ?? { completed: 0, positive: 0, verified: 0, unique: 0, unresolved: 0 }
      totals.set(name, total)
      if (source.status === 'cancelled') continue
      total.completed++
      if (positive(source.status)) {
        total.positive++
        contributors.add(name)
        if (source.status === 'found' && row.status === 'found') total.verified++
      } else if (source.status !== 'not_found') {
        total.unresolved++
      }
    }
    if (positive(row.status) && contributors.size === 1) {
      for (const name of contributors) totals.get(name)!.unique++
    }
  }
  return totals
}
