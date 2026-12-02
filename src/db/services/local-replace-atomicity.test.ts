// ============================================================
// Local replace atomicity — QuotaExceededError on replace must keep prior data
// ============================================================

import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest'
import 'fake-indexeddb/auto'
import { DexieAdapter } from '@/db/adapters/dexie-adapter'
import type {
  OfflinePitchAnalysisRecord,
  UvrStemBlob,
  WhisperTranscriptionRecord,
} from '@/db/entities'
import { setSessionStem } from '@/db/services/manual-stem-service'
import {
  loadPitchAnalysisFromDbStrict,
  savePitchAnalysisToDbStrict,
} from '@/db/services/session-pitch-analysis-service'
import {
  getStemBlobStrict,
  saveStemBlobDurable,
} from '@/db/services/uvr-service'
import {
  loadTranscriptionFromDbStrict,
  saveTranscriptionToDbStrict,
} from '@/db/services/whisper-transcription-db-service'
import { completeUvrSession, saveAllUvrSessions, startUvrSession } from '@/stores/uvr-store'

let adapter: DexieAdapter
vi.mock('@/db', () => ({ getDb: async () => adapter }))

beforeEach(() => {
  vi.restoreAllMocks()
  localStorage.clear()
  saveAllUvrSessions([])
  adapter = new DexieAdapter()
})

afterEach(async () => {
  await adapter.destroy()
})

describe('local replace operations preserve existing data when write fails', () => {
  it('preserves existing pitch analysis + manual edits when replacement hits QuotaExceededError', async () => {
    const sessionId = 'pitch-replace-song'
    await savePitchAnalysisToDbStrict(sessionId, {
      mergedNotes: [{ midi: 60, startTime: 0, duration: 1 }] as never[],
      segmentedNotes: [{ midi: 60, startTime: 0, duration: 1 }] as never[],
      pitchHistory: [],
      editLayer: { edits: [{ id: 'edit-1' }] } as never,
    })

    const repo = adapter.getRepository<OfflinePitchAnalysisRecord>(
      'offlinePitchAnalysis',
    )
    vi.spyOn(repo, 'create').mockRejectedValueOnce(
      new DOMException('Quota exceeded', 'QuotaExceededError'),
    )

    await expect(
      savePitchAnalysisToDbStrict(sessionId, {
        mergedNotes: [{ midi: 64, startTime: 0, duration: 2 }] as never[],
        segmentedNotes: [],
        pitchHistory: [],
      }),
    ).rejects.toThrow(/Quota exceeded/)

    const preserved = await loadPitchAnalysisFromDbStrict(sessionId)
    expect(preserved).not.toBeNull()
    expect(preserved?.mergedNotes).toHaveLength(1)
    expect(preserved?.editLayer).toEqual({ edits: [{ id: 'edit-1' }] })
  })

  it('preserves existing Whisper transcription when replacement hits QuotaExceededError', async () => {
    const sessionId = 'whisper-replace-song'
    await saveTranscriptionToDbStrict(sessionId, [
      { start: 0, end: 2, text: 'Keep my lyrics' },
    ])

    const repo = adapter.getRepository<WhisperTranscriptionRecord>(
      'whisperTranscriptions',
    )
    vi.spyOn(repo, 'create').mockRejectedValueOnce(
      new DOMException('Quota exceeded', 'QuotaExceededError'),
    )

    await expect(
      saveTranscriptionToDbStrict(sessionId, [
        { start: 0, end: 3, text: 'Too large replacement' },
      ]),
    ).rejects.toThrow(/Quota exceeded/)

    const preserved = await loadTranscriptionFromDbStrict(sessionId)
    expect(preserved).toEqual([{ start: 0, end: 2, text: 'Keep my lyrics' }])
  })

  it('preserves existing stem audio in setSessionStem when replacement hits QuotaExceededError', async () => {
    const sessionId = startUvrSession(
      'ManualSong',
      16,
      'audio/wav',
      'separate',
      'local',
    )
    const oldVocal = new Blob([new Uint8Array([10, 20, 30])], {
      type: 'audio/wav',
    })
    await saveStemBlobDurable(sessionId, 'vocal', oldVocal, 'old-vocal.wav')
    await completeUvrSession(sessionId, { vocal: 'blob:old' }, {})

    const repo = adapter.getRepository<UvrStemBlob>('uvrStemBlobs')
    vi.spyOn(repo, 'create').mockRejectedValue(
      new DOMException('Quota exceeded', 'QuotaExceededError'),
    )

    const replacement = new File([new Uint8Array([99, 98, 97])], 'new.wav', {
      type: 'audio/wav',
    })
    await expect(
      setSessionStem(sessionId, 'vocal', replacement),
    ).rejects.toThrow(/Storage is full/)

    const kept = await getStemBlobStrict(sessionId, 'vocal')
    expect(kept).not.toBeNull()
    expect(kept?.size).toBe(3)
  })
})
