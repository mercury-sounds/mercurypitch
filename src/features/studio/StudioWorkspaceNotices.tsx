// Studio workspace notices — the rows above the arrangement: song audio being prepared, playback, editing elsewhere, an import and why one was refused, and recording. Why playback, a preview or Auto-balance failed is said once as the app's notice, never as a bar that stays; a refused edit is said in a dialog to acknowledge. The record card floats over the lanes instead, so it mounts after the timeline.
import { Show } from 'solid-js'
import { StudioRecordNotices } from './record/StudioRecordNotices'
import type { StudioRecorderHandle } from './record/useStudioRecorder'
import { studioSongHeld, studioSongHold } from './song-hold'
import { StudioPlaybackNotice } from './sound/StudioPlaybackNotice'
import { StudioEditRefusalDialog, useStudioFailureNotice, } from './StudioFailureNotices'
import styles from './StudioPage.module.css'
import type { StudioController } from './useStudioController'

export { StudioRecordStatus } from './record/StudioRecordNotices'

export interface StudioWorkspaceNoticesProps {
  /** Export, Compare or auto-balance prepare song audio away from their panel. */
  preparing: boolean
  onShowProgress(): void
  onShowSound(): void
  /** Why playback, a preview or Auto-balance failed, in words for people. */
  error: string | null
  studio: Pick<
    StudioController,
    | 'writable'
    | 'problem'
    | 'busy'
    | 'takeOver'
    | 'importing'
    | 'cancelImport'
    | 'importRefusal'
    | 'dismissImportRefusal'
    | 'editRefusal'
    | 'dismissEditRefusal'
  >
  recorder: StudioRecorderHandle
}

export function StudioWorkspaceNotices(props: StudioWorkspaceNoticesProps) {
  useStudioFailureNotice(() => props.error)
  return (
    <>
      <Show when={props.preparing}>
        <div class={styles.notice} role="status">
          <p>Preparing song audio…</p>
          <button
            type="button"
            class={styles.button}
            onClick={() => props.onShowProgress()}
          >
            Show progress
          </button>
        </div>
      </Show>
      <StudioPlaybackNotice onShow={() => props.onShowSound()} />
      {/* A song that lost its editing here says so in the page's banner,
          which offers the takeover too: one banner, not two. */}
      <Show when={!props.studio.writable() && props.studio.problem() === null}>
        <div class={styles.notice}>
          <p>
            This project is open in another tab, or editing has expired here.
          </p>
          <button
            type="button"
            class={styles.button}
            disabled={props.studio.busy() || studioSongHeld()}
            onClick={() => void props.studio.takeOver()}
          >
            Edit in this tab
          </button>
          {/* Taking over reopens the song, which would end an Export
              running in this tab, or cut off a take. */}
          <Show when={studioSongHold('Stop the take to edit in this tab.')}>
            {(line) => (
              <p class={styles.help} role="status" data-studio-song-hold="">
                {line()}
              </p>
            )}
          </Show>
        </div>
      </Show>
      <Show when={props.studio.importing()}>
        <div class={styles.notice} role="status">
          <p>Preparing audio…</p>
          <button
            type="button"
            class={styles.button}
            onClick={() => props.studio.cancelImport()}
          >
            Cancel import
          </button>
        </div>
      </Show>
      {/* A refused file or take is not a failed save: it has a notice of its
          own, and nothing to copy, back up or reload. */}
      <Show when={props.studio.importRefusal()}>
        {(refusal) => (
          <div class={styles.notice} role="alert" data-studio-import-refusal="">
            <p>{refusal()}</p>
            <button
              type="button"
              class={styles.textButton}
              onClick={() => props.studio.dismissImportRefusal()}
            >
              Dismiss
            </button>
          </div>
        )}
      </Show>
      <StudioRecordNotices recorder={props.recorder} />
      <StudioEditRefusalDialog
        refusal={props.studio.editRefusal()}
        onDismiss={() => props.studio.dismissEditRefusal()}
      />
    </>
  )
}
