// @vitest-environment node
// ============================================================
// Billing debit service-key authorization integration tests (Phase 3.2a)
// ============================================================
//
// Proves on real SQLite D1 that POST /api/billing/debit must require BOTH
// X-Service-Key (matching BILLING_SERVICE_KEY) and the user's Bearer JWT:
// - Without X-Service-Key, any signed-in user could forge uvr-job debits
//   directly against api.mercurypitch.com (draining credits or gaming
//   spend-triggered launch-finisher promos without running real jobs).
// - When BILLING_SERVICE_KEY is unset on db-worker, debit must fail closed
//   with 503 rather than running open.

import { DatabaseSync } from 'node:sqlite'
import { afterEach, beforeEach, describe, expect, it } from 'vitest'
import type { Env } from '../src/auth'
import worker from '../src/index'
import { applyMigrations, SqliteD1Database } from './sqlite-d1'

const SERVICE_KEY = 'billing-service-auth-test-key'

let sqlite: DatabaseSync
let env: Env

async function call(
  path: string,
  init: RequestInit = {},
  envOverride: Env = env,
): Promise<Response> {
  return worker.fetch(
    new Request(`https://api.test${path}`, init),
    envOverride,
    {} as ExecutionContext,
  )
}

function seedTierPricing(credits = 1): void {
  const now = new Date().toISOString()
  sqlite
    .prepare(
      `INSERT OR REPLACE INTO pricingPlans
         (id, createdAt, updatedAt, kind, label, description, unit, amount, currency, credits, stripePriceId, badge, sortOrder, active)
       VALUES ('tier-runpod-gpu', ?, ?, 'tier', 'Cloud GPU', '', 'song', NULL, 'eur', ?, NULL, NULL, 1, 1)`,
    )
    .run(now, now, credits)
}

async function createFundedUser(
  email: string,
  credits = 5,
): Promise<{
  userId: string
  token: string
}> {
  const res = await call('/api/auth/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password: 'Singer123!pass' }),
  })
  expect(res.status).toBe(200)
  const body = (await res.json()) as {
    token: string
    userId: string
  }
  sqlite
    .prepare(
      `INSERT INTO creditLedger (id, createdAt, userId, delta, reason, idempotencyKey)
       VALUES (?, datetime('now'), ?, ?, 'seed', ?)`,
    )
    .run(`seed-${body.userId}`, body.userId, credits, `seed:${body.userId}`)
  return { userId: body.userId, token: body.token }
}

function ledgerBalance(userId: string): number {
  const row = sqlite
    .prepare(
      'SELECT COALESCE(SUM(delta), 0) AS bal FROM creditLedger WHERE userId = ?',
    )
    .get(userId) as { bal: number }
  return row.bal
}

function uvrJobCount(userId: string): number {
  const row = sqlite
    .prepare(
      "SELECT COUNT(*) AS n FROM creditLedger WHERE userId = ? AND reason = 'uvr-job'",
    )
    .get(userId) as { n: number }
  return row.n
}

beforeEach(() => {
  sqlite = new DatabaseSync(':memory:')
  applyMigrations(sqlite)
  seedTierPricing(1)
  env = {
    DB: new SqliteD1Database(sqlite) as unknown as D1Database,
    JWT_SECRET: 'billing-service-auth-jwt-secret-1234',
    BILLING_SERVICE_KEY: SERVICE_KEY,
    ALLOWED_ORIGINS: 'http://localhost',
  }
})

afterEach(() => {
  sqlite.close()
})

