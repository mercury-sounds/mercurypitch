// Studio song options — local project identity, copies, backups, how new audio is kept, and deletion.
import { Show } from 'solid-js'
import { ChevronDown, Copy, Download, MusicLibrary, Trash2, } from '@/components/icons'
import { studioSongHeld, studioSongHold } from '../song-hold'
import { StudioStorageSettings } from '../storage/StudioStorageSettings'
import styles from '../StudioPage.module.css'
import type { StudioController } from '../useStudioController'

interface Props {
  studio: StudioController
  writable: boolean
  processing?: boolean
  onLibrary(): void
  onBackup(): void
  onDelete(): void
  onFork(): void
}
// All songs, Duplicate song and Delete project leave the song, which would
// cut off a take or end a render; a backup, like Duplicate, first takes the
// song's audio, which stops the song a take records over. So all four wait
// for a take, as the sidebar's song list does (song-hold.ts); the render
// already holds the last three. aria-disabled, as the list's rows are: a
// take started with R keeps the focus where it was.
const TAKE_HOLD = 'Stop the take to leave or copy this song.'

export function StudioSongPanel(props: Props) {
  const held = () => (studioSongHeld() ? 'true' : undefined)
  return (
    <div class={styles.detailsFields}>
      <label class={styles.stackedField}>
        <span>Project name</span>
        <input
          aria-label="Project name"
          value={props.studio.project()!.title}
          maxLength={160}
          disabled={!props.writable}
          onChange={(event) => {
            if (!props.studio.rename(event.currentTarget.value))
              event.currentTarget.value = props.studio.project()!.title
          }}
        />
      </label>
      <div class={styles.menuList}>
        <button
          type="button"
          class={styles.menuItem}
          disabled={props.studio.busy() || props.studio.hasUnsavedChanges()}
          aria-disabled={held()}
          onClick={() => {
            if (!studioSongHeld()) props.onLibrary()
          }}
        >
          <MusicLibrary />
          <span>All songs</span>
          <ChevronDown />
        </button>
        <button
          type="button"
          class={styles.menuItem}
          disabled={props.studio.busy() || props.processing}
          aria-disabled={held()}
          onClick={() => {
            if (!studioSongHeld()) props.onFork()
          }}
        >
          <Copy />
          <span>Duplicate song</span>
        </button>
        <button
          type="button"
          class={styles.menuItem}
          disabled={props.studio.busy() || props.processing}
          aria-disabled={held()}
          onClick={() => {
            if (!studioSongHeld()) props.onBackup()
          }}
        >
          <Download />
          <span>Save project backup</span>
        </button>
      </div>
      <Show when={studioSongHold(TAKE_HOLD)}>
        {(line) => (
          <p role="status" class={styles.help} data-studio-song-hold="">
            {line()}
          </p>
        )}
      </Show>
      <p class={styles.help}>
        A backup holds your arrangement and copied audio. Saved projects stay in
        this browser.
      </p>
      <div class={styles.fieldDivider} />
      <StudioStorageSettings
        assets={props.studio.assets()}
        protection={props.studio.protection()}
      />
      <div class={styles.fieldDivider} />
      <button
        type="button"
        class={`${styles.menuItem} ${styles.menuDanger}`}
        disabled={
          !props.writable ||
          props.studio.busy() ||
          props.studio.hasUnsavedChanges()
        }
        aria-disabled={held()}
        onClick={() => {
          if (!studioSongHeld()) props.onDelete()
        }}
      >
        <Trash2 />
        <span>Delete project</span>
      </button>
    </div>
  )
}
