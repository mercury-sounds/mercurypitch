// ============================================================
// LicenseTextScreen: one entry of Licenses and credits, opened
// ============================================================
//
// W10 P3. Pushed over the list, under the entry's own name (ShellScreens
// titles it from licenses-list.ts). A song first says whose it is and under
// which license, the two as links; an MPL-2.0 library first links to its
// source, as that license asks. Then each of the entry's texts, as its
// authors wrapped it. A text is built only here, for the entry opened: the
// largest (ORT's notices) is about 325 KB. The list stays read while this
// is up, so Back to it reads nothing again.

import type { JSX } from 'solid-js'
import { createMemo, For, onCleanup, Show } from 'solid-js'
import './licenses.css'
import type { NoticeEntry } from './licenses-list'
import { noticesRead, openedNotice, releaseNoticesIfClosed, } from './licenses-list'

/** A page outside the app, inside a sentence; plain words without one. */
function Outside(props: {
  href: string | undefined
  testId?: string
  children: string
}): JSX.Element {
  return (
    <Show when={props.href} fallback={props.children}>
      {(href) => (
        <a
          class="mp-license__link"
          href={href()}
          target="_blank"
          rel="noopener noreferrer"
          data-testid={props.testId}
        >
          {props.children}
        </a>
      )}
    </Show>
  )
}

/** "{title} by {artist}, CC BY 4.0." with the title and the license linked. */
function SongLine(props: { entry: NoticeEntry }): JSX.Element {
  return (
    <p class="mp-set__caption mp-license__line" data-testid="license-song-line">
      <Outside href={props.entry.url}>{props.entry.name}</Outside>
      {props.entry.by === undefined ? '' : ` by ${props.entry.by}`}
      {', '}
      <Outside href={props.entry.licenseUrl}>
        {props.entry.licenseName ?? props.entry.license}
      </Outside>
      {'.'}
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
              <SongLine entry={entry()} />
            </Show>
            <Show
              when={entry().license === 'MPL-2.0' ? entry().source : undefined}
            >
              {(source) => (
                <p class="mp-set__caption mp-license__line">
                  <Outside href={source()} testId="license-source">
                    {source()}
                  </Outside>
                </p>
              )}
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
