// ============================================================
// Studio song hold — what leaving the open song would lose: a take, or a render of the whole song
// ============================================================
//
// Export, Compare and Auto-balance render the whole song in the workspace,
// and a take records there. Opening another song, the song list or a copy
// unmounts the workspace: a render ends without a word, and a take is cut
// off (its journal keeps it for the next visit). So everything that leaves
// waits for both: the sidebar's song list (StudioPage switchHold), Song
// options, the page's banner and the controller's own opens. The workspace
// reports its renders here, as the recorder reports its take in
// take-running.ts, and those read it instead of through every component
// between them.
import type { Accessor } from 'solid-js'
import { createEffect, createSignal, onCleanup } from 'solid-js'
import { studioTakeRunning } from './record/take-running'

export type StudioSongRender = 'export' | 'compare' | 'balance'

const [render, setRender] = createSignal<StudioSongRender | null>(null)

/** The render of the whole song running in the workspace, or null. */
export const studioRenderRunning = render

/** The workspace's report, each time a render starts or ends. */
export function setStudioRenderRunning(next: StudioSongRender | null): void {
  setRender(next)
}

interface StudioRenderJob {
  busy: Accessor<boolean>
}

/**
 * Report the workspace's Auto-balance, Export and Compare here for as long
 * as it is mounted. Returns whether any of them runs, the workspace's own
 * check (it holds edits and playback while one does).
 */
export function reportStudioRenders(
  balance: StudioRenderJob,
  exporter: StudioRenderJob,
  compare: StudioRenderJob,
): Accessor<boolean> {
  const running = (): StudioSongRender | null => {
    if (balance.busy()) return 'balance'
    if (exporter.busy()) return 'export'
    return compare.busy() ? 'compare' : null
  }
  createEffect(() => setRender(running()))
  onCleanup(() => setRender(null))
  return () => running() !== null
}

// The render's name and what to do, the same on every surface: each of the
// three has its own Cancel.
const RENDER_HOLDS: Readonly<Record<StudioSongRender, string>> = {
  export: 'Export is rendering this song. Let it finish, or cancel it.',
  compare: 'Compare is rendering this song. Let it finish, or cancel it.',
  balance: 'Auto-balance is measuring this song. Let it finish, or cancel it.',
}

/** True while a take or a whole-song render runs: leaving the song now would end it. */
export function studioSongHeld(): boolean {
  return studioTakeRunning() || render() !== null
}

/**
 * Why the song cannot be left now, or null. A take is named in `take`, the
 * words of the control it holds ("Stop the take to switch songs."); a
 * render names itself.
 */
export function studioSongHold(take: string): string | null {
  if (studioTakeRunning()) return take
  const running = render()
  return running === null ? null : RENDER_HOLDS[running]
}
