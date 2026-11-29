// ============================================================
// Studio record card takes — the phone clip note's Takes, lent to the record card that covers the note while a lane is armed
// ============================================================
//
// On a phone the record card stands at the arrangement's foot, where the
// selected clip's note sits, and the note hides under it
// (StudioTimeline.module.css, .armed .phoneNote). Its Takes would be lost
// with it, so picking a take would mean disarming first. The note lends what
// its Takes button needs here while it is mounted, and the card's own Takes
// (StudioRecordCardTakes.tsx) opens the same list from it. The timeline and
// the card meet only through the workspace, which is why this is a module
// signal, as record-card-aside.ts is.
import type { Accessor } from 'solid-js'
import { createSignal } from 'solid-js'
import type { StudioCommand } from '@/lib/studio/model/commands'
import type { StudioAsset, StudioClip } from '@/lib/studio/model/types'

export interface StudioRecordCardTakesLoan {
  /** The selected clip, while it keeps more than one take; null otherwise. */
  clip: Accessor<StudioClip | null>
  assets: Accessor<ReadonlyMap<string, StudioAsset>>
  writable: Accessor<boolean>
  onCommand(command: StudioCommand): boolean
}

const [loan, setLoan] = createSignal<StudioRecordCardTakesLoan | null>(null)
let lent: StudioRecordCardTakesLoan | null = null

/** What the phone clip note lends the card, or null while no note is mounted. */
export const studioRecordCardTakes = loan

/** Lend the note's takes to the card; returns the call that takes them back, for the note's onCleanup. */
export function lendStudioRecordCardTakes(
  next: StudioRecordCardTakesLoan,
): () => void {
  lent = next
  setLoan(() => next)
  return () => {
    if (lent !== next) return
    lent = null
    setLoan(null)
  }
}
