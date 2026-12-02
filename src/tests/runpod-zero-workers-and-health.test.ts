// ============================================================
// RunPod 0-worker / inactive endpoint health, auto-refund & client preconditions
// ============================================================

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import 'fake-indexeddb/auto'

vi.mock('@cloudflare/containers', () => ({
  Container: class Container {
    readonly mock = true
  },
  ContainerProxy: class ContainerProxy {
    readonly mock = true
  },
}))

import type { RunpodConfig } from '@/lib/runpod'
import { decodeStemKey, handleRunpodRequest } from '@/lib/runpod-bridge'
import { pollForCompletion, processAudio } from '@/lib/uvr-api'
import { prepareUvrSong } from '@/lib/uvr-song-preparation'
import worker from '@/worker'

const CFG: RunpodConfig = {
  apiKey: 'rp-key',
  endpoints: { gpu: 'ep-gpu' },
  defaultTier: 'gpu',
  baseUrl: 'https://api.runpod.ai/v2',
}

const METER = {
  baseUrl: 'https://api.mercurypitch.com',
  serviceKey: 'svc-secret',
}

beforeEach(() => {
  vi.restoreAllMocks()
})

afterEach(() => {
  vi.unstubAllGlobals()
})

describe('RunPod 0-worker health, stall recovery, and preconditions', () => {
  it('serves GET /api/uvr/health from the RunPod bridge instead of crashing 502 on unbound UVR_SERVICE', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      Response.json({
        jobs: { inQueue: 0, inProgress: 1, completed: 42, failed: 0 },
        workers: {
          idle: 0,
          initializing: 0,
          ready: 1,
          running: 1,
          throttled: 0,
          unhealthy: 0,
        },
      }),
    )

    const res = await worker.fetch(
      new Request('https://mercurypitch.com/api/uvr/health?provider=runpod'),
      {
        RUNPOD_API_KEY: 'rp-key',
        RUNPOD_ENDPOINT_ID_GPU: 'ep-gpu',
        DB_API_URL: 'https://api.mercurypitch.com',
        BILLING_SERVICE_KEY: 'svc-secret',
        JWT_SECRET: 'jwt-secret-for-worker-test-123456',
      } as never,
    )

    expect(res.status).toBe(200)
    const body = (await res.json()) as {
      status: string
      workers?: { active: number; queued: number }
    }
    expect(body.status).toBe('healthy')
    expect(body.workers).toEqual({ active: 2, queued: 0 })
  })

  it('reports 503 no_workers_active on GET /api/uvr/health when jobs sit queued with 0 active/initializing workers', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      Response.json({
        jobs: { inQueue: 2, inProgress: 0, completed: 10, failed: 0 },
        workers: {
          idle: 0,
          initializing: 0,
          ready: 0,
          running: 0,
          throttled: 1,
          unhealthy: 0,
        },
      }),
    )

    const url = new URL(
      'https://mercurypitch.com/api/uvr/health?provider=runpod',
    )
    const res = await handleRunpodRequest(
      new Request(url),
      url,
      'GET',
      CFG,
      METER,
    )

    expect(res?.status).toBe(503)
    const body = (await res?.json()) as {
      status: string
      code: string
      error: string
    }
    expect(body.status).toBe('unavailable')
    expect(body.code).toBe('no_workers_active')
    expect(body.error).toMatch(/temporarily offline|no GPU workers/i)
  })

  it('auto-cancels and auto-refunds a job stuck IN_QUEUE when RunPod endpoint has 0 active or initializing workers', async () => {
    const fetchSpy = vi
      .spyOn(globalThis, 'fetch')
      .mockImplementation(async (input) => {
        const target = String(input)
        if (target === 'https://api.runpod.ai/v2/ep-gpu/status/job-zero') {
          return Response.json({ id: 'job-zero', status: 'IN_QUEUE' })
        }
        if (target === 'https://api.runpod.ai/v2/ep-gpu/health') {
          return Response.json({
            jobs: { inQueue: 1, inProgress: 0 },
            workers: {
              idle: 0,
              initializing: 0,
              ready: 0,
              running: 0,
              throttled: 0,
              unhealthy: 0,
            },
          })
        }
        if (target === 'https://api.runpod.ai/v2/ep-gpu/cancel/job-zero') {
          return Response.json({ id: 'job-zero', status: 'CANCELLED' })
        }
        if (target === 'https://api.mercurypitch.com/api/billing/refund') {
          return Response.json({ refunded: 1 })
        }
        throw new Error(`Unexpected fetch: ${target}`)
      })

    const url = new URL(
      'https://mercurypitch.com/api/uvr/status/rp_gpu_job-zero?queued_ms=30000',
    )
    const res = await handleRunpodRequest(
      new Request(url),
      url,
      'GET',
      CFG,
      METER,
    )

    expect(res?.status).toBe(200)
    const body = (await res?.json()) as { status: string; error?: string }
    expect(body.status).toBe('error')
    expect(body.error).toMatch(/no GPU workers are active/i)
    expect(body.error).toMatch(
      /not used|refunded|not charged|Nothing was charged/i,
    )

    const urls = fetchSpy.mock.calls.map((c) => String(c[0]))
    expect(urls).toContain('https://api.runpod.ai/v2/ep-gpu/cancel/job-zero')
    expect(urls).toContain('https://api.mercurypitch.com/api/billing/refund')
  })

  it('keeps polling when a queued job has an initializing cold-start worker', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input) => {
      const target = String(input)
      if (target === 'https://api.runpod.ai/v2/ep-gpu/status/job-cold') {
        return Response.json({ id: 'job-cold', status: 'IN_QUEUE' })
      }
      if (target === 'https://api.runpod.ai/v2/ep-gpu/health') {
        return Response.json({
          jobs: { inQueue: 1, inProgress: 0 },
          workers: {
            idle: 0,
            initializing: 1,
            ready: 0,
            running: 0,
            throttled: 0,
            unhealthy: 0,
          },
        })
      }
      throw new Error(`Unexpected fetch: ${target}`)
    })

    const url = new URL(
      'https://mercurypitch.com/api/uvr/status/rp_gpu_job-cold?queued_ms=30000',
    )
    const res = await handleRunpodRequest(
      new Request(url),
      url,
      'GET',
      CFG,
      METER,
    )
    const body = (await res?.json()) as { status: string; message?: string }
    expect(body.status).toBe('processing')
    expect(body.message).toBe('Queued')
  })

  it('reports clear service-disruption copy (not "studio is busy") when RunPod endpoint returns 404/401 on submit', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(
      new Response('Not Found', { status: 404, statusText: 'Not Found' }),
    )
    const bytes = new Uint8Array([1, 2, 3])
    const f = Object.assign(
      new File([bytes], 'song.mp3', { type: 'audio/mpeg' }),
      {
        arrayBuffer: () => Promise.resolve(bytes.buffer),
      },
    )
    const fd = new FormData()
    fd.append('file', f)
    const url = new URL('https://mercurypitch.com/api/uvr/process')
    const req = {
      headers: new Headers({ 'x-uvr-provider': 'runpod' }),
      formData: () => Promise.resolve(fd),
    } as unknown as Request

    const res = await handleRunpodRequest(req, url, 'POST', CFG)
    expect(res?.status).toBe(503)
    const body = (await res?.json()) as { error: string; code?: string }
    expect(body.code).toBe('endpoint_inactive')
    expect(body.error).toMatch(/temporarily offline/i)
    expect(body.error).not.toMatch(/studio is busy/i)
  })

  it('fails fast with a clear offline message before uploading when navigator.onLine is false', async () => {
    const fetchSpy = vi.spyOn(globalThis, 'fetch')
    Object.defineProperty(window.navigator, 'onLine', {
      value: false,
      configurable: true,
    })

    try {
      const rawBytes = new TextEncoder().encode('audio')
      const song = Object.assign(
        new File([rawBytes], 'offline.mp3', { type: 'audio/mpeg' }),
        { arrayBuffer: () => Promise.resolve(rawBytes.buffer) },
      )
      await expect(
        processAudio(song, { provider: 'runpod', model: 'roformer' }),
      ).rejects.toThrow(/offline.*Browser mode/i)
      expect(fetchSpy).not.toHaveBeenCalled()

      const prep = await prepareUvrSong(song, { mode: 'server' })
      expect(prep.status).toBe('error')
      if (prep.status === 'error') {
        expect(prep.message).toMatch(/offline.*Browser mode/i)
      }
      expect(fetchSpy).not.toHaveBeenCalled()
    } finally {
      Object.defineProperty(window.navigator, 'onLine', {
        value: true,
        configurable: true,
      })
    }
  })

  it('sends queued_ms after 25s IN_QUEUE in pollForCompletion and surfaces the Browser-mode hint on 0-worker auto-refund', async () => {
    vi.useFakeTimers()
    try {
      const requestedUrls: string[] = []
      vi.spyOn(globalThis, 'fetch').mockImplementation(async (input) => {
        const u = String(input)
        requestedUrls.push(u)
        if (u.includes('queued_ms=')) {
          return Response.json({
            session_id: 'rp_gpu_job-stalled',
            status: 'error',
            files: [],
            error:
              'Cloud studio separation is temporarily offline (no GPU workers are active right now). Nothing was charged.',
          })
        }
        return Response.json({
          session_id: 'rp_gpu_job-stalled',
          status: 'processing',
          files: [],
          message: 'Queued',
        })
      })

      const onError = vi.fn()
      const pollPromise = pollForCompletion(
        'rp_gpu_job-stalled',
        () => {},
        () => undefined,
        onError,
        10_000,
      )
      const rejection = expect(pollPromise).rejects.toThrow(
        /no GPU workers are active.*Nothing was charged.*Browser mode/i,
      )

      await vi.advanceTimersByTimeAsync(35_000)
      await rejection

      expect(requestedUrls[0]).toBe('/api/uvr/status/rp_gpu_job-stalled')
      expect(requestedUrls.some((u) => u.includes('queued_ms='))).toBe(true)
      expect(onError).toHaveBeenCalledWith(
        expect.stringMatching(/Nothing was charged.*Browser mode/i),
      )
    } finally {
      vi.useRealTimers()
    }
  })

  it('does not throw URIError in decodeStemKey when percent-encoding is malformed', () => {
    expect(decodeStemKey('%E0%A4%A', 'rp_gpu_job-1')).toBe('%E0%A4%A')
  })

  it('auto-refunds an orphaned RunPod job (404 + 0 stems in R2) within the 20h window with clear copy', async () => {
    const calls: Array<{ url: string; body?: string }> = []
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input, init) => {
      const u = String(input)
      calls.push({
        url: u,
        body: typeof init?.body === 'string' ? init.body : undefined,
      })
      if (u.endsWith('/status/job-orphan')) {
        return new Response('Not Found', {
          status: 404,
          statusText: 'Not Found',
        })
      }
      if (u.endsWith('/api/billing/refund')) {
        return Response.json({ refunded: 1 })
      }
      throw new Error(`Unexpected fetch: ${u}`)
    })

    const bucket = {
      put: vi.fn(async () => undefined),
      list: vi.fn(async () => ({ objects: [] })),
      get: vi.fn(async () => null),
    }

    const res = await handleRunpodRequest(
      new Request('https://mercurypitch.com/api/uvr/status/rp_gpu_job-orphan'),
      new URL('https://mercurypitch.com/api/uvr/status/rp_gpu_job-orphan'),
      'GET',
      CFG,
      { baseUrl: 'https://db.test', serviceKey: 'svc-secret' },
      bucket,
      'runpod',
    )

    expect(res?.status).toBe(200)
    const body = (await res?.json()) as { status: string; error: string }
    expect(body.status).toBe('error')
    expect(body.error).toMatch(/did not finish.*refunded/i)
    const refundCall = calls.find(
      (c) => c.url === 'https://db.test/api/billing/refund',
    )
    expect(refundCall).toBeDefined()
    expect(JSON.parse(refundCall!.body!)).toEqual({
      jobRef: 'rp_gpu_job-orphan',
      maxAgeMs: 20 * 60 * 60 * 1000,
    })
  })

  it('reports expired without claiming a refund when the refund service marks the debit expired (> 20h)', async () => {
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input) => {
      const u = String(input)
      if (u.endsWith('/status/job-aged')) {
        return new Response('Not Found', {
          status: 404,
          statusText: 'Not Found',
        })
      }
      if (u.endsWith('/api/billing/refund')) {
        return Response.json({ refunded: 0, expired: true })
      }
      throw new Error(`Unexpected fetch: ${u}`)
    })

    const bucket = {
      put: vi.fn(async () => undefined),
      list: vi.fn(async () => ({ objects: [] })),
      get: vi.fn(async () => null),
    }

    const res = await handleRunpodRequest(
      new Request('https://mercurypitch.com/api/uvr/status/rp_gpu_job-aged'),
      new URL('https://mercurypitch.com/api/uvr/status/rp_gpu_job-aged'),
      'GET',
      CFG,
      { baseUrl: 'https://db.test', serviceKey: 'svc-secret' },
      bucket,
      'runpod',
    )

    expect(res?.status).toBe(200)
    const body = (await res?.json()) as { status: string; error: string }
    expect(body.status).toBe('error')
    expect(body.error).toMatch(/expired/i)
    expect(body.error).not.toMatch(/refunded/i)
  })

  it('prevents a mid-processing user cancel from clawing back credits once RunPod later 404s', async () => {
    const storedKeys = new Set<string>()
    const bucket = {
      put: vi.fn(async (key: string) => {
        storedKeys.add(key)
      }),
      list: vi.fn(async (opts?: { prefix?: string }) => ({
        objects: [...storedKeys]
          .filter((k) => k.startsWith(opts?.prefix ?? ''))
          .map((key) => ({ key, size: 0 })),
      })),
      get: vi.fn(async () => null),
    }

    let cancelled = false
    const refundSpy = vi.fn(async () => Response.json({ refunded: 1 }))
    vi.spyOn(globalThis, 'fetch').mockImplementation(async (input) => {
      const u = String(input)
      if (u.endsWith('/status/job-midcancel')) {
        return cancelled
          ? new Response('Not Found', { status: 404, statusText: 'Not Found' })
          : Response.json({ id: 'job-midcancel', status: 'IN_PROGRESS' })
      }
      if (u.endsWith('/cancel/job-midcancel')) {
        cancelled = true
        return Response.json({ id: 'job-midcancel', status: 'CANCELLED' })
      }
      if (u.endsWith('/api/billing/refund')) {
        return refundSpy()
      }
      throw new Error(`Unexpected fetch: ${u}`)
    })

    // 1. User cancels while IN_PROGRESS -> non-refundable, marker written to R2.
    const delRes = await handleRunpodRequest(
      new Request(
        'https://mercurypitch.com/api/uvr/session/rp_gpu_job-midcancel',
        {
          method: 'DELETE',
        },
      ),
      new URL('https://mercurypitch.com/api/uvr/session/rp_gpu_job-midcancel'),
      'DELETE',
      CFG,
      { baseUrl: 'https://db.test', serviceKey: 'svc-secret' },
      bucket,
      'runpod',
    )
    expect(delRes?.status).toBe(200)
    expect(refundSpy).not.toHaveBeenCalled()

    // 2. 35 minutes later RunPod 404s -> status poll must NOT refund.
    const statusRes = await handleRunpodRequest(
      new Request(
        'https://mercurypitch.com/api/uvr/status/rp_gpu_job-midcancel',
      ),
      new URL('https://mercurypitch.com/api/uvr/status/rp_gpu_job-midcancel'),
      'GET',
      CFG,
      { baseUrl: 'https://db.test', serviceKey: 'svc-secret' },
      bucket,
      'runpod',
    )
    expect(statusRes?.status).toBe(200)
    const body = (await statusRes?.json()) as { status: string; error: string }
    expect(body.status).toBe('error')
    expect(body.error).toMatch(/expired/i)
    expect(refundSpy).not.toHaveBeenCalled()
  })
})
