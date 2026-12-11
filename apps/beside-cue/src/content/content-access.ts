// ============================================================
// Content access — the single free / Deluxe catalog boundary
// ============================================================
//
// Every content surface asks this catalog before it offers an item. Unknown
// ids fail closed as Deluxe so a newly shipped item cannot accidentally become
// free because one screen forgot to add a local `isPro` check.

export type ContentKind = 'pull' | 'voice-pack' | 'game' | 'learning-pack'
export type ContentTier = 'free' | 'deluxe'

export interface ContentCatalogEntry {
  readonly kind: ContentKind
  readonly id: string
  readonly tier: ContentTier
}

export const FREE_PULL_CONTENT_IDS = [
  'scrolling',
  'snacking',
  'familiar-ritual',
  'two-minute-pause',
  'one-tap-convenience',
  'avoidance',
] as const

export const DELUXE_PULL_CONTENT_IDS = [
  'the-thimble',
  'the-tab',
  'the-bookmark',
  'the-match',
  'the-pillow',
  'the-kettle',
  'the-ticker',
  'the-tape',
] as const

export const FREE_VOICE_PACK_CONTENT_IDS = [
  'corky',
  'the-scroll',
  'sugarlump',
  'the-usual',
  'ember',
  'dinger',
  'the-fog',
] as const

export const DELUXE_VOICE_PACK_CONTENT_IDS = DELUXE_PULL_CONTENT_IDS

export const FREE_GAME_CONTENT_IDS = [
  'mercs-journey',
  'the-glassworks',
] as const

export const DELUXE_GAME_CONTENT_IDS = [
  'the-cabinet',
  'the-hallway',
  'the-standing-wave',
  'the-sorting-line',
  'the-top-shelf',
  'ode-to-joy',
  'twinkle-twinkle',
  'frere-jacques',
  'fur-elise',
  'mountain-king',
  'habanera',
] as const

/** Future learning lines are bundled app releases, not downloadable packs. */
export const DELUXE_LEARNING_PACK_CONTENT_IDS = [
  'singing-foundations',
  'guitar-basics',
] as const

function entries(
  kind: ContentKind,
  ids: readonly string[],
  tier: ContentTier,
): readonly ContentCatalogEntry[] {
  return ids.map((id) => ({ kind, id, tier }))
}

export const CONTENT_CATALOG: readonly ContentCatalogEntry[] = Object.freeze([
  ...entries('pull', FREE_PULL_CONTENT_IDS, 'free'),
  ...entries('pull', DELUXE_PULL_CONTENT_IDS, 'deluxe'),
  ...entries('voice-pack', FREE_VOICE_PACK_CONTENT_IDS, 'free'),
  ...entries('voice-pack', DELUXE_VOICE_PACK_CONTENT_IDS, 'deluxe'),
  ...entries('game', FREE_GAME_CONTENT_IDS, 'free'),
  ...entries('game', DELUXE_GAME_CONTENT_IDS, 'deluxe'),
  ...entries('learning-pack', DELUXE_LEARNING_PACK_CONTENT_IDS, 'deluxe'),
])

export function contentEntry(
  kind: ContentKind,
  id: string,
): ContentCatalogEntry | undefined {
  return CONTENT_CATALOG.find((entry) => entry.kind === kind && entry.id === id)
}

/** Unknown content is treated as Deluxe until it is explicitly cataloged. */
export function contentTier(kind: ContentKind, id: string): ContentTier {
  return contentEntry(kind, id)?.tier ?? 'deluxe'
}

export function isDeluxeContent(kind: ContentKind, id: string): boolean {
  return contentTier(kind, id) === 'deluxe'
}

export function canAccessContent(
  kind: ContentKind,
  id: string,
  hasDeluxe: boolean,
): boolean {
  return !isDeluxeContent(kind, id) || hasDeluxe
}
