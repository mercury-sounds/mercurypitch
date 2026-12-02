// @vitest-environment node
// ============================================================
// GET /api/admin/session — Cloudflare Access & ACCESS_STRICT session probe
// ============================================================

import { generateKeyPairSync, sign } from 'node:crypto'
import { DatabaseSync } from 'node:sqlite'
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import type { Env } from '../src/auth'
import worker from '../src/index'
import { applyMigrations, SqliteD1Database } from './sqlite-d1'

const TEAM = 'mercurypitch-test.cloudflareaccess.com'
const AUD = 'aud-studio-prod-test'

let sqlite: DatabaseSync
let privateKeyPem: string
let publicJwk: Record<string, unknown>

function b64u(input: string | Buffer): string {
  return Buffer.from(input).toString('base64url')
}

function mintAccessJwt(email: string): string {
  const now = Math.floor(Date.now() / 1000)
  const header = b64u(
    JSON.stringify({ alg: 'RS256', kid: 'kid-1', typ: 'JWT' }),
  )
  const payload = b64u(
    JSON.stringify({
      aud: [AUD],
      email,
      iss: `https://${TEAM}`,
      iat: now - 10,
      exp: now + 300,
    }),
  )
  const sig = sign(
    'RSA-SHA256',
    Buffer.from(`${header}.${payload}`),
    privateKeyPem,
  )
  return `${header}.${payload}.${b64u(sig)}`
}

beforeEach(() => {
  sqlite = new DatabaseSync(':memory:')
  applyMigrations(sqlite)
  const pair = generateKeyPairSync('rsa', { modulusLength: 2048 })
  privateKeyPem = pair.privateKey.export({
    type: 'pkcs8',
    format: 'pem',
  }) as string
  publicJwk = {
    ...(pair.publicKey.export({ format: 'jwk' }) as Record<string, unknown>),
    kid: 'kid-1',
    alg: 'RS256',
    use: 'sig',
  }
  vi.stubGlobal(
    'fetch',
    vi.fn(async (input: RequestInfo | URL) => {
      if (String(input) === `https://${TEAM}/cdn-cgi/access/certs`) {
        return Response.json({ keys: [publicJwk] })
      }
      throw new Error(`Unexpected fetch: ${String(input)}`)
    }),
  )
})

afterEach(() => {
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
  sqlite.close()
})

describe('GET /api/admin/session', () => {
  it('returns 200 with verified Cloudflare Access identity under ACCESS_STRICT=1', async () => {
    const env: Env = {
      DB: new SqliteD1Database(sqlite) as unknown as D1Database,
      JWT_SECRET: 'test-jwt-secret',
      ADMIN_KEY: 'legacy-admin-key',
      ACCESS_TEAM_DOMAIN: TEAM,
      ACCESS_AUD: AUD,
      ACCESS_ALLOWED_EMAILS: 'owner@mercurypitch.com',
      ACCESS_STRICT: '1',
    }
    const token = mintAccessJwt('owner@mercurypitch.com')
    const res = await worker.fetch(
      new Request('https://api.mercurypitch.com/api/admin/session', {
        headers: { Cookie: `CF_Authorization=${token}` },
      }),
      env,
      {} as ExecutionContext,
    )
    expect(res.status).toBe(200)
    expect(res.headers.get('Cache-Control')).toBe('private, no-store')
    expect(await res.json()).toEqual({
      authorized: true,
      mode: 'access',
      identity: { subject: 'owner@mercurypitch.com', kind: 'user' },
      accessConfigured: true,
      accessStrict: true,
    })
  })

  it('rejects X-Admin-Key with 403 and accessStrict=true once ACCESS_STRICT=1', async () => {
    const env: Env = {
      DB: new SqliteD1Database(sqlite) as unknown as D1Database,
      JWT_SECRET: 'test-jwt-secret',
      ADMIN_KEY: 'legacy-admin-key',
      ACCESS_TEAM_DOMAIN: TEAM,
      ACCESS_AUD: AUD,
      ACCESS_STRICT: '1',
    }
    const res = await worker.fetch(
      new Request('https://api.mercurypitch.com/api/admin/session', {
        headers: { 'X-Admin-Key': 'legacy-admin-key' },
      }),
      env,
      {} as ExecutionContext,
    )
    expect(res.status).toBe(403)
    expect(await res.json()).toMatchObject({
      authorized: false,
      accessConfigured: true,
      accessStrict: true,
    })
  })

  it('still accepts X-Admin-Key in local/preview environments where Access is unconfigured', async () => {
    const env: Env = {
      DB: new SqliteD1Database(sqlite) as unknown as D1Database,
      JWT_SECRET: 'test-jwt-secret',
      ADMIN_KEY: 'local-admin-key',
    }
    const res = await worker.fetch(
      new Request('https://api.test/api/admin/session', {
        headers: { 'X-Admin-Key': 'local-admin-key' },
      }),
      env,
      {} as ExecutionContext,
    )
    expect(res.status).toBe(200)
    expect(await res.json()).toEqual({
      authorized: true,
      mode: 'key',
      identity: null,
      accessConfigured: false,
      accessStrict: false,
    })
  })
})
