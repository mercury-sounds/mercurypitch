// ============================================================
// LicenseTextScreen: one entry of Licenses and credits, opened
// ============================================================
//
// W10 P3. Pushed over the list, under the entry's own name (ShellScreens
// titles it from licenses-list.ts). A song first says whose it is and under
// which license, in words; an entry with pages to offer (a song's page and
// its license's, an MPL-2.0 library's source, as that license asks) has
// them as rows under that, in About's own link rows. No link sits inside a
// sentence: two padded targets on adjacent lines take each other's taps.
// Then each of the entry's texts, as its authors wrapped it. A text is built
// only here, for the entry opened: the largest (ORT's notices) is about
// 325 KB. The list stays read while this is up, so Back to it reads nothing
// again.

import type { JSX } from 'solid-js'
import { createMemo, For, onCleanup, Show } from 'solid-js'
import './licenses.css'
import type { NoticeEntry } from './licenses-list'
import { entryLinks, noticesRead, openedNotice, releaseNoticesIfClosed, } from './licenses-list'
import { SettingsGroup, SettingsLinkRow } from './SettingsList'

/** "{title} by {artist}, CC BY 4.0.": words only, its pages are rows. */
function SongCredit(props: { entry: NoticeEntry }): JSX.Element {
  return (
    <p class="mp-set__caption mp-license__line" data-testid="license-song-line">
      {props.entry.name}
      {props.entry.by === undefined ? '' : ` by ${props.entry.by}`}
      {`, ${props.entry.licenseName ?? props.entry.license}.`}
    </p>
  )
}

export function LicenseTextScreen(): JSX.Element {
  onCleanup(releaseNoticesIfClosed)

  const texts = createMemo(() => {
    const now = noticesRead()
    const entry = openedNotice()
    if (now.state !== 'ready' || entry === null) return []
    return (entry.texts ?? [])
      .map((id) => now.notices.texts[id])
      .filter((text): text is string => typeof text === 'string')
  })

  return (
    <div class="mp-set" data-testid="license-text-screen">
      <Show when={openedNotice()}>
        {(entry) => (
          <>
            <Show when={entry().group === 'songs'}>
              <SongCredit entry={entry()} />
            </Show>
            <Show when={entryLinks(entry()).length > 0}>
              <SettingsGroup id="license-links">
                <For each={entryLinks(entry())}>
                  {(link) => (
                    <SettingsLinkRow
                      id={link.id}
                      label={link.label}
                      sub={link.host}
                      href={link.href}
                    />
                  )}
                </For>
              </SettingsGroup>
            </Show>
          </>
        )}
      </Show>
      <For each={texts()}>
        {(text) => (
          <pre class="mp-license__text" data-testid="license-text">
            {text}
          </pre>
        )}
      </For>
    </div>
  )
}
