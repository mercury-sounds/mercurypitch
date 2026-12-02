// ============================================================
// Site worker same-origin Cloudflare Access admin proxy tests
// ============================================================

import { afterEach, describe, expect, it, vi } from 'vitest'
import { ADMIN_ACCESS_SENTINEL, adminApiUrl, adminAuthHeaders, adminFetchInit, probeAdminAccessSession, } from '@/lib/admin-api'
import type { Env } from '@/worker'
import worker from '@/worker'

vi.mock('@cloudflare/containers', () => ({
  Container: class Container {
    readonly mock = true
  },
  ContainerProxy: class ContainerProxy {
    readonly mock = true
  },
}))

afterEach(() => {
  vi.unstubAllGlobals()
  vi.restoreAllMocks()
})

describe('site worker /api/admin-proxy/* for Cloudflare Access', () => {
  it('forwards Cf-Access-Jwt-Assertion as CF_Authorization cookie to DB_API_URL without caching', async () => {
    let forwardedUrl = ''
    let forwardedHeaders = new Headers()
    vi.stubGlobal(
      'fetch',
      vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
        forwardedUrl =
          typeof input === 'string'
            ? input
            : input instanceof URL
              ? input.toString()
              : input.url
        forwardedHeaders = new Headers(
          input instanceof Request ? input.headers : init?.headers,
        )
        return Response.json({
          authorized: true,
          mode: 'access',
          identity: { subject: 'owner@mercurypitch.com', kind: 'user' },
          accessConfigured: true,
          accessStrict: true,
        })
      }),
    )

    const res = await worker.fetch(
      new Request(
        'https://mercurypitch.com/api/admin-proxy/admin/session?check=1',
        {
          method: 'GET',
          headers: {
            'Cf-Access-Jwt-Assertion': 'header.payload.sig',
            Cookie: 'other=1; mp_pref=dark',
          },
        },
      ),
      { DB_API_URL: 'https://api.mercurypitch.com' } as unknown as Env,
    )

    expect(res.status).toBe(200)
    expect(res.headers.get('Cache-Control')).toBe('private, no-store')
    expect(forwardedUrl).toBe(
      'https://api.mercurypitch.com/api/admin/session?check=1',
    )
    expect(forwardedHeaders.get('Cookie')).toBe(
      'CF_Authorization=header.payload.sig',
    )
    expect(forwardedHeaders.get('Origin')).toBe('https://mercurypitch.com')
  })

  it('rejects cross-origin requests to /api/admin-proxy/* with 403', async () => {
    const fetchSpy = vi.fn()
    vi.stubGlobal('fetch', fetchSpy)

    const res = await worker.fetch(
      new Request('https://mercurypitch.com/api/admin-proxy/weekly', {
        method: 'POST',
        headers: {
          Origin: 'https://evil.example',
          'Content-Type': 'application/json',
        },
        body: '{}',
      }),
      { DB_API_URL: 'https://api.mercurypitch.com' } as unknown as Env,
    )

    expect(res.status).toBe(403)
    expect(fetchSpy).not.toHaveBeenCalled()
  })

  it('forwards PUT bodies and strips arbitrary client cookies while preserving CF_Authorization cookie', async () => {
    let forwardedMethod = ''
    let forwardedBody = ''
    let forwardedCookie = ''
    vi.stubGlobal(
      'fetch',
      vi.fn(async (input: RequestInfo | URL, init?: RequestInit) => {
        const req = input instanceof Request ? input : new Request(input, init)
        forwardedMethod = req.method
        forwardedBody = await req.text()
        forwardedCookie = req.headers.get('Cookie') ?? ''
        return Response.json({ ok: true })
      }),
    )

    const res = await worker.fetch(
      new Request(
        'https://dev.mercurypitch.com/api/admin-proxy/admin/features/studio',
        {
          method: 'PUT',
          headers: {
            Origin: 'https://dev.mercurypitch.com',
            'Content-Type': 'application/json',
            Cookie: 'session=secret; CF_Authorization=cookie.jwt.val; a=b',
          },
          body: JSON.stringify({ enabled: true }),
        },
      ),
      { DB_API_URL: 'https://api-dev.mercurypitch.com' } as unknown as Env,
    )

    expect(res.status).toBe(200)
    expect(forwardedMethod).toBe('PUT')
    expect(forwardedBody).toBe('{"enabled":true}')
    expect(forwardedCookie).toBe('CF_Authorization=cookie.jwt.val')
  })
})

describe('admin-api Cloudflare Access transport helpers', () => {
  it('routes Access sessions through /api/admin-proxy without X-Admin-Key while preserving key mode', () => {
    expect(adminApiUrl('/api/weekly/all', ADMIN_ACCESS_SENTINEL)).toBe(
      '/api/admin-proxy/weekly/all',
    )
    expect(adminApiUrl('/api/admin/features', ADMIN_ACCESS_SENTINEL)).toBe(
      '/api/admin-proxy/admin/features',
    )
    expect(
      adminAuthHeaders(ADMIN_ACCESS_SENTINEL, { Accept: 'application/json' }),
    ).toEqual({
      Accept: 'application/json',
    })
    expect(adminFetchInit(ADMIN_ACCESS_SENTINEL, { method: 'PUT' })).toEqual({
      method: 'PUT',
      credentials: 'same-origin',
      redirect: 'manual',
    })

    expect(adminAuthHeaders('owner-key')).toEqual({
      'X-Admin-Key': 'owner-key',
    })
    expect(adminFetchInit('owner-key', { method: 'PUT' })).toEqual({
      method: 'PUT',
    })
  })

  it('probes /api/admin-proxy/admin/session for authorized Access, Access-login-required, and key-mode fallback', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      Response.json({
        authorized: true,
        mode: 'access',
        identity: { subject: 'owner@mercurypitch.com', kind: 'user' },
        accessStrict: true,
      }),
    )
    await expect(probeAdminAccessSession()).resolves.toEqual({
      state: 'authorized',
      identity: { subject: 'owner@mercurypitch.com', kind: 'user' },
      accessStrict: true,
    })

    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      Response.json({ authorized: false, accessStrict: true }, { status: 403 }),
    )
    await expect(probeAdminAccessSession()).resolves.toEqual({
      state: 'access-login-required',
    })

    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      Response.json(
        { authorized: false, accessStrict: false },
        { status: 403 },
      ),
    )
    await expect(probeAdminAccessSession()).resolves.toEqual({
      state: 'key-mode',
    })
  })
})