describe('POST /api/billing/debit service-key enforcement', () => {
  it('blocks a user Bearer JWT calling /api/billing/debit directly without X-Service-Key', async () => {
    const user = await createFundedUser('forger1@example.com', 5)

    const res = await call('/api/billing/debit', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${user.token}`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_forged1' }),
    })

    expect(res.status).toBe(401)
    expect(ledgerBalance(user.userId)).toBe(5)
    expect(uvrJobCount(user.userId)).toBe(0)
  })

  it('rejects a wrong X-Service-Key even with a valid user Bearer JWT', async () => {
    const user = await createFundedUser('forger2@example.com', 5)

    const res = await call('/api/billing/debit', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${user.token}`,
        'X-Service-Key': `${SERVICE_KEY}-wrong`,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_forged2' }),
    })

    expect(res.status).toBe(401)
    expect(ledgerBalance(user.userId)).toBe(5)
    expect(uvrJobCount(user.userId)).toBe(0)
  })

  it('fails closed with 503 when BILLING_SERVICE_KEY is not configured on db-worker', async () => {
    const user = await createFundedUser('open@example.com', 5)
    const unconfiguredEnv: Env = { ...env, BILLING_SERVICE_KEY: undefined }

    const res = await call(
      '/api/billing/debit',
      {
        method: 'POST',
        headers: {
          Authorization: `Bearer ${user.token}`,
          'X-Service-Key': SERVICE_KEY,
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_open1' }),
      },
      unconfiguredEnv,
    )

    expect(res.status).toBe(503)
    expect(ledgerBalance(user.userId)).toBe(5)
  })

  it('accepts debit when both X-Service-Key and user Bearer JWT are valid', async () => {
    const user = await createFundedUser('legit@example.com', 5)

    const res = await call('/api/billing/debit', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${user.token}`,
        'X-Service-Key': SERVICE_KEY,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_legit1' }),
    })

    expect(res.status).toBe(200)
    await expect(res.json()).resolves.toMatchObject({
      debited: 1,
      balance: 4,
    })
    expect(ledgerBalance(user.userId)).toBe(4)
    expect(uvrJobCount(user.userId)).toBe(1)
  })
})

describe('POST /api/billing/refund maxAgeMs orphan-refund guard (Phase 3.2b)', () => {
  const TWENTY_HOURS_MS = 20 * 60 * 60 * 1000

  it('refunds a recent orphaned debit (2 hours old <= 20h maxAgeMs)', async () => {
    const user = await createFundedUser('orphan-recent@example.com', 5)
    const debited = await call('/api/billing/debit', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${user.token}`,
        'X-Service-Key': SERVICE_KEY,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_orphan2h' }),
    })
    expect(debited.status).toBe(200)
    expect(ledgerBalance(user.userId)).toBe(4)

    // Backdate the debit row by 2 hours (simulating RunPod GC after a silent failure).
    const twoHoursAgo = new Date(Date.now() - 2 * 60 * 60 * 1000).toISOString()
    sqlite
      .prepare('UPDATE creditLedger SET createdAt = ? WHERE jobRef = ?')
      .run(twoHoursAgo, 'rp_gpu_orphan2h')

    const refunded = await call('/api/billing/refund', {
      method: 'POST',
      headers: {
        'X-Service-Key': SERVICE_KEY,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        jobRef: 'rp_gpu_orphan2h',
        maxAgeMs: TWENTY_HOURS_MS,
      }),
    })
    expect(refunded.status).toBe(200)
    await expect(refunded.json()).resolves.toMatchObject({ refunded: 1 })
    expect(ledgerBalance(user.userId)).toBe(5)
  })

  it('refuses to refund a 25-hour-old debit when maxAgeMs is 20h (blocks post-24h R2-expiry abuse)', async () => {
    const user = await createFundedUser('orphan-expired@example.com', 5)
    const debited = await call('/api/billing/debit', {
      method: 'POST',
      headers: {
        Authorization: `Bearer ${user.token}`,
        'X-Service-Key': SERVICE_KEY,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({ tier: 'gpu', jobRef: 'rp_gpu_expired25h' }),
    })
    expect(debited.status).toBe(200)
    expect(ledgerBalance(user.userId)).toBe(4)

    // Backdate the debit row by 25 hours (past R2's 24h stem TTL).
    const twentyFiveHoursAgo = new Date(
      Date.now() - 25 * 60 * 60 * 1000,
    ).toISOString()
    sqlite
      .prepare('UPDATE creditLedger SET createdAt = ? WHERE jobRef = ?')
      .run(twentyFiveHoursAgo, 'rp_gpu_expired25h')

    const refunded = await call('/api/billing/refund', {
      method: 'POST',
      headers: {
        'X-Service-Key': SERVICE_KEY,
        'Content-Type': 'application/json',
      },
      body: JSON.stringify({
        jobRef: 'rp_gpu_expired25h',
        maxAgeMs: TWENTY_HOURS_MS,
      }),
    })
    expect(refunded.status).toBe(200)
    await expect(refunded.json()).resolves.toEqual({
      refunded: 0,
      expired: true,
    })
    expect(ledgerBalance(user.userId)).toBe(4)
  })
})
