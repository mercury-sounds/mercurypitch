// ============================================================
// Same-origin Cloudflare Access admin proxy (site worker -> db-worker)
// ============================================================
//
// Lets Content Studio on mercurypitch.com / dev.mercurypitch.com send admin
// calls same-origin over /api/admin-proxy/* so the browser carries a
// first-party CF_Authorization cookie without third-party cookie or CORS
// issues. The worker extracts the verified Access JWT from Cloudflare's
// Cf-Access-Jwt-Assertion header (or CF_Authorization cookie) and forwards it
// to db-worker via Cookie: CF_Authorization=... so Cloudflare's outbound Cf-*
// header stripping cannot drop it.

export const ADMIN_PROXY_PREFIX = '/api/admin-proxy/'

function json(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), {
    status,
    headers: {
      'Content-Type': 'application/json',
      'Cache-Control': 'private, no-store',
    },
  })
}

function readAccessToken(request: Request): string | null {
  const header = request.headers.get('Cf-Access-Jwt-Assertion')
  if (header !== null && header !== '') return header
  const cookie = request.headers.get('Cookie') ?? ''
  const match = /(?:^|;\s*)CF_Authorization=([^;]+)/.exec(cookie)
  return match ? match[1]! : null
}

const FORWARDED_REQUEST_HEADERS = [
  'Content-Type',
  'Accept',
  'If-None-Match',
  'Range',
  'X-Admin-Key',
] as const

/**
 * Forward `/api/admin-proxy/<path>` same-origin requests to `${dbApiUrl}/api/<path>`.
 */
export async function handleAdminProxyRequest(
  request: Request,
  url: URL,
  dbApiUrl: string | undefined,
): Promise<Response> {
  const origin = request.headers.get('Origin')
  if (origin !== null && origin !== url.origin) {
    return json({ error: 'Cross-origin admin proxy request rejected' }, 403)
  }
  if (dbApiUrl === undefined || dbApiUrl === '') {
    return json({ error: 'Admin API is unavailable' }, 503)
  }

  const subPath = url.pathname.slice(ADMIN_PROXY_PREFIX.length)
  if (subPath === '') {
    return json({ error: 'Not found' }, 404)
  }

  const upstream = new URL(`/api/${subPath}${url.search}`, dbApiUrl)
  const headers = new Headers()
  for (const name of FORWARDED_REQUEST_HEADERS) {
    const val = request.headers.get(name)
    if (val !== null && val !== '') headers.set(name, val)
  }
  headers.set('Origin', url.origin)

  const accessToken = readAccessToken(request)
  if (accessToken !== null) {
    headers.set('Cookie', `CF_Authorization=${accessToken}`)
  }

  const method = request.method
  const hasBody = method !== 'GET' && method !== 'HEAD'
  try {
    const body = hasBody ? await request.arrayBuffer() : undefined
    const upstreamResp = await fetch(upstream.toString(), {
      method,
      headers,
      ...(body !== undefined && body.byteLength > 0 ? { body } : {}),
      redirect: 'manual',
    })
    const respHeaders = new Headers(upstreamResp.headers)
    respHeaders.set('Cache-Control', 'private, no-store')
    return new Response(upstreamResp.body, {
      status: upstreamResp.status,
      statusText: upstreamResp.statusText,
      headers: respHeaders,
    })
  } catch (err) {
    console.error('[worker] admin proxy error:', err)
    return json({ error: 'Admin API is unavailable' }, 502)
  }
}
