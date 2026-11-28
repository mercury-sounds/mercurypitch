// Night music actions put a call our servers did not answer in words before the first-paint hook shows it.
// ============================================================

import { describe, expect, it, vi } from 'vitest'
import { ApiDeadlineError, ApiUnreachableError } from '@/db/api-fetch'
import { NO_ANSWER_TEXT } from '@/lib/no-answer-copy'
import type { NightMusicAction } from './night-music-import'
import { NightMusicActionError } from './night-music-import'
import { runNightMusicAction } from './run-night-music-action'

function actionFailingWith(failure: unknown): NightMusicAction {
  return {
    id: 'open-file',
    label: 'Open',
    detail: 'Open a file',
    run: () => Promise.reject(failure),
  }
}

function options() {
  return {
    signal: new AbortController().signal,
    isCurrent: () => true,
    initialSourceKey: 'song-1',
    sourceKey: () => 'song-1',
    resolveAccess: vi.fn(),
    warn: vi.fn(),
    report: vi.fn(),
  }
}

describe('a night music action whose call got no answer', () => {
  it('fails with plain copy, whichever of the two errors it met', async () => {
    for (const failure of [
      new ApiDeadlineError('https://api.test/api/uvr?code=1', 15000),
      new ApiUnreachableError('https://api.test/api/uvr'),
    ]) {
      const thrown = await runNightMusicAction(
        actionFailingWith(failure),
        options(),
      ).catch((caught: unknown) => caught)
      expect(thrown).toBeInstanceOf(Error)
      expect((thrown as Error).message).toBe(NO_ANSWER_TEXT)
      expect((thrown as Error).cause).toBe(failure)
    }
  })
})

describe('a night music action that failed some other way', () => {
  it('fails with the same error, its recovery intact', async () => {
    const recovery = { label: 'Sign in', run: vi.fn() }
    const failure = new NightMusicActionError('Sign in to split.', recovery)

    await expect(
      runNightMusicAction(actionFailingWith(failure), options()),
    ).rejects.toBe(failure)
  })

  it('fails as changed music when the stage moved on', async () => {
    const action = actionFailingWith(new Error('unreached'))
    await expect(
      runNightMusicAction(action, { ...options(), sourceKey: () => 'song-2' }),
    ).rejects.toThrow('The music on stage changed.')
  })
})
