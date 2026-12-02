// ============================================================
// Shared-device UVR isolation — User B must not upload User A's local songs
// ============================================================

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import 'fake-indexeddb/auto'
import { DexieAdapter } from '@/db/adapters/dexie-adapter'
import type { SongManifest, UvrSessionRecord, UvrStemBlob } from '@/db/entities'
import { AUTH_TOKEN_KEY, writeStored } from '@/lib/storage-port'

let adapter: DexieAdapter
vi.mock('@/db', () => ({ getDb: async () => adapter }))
vi.mock('@/lib/defaults', async (importOriginal) => ({
  ...(await importOriginal<Record<string, unknown>>()),
  API_BASE_URL: 'https://api.test',
}))

/** Mint an unsigned-payload test JWT with a future exp and given sub/provider. */
function fakeJwt(sub: string): string {
  const header = btoa(JSON.stringify({ alg: 'HS256', typ: 'JWT' }))
  const payload = btoa(
    JSON.stringify({
      sub,
      provider: 'password',
      exp: Math.floor(Date.now() / 1000) + 3600,
    }),
  )
  return `${header}.${payload}.sig`
}

beforeEach(() => {
  vi.restoreAllMocks()
  vi.resetModules()
  localStorage.clear()
  adapter = new DexieAdapter()
})

afterEach(async () => {
  await adapter.destroy()
})

describe('shared-device UVR ownership isolation', () => {
  it("does not publish User A's separated songs into User B's cloud songManifests or overwrite User A's userId", async () => {
    // 1. User A signs in and separates a private song on a shared computer.
    writeStored(AUTH_TOKEN_KEY, fakeJwt('user-alice'))
    const storeA = await import('@/stores/uvr-store')
    await storeA.initSessionStore()

    const aliceSongId = storeA.startUvrSession(
      'Alice Secret Demo.mp3',
      4_000_000,
      'audio/mpeg',
      'separate',
      'local',
      'hash-alice-secret',
    )
    await adapter.getRepository<UvrStemBlob>('uvrStemBlobs').create({
      sessionId: aliceSongId,
      stemType: 'vocal',
      mimeType: 'audio/wav',
      data: new ArrayBuffer(8),
      size: 8,
      fileName: 'alice_vocal.wav',
    })
    expect(
      await storeA.completeUvrSession(
        aliceSongId,
        { vocal: 'blob:alice' },
        { vocal: { duration: 180, size: 8 } },
      ),
    ).toBe(true)

    // 2. Page reloads and User B signs in on the same browser.
    vi.resetModules()
    writeStored(AUTH_TOKEN_KEY, fakeJwt('user-bob'))
    const storeB = await import('@/stores/uvr-store')
    const { publishLibraryManifests } =
      await import('@/db/services/song-manifest-service')
    await storeB.initSessionStore()

    const bobSongId = storeB.startUvrSession(
      'Bob Own Song.mp3',
      3_500_000,
      'audio/mpeg',
      'separate',
      'local',
      'hash-bob-own',
    )
    await adapter.getRepository<UvrStemBlob>('uvrStemBlobs').create({
      sessionId: bobSongId,
      stemType: 'vocal',
      mimeType: 'audio/wav',
      data: new ArrayBuffer(8),
      size: 8,
      fileName: 'bob_vocal.wav',
    })
    expect(
      await storeB.completeUvrSession(
        bobSongId,
        { vocal: 'blob:bob' },
        { vocal: { duration: 150, size: 8 } },
      ),
    ).toBe(true)

    // Trigger both a bulk store save and cloud manifest publishing as User B.
    storeB.saveAllUvrSessions(storeB.getAllUvrSessions())
    await storeB.persistSessionDurable(storeB.getUvrSession(bobSongId)!)
    await publishLibraryManifests(storeB.getAllUvrSessions())

    // User B's cloud manifests must contain ONLY Bob's song, never Alice's!
    const bobManifests = await adapter
      .getRepository<SongManifest>('songManifests')
      .findAll({ where: { userId: 'user-bob' }, throwOnError: true })
    expect(bobManifests.map((m) => m.title)).toEqual(['Bob Own Song.mp3'])

    // And Alice's local IndexedDB record must retain userId === 'user-alice'.
    const [aliceRecord] = await adapter
      .getRepository<UvrSessionRecord>('uvrSessions')
      .findAll({ where: { appSessionId: aliceSongId }, throwOnError: true })
    expect(aliceRecord?.userId).toBe('user-alice')
  })
})
