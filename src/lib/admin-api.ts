// ============================================================
// Admin API transport — Cloudflare Access same-origin proxy + legacy key mode
// ============================================================
//
// When Content Studio unlocks via Cloudflare Access (GET /api/admin-proxy/admin/session),
// admin requests route same-origin through /api/admin-proxy/* so the browser
// sends its first-party CF_Authorization cookie with zero static X-Admin-Key in
// localStorage. Local dev, PR previews, and E2E specs keep the key path
// unchanged whenever adminKey is a real string instead of ADMIN_ACCESS_SENTINEL.

import { fetchWithDeadline } from '@/db/api-fetch'
import { API_BASE_URL } from '@/lib/defaults'

/** Internal sentinel passed as `adminKey` when unlocked via Cloudflare Access.
 *  Never persisted to localStorage and never sent in an X-Admin-Key header. */
export const ADMIN_ACCESS_SENTINEL = '__cf_access__'

export interface AdminAccessIdentity {
  subject: string
  kind: 'user' | 'service'
}

export type AdminSessionProbe =
  | {
      state: 'authorized'
      identity: AdminAccessIdentity | null
      accessStrict: boolean
    }
  | { state: 'access-login-required' }
  | { state: 'key-mode' }

export function isAccessSessionKey(adminKey: string): boolean {
  return adminKey === ADMIN_ACCESS_SENTINEL
}

/** Resolve the target URL for an admin API path (e.g. `/api/weekly/all`).
 *  Access sessions route same-origin through `/api/admin-proxy/...`; key
 *  sessions keep `${API_BASE_URL ?? ''}${path}` unchanged. */
export function adminApiUrl(path: string, adminKey?: string): string {
  if (adminKey === ADMIN_ACCESS_SENTINEL) {
    const suffix = path.startsWith('/api/') ? path.slice(4) : path
    return `/api/admin-proxy${suffix.startsWith('/') ? suffix : `/${suffix}`}`
  }
  return `${API_BASE_URL ?? ''}${path}`
}

/** True when either an API base is configured or the session uses the same-origin proxy. */
export function hasAdminApi(adminKey?: string): boolean {
  return adminKey === ADMIN_ACCESS_SENTINEL || (API_BASE_URL ?? '') !== ''
}

/** Build headers for an admin API call: omits X-Admin-Key for Access sessions. */
export function adminAuthHeaders(
  adminKey: string,
  extra: Record<string, string> = {},
): Record<string, string> {
  if (adminKey === ADMIN_ACCESS_SENTINEL || adminKey === '') {
    return { ...extra }
  }
  return { ...extra, 'X-Admin-Key': adminKey }
}

/** Augment RequestInit for same-origin Access cookie calls without altering key-mode init. */
export function adminFetchInit(
  adminKey: string,
  init: RequestInit = {},
): RequestInit {
  if (adminKey !== ADMIN_ACCESS_SENTINEL) return init
  return {
    ...init,
    credentials: 'same-origin',
    redirect: 'manual',
  }
}

/**
 * Probe the same-origin site-worker admin proxy to see whether Cloudflare
 * Access already authenticated this browser session or requires Access sign-in.
 */
export async function probeAdminAccessSession(): Promise<AdminSessionProbe> {
  try {
    const response = await fetchWithDeadline(
      '/api/admin-proxy/admin/session',
      {
        method: 'GET',
        credentials: 'same-origin',
        redirect: 'manual',
        cache: 'no-store',
      },
      { siteWorker: true, userAction: true },
    )
    // Cloudflare Access redirects unauthenticated requests to the team login
    // page; with redirect:'manual', browsers report an opaque redirect.
    if (response.type === 'opaqueredirect' || response.status === 0) {
      return { state: 'access-login-required' }
    }
    const body = (await response.json().catch(() => null)) as {
      authorized?: boolean
      mode?: string
      identity?: AdminAccessIdentity | null
      accessStrict?: boolean
    } | null
    if (response.ok && body?.authorized === true && body.mode === 'access') {
      return {
        state: 'authorized',
        identity: body.identity ?? null,
        accessStrict: body.accessStrict === true,
      }
    }
    if (response.status === 403 && body?.accessStrict === true) {
      return { state: 'access-login-required' }
    }
    return { state: 'key-mode' }
  } catch {
    return { state: 'key-mode' }
  }
}
