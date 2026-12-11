// ============================================================
// Content access tests — free invariants and fail-closed additions
// ============================================================

import { describe, expect, it } from 'vitest'
import { canAccessContent, CONTENT_CATALOG, DELUXE_GAME_CONTENT_IDS, DELUXE_LEARNING_PACK_CONTENT_IDS, DELUXE_PULL_CONTENT_IDS, DELUXE_VOICE_PACK_CONTENT_IDS, FREE_GAME_CONTENT_IDS, FREE_PULL_CONTENT_IDS, FREE_VOICE_PACK_CONTENT_IDS, } from './content-access'
import { canAccessVoiceLine, CANONICAL_VOICE_LINES } from './voice-lines'

describe('content access catalog', () => {
  it('has one unambiguous tier for every catalog entry', () => {
    const keys = CONTENT_CATALOG.map((entry) => `${entry.kind}:${entry.id}`)
    expect(new Set(keys).size).toBe(keys.length)
    expect(
      CONTENT_CATALOG.every(
        (entry) => entry.tier === 'free' || entry.tier === 'deluxe',
      ),
    ).toBe(true)
  })

  it('keeps the free Pulls and introduction playable without Deluxe', () => {
    for (const id of FREE_PULL_CONTENT_IDS)
      expect(canAccessContent('pull', id, false)).toBe(true)
    for (const id of FREE_GAME_CONTENT_IDS)
      expect(canAccessContent('game', id, false)).toBe(true)
  })

  it('locks the current premium catalog and future learning lines', () => {
    for (const id of DELUXE_PULL_CONTENT_IDS)
      expect(canAccessContent('pull', id, false)).toBe(false)
    for (const id of DELUXE_VOICE_PACK_CONTENT_IDS)
      expect(canAccessContent('voice-pack', id, false)).toBe(false)
    for (const id of DELUXE_GAME_CONTENT_IDS)
      expect(canAccessContent('game', id, false)).toBe(false)
    for (const id of DELUXE_LEARNING_PACK_CONTENT_IDS)
      expect(canAccessContent('learning-pack', id, false)).toBe(false)
  })

  it('opens every catalog item for Deluxe and locks unknown ids', () => {
    for (const entry of CONTENT_CATALOG)
      expect(canAccessContent(entry.kind, entry.id, true)).toBe(true)
    expect(canAccessContent('game', 'future-unlisted-game', false)).toBe(false)
  })

  it('maps all 24 premium voice lines to Deluxe voice packs', () => {
    const premium = CANONICAL_VOICE_LINES.filter((line) =>
      DELUXE_VOICE_PACK_CONTENT_IDS.includes(line.speakerId as never),
    )
    expect(premium).toHaveLength(24)
    expect(premium.every((line) => !canAccessVoiceLine(line, false))).toBe(true)
    expect(premium.every((line) => canAccessVoiceLine(line, true))).toBe(true)
    expect(
      CANONICAL_VOICE_LINES.filter((line) =>
        FREE_VOICE_PACK_CONTENT_IDS.includes(line.speakerId as never),
      ).every((line) => canAccessVoiceLine(line, false)),
    ).toBe(true)
  })
})
