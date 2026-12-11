// ============================================================
// LyricsUploader — manual lyrics: drop a file, paste text, or open LRCLIB
// ============================================================
// The "add your own" half of the lyrics finder, shown beneath the LRCLIB
// search on every surface (studio panel + zen stage). `compact` drops the
// heading when the surrounding context already says "no synced lyrics".

import type { Component } from 'solid-js'
import { createSignal, Show } from 'solid-js'
import { FileText, FileUpload, MagnifyingGlass } from './icons'
import styles from './LyricsUploader.module.css'

export interface LyricsUploadResult {
  text: string
  format: 'txt' | 'lrc'
  filename: string
}

interface LyricsUploaderProps {
  onUpload: (result: LyricsUploadResult) => void
  suggestion?: string
  onDismiss?: () => void
  searchUrl?: string
  /** Hide the "No lyrics found" heading when the surface already frames it. */
  compact?: boolean
}

const isLrcText = (text: string): boolean =>
  /^\[\d{1,3}:\d{2}/.test(text.trim())

const safeBase = (suggestion: string | undefined, fallback: string): string =>
  suggestion != null && suggestion.trim() !== ''
    ? suggestion.replace(/[^a-zA-Z0-9_-]/g, '_')
    : fallback

export const LyricsUploader: Component<LyricsUploaderProps> = (props) => {
  const [dragOver, setDragOver] = createSignal(false)
  const [error, setError] = createSignal('')
  const [loading, setLoading] = createSignal(false)
  const [showPasteArea, setShowPasteArea] = createSignal(false)
  const [pastedText, setPastedText] = createSignal('')

  const readFile = (file: File): void => {
    setError('')
    const ext = file.name.split('.').pop()?.toLowerCase()
    if (ext !== 'txt' && ext !== 'lrc') {
      setError('That file type is not supported — drop a .txt or .lrc.')
      return
    }
    setLoading(true)
    const reader = new FileReader()
    reader.onload = () => {
      const text = reader.result as string
      if (!text.trim()) {
        setError('That file looks empty.')
        setLoading(false)
        return
      }
      setLoading(false)
      props.onUpload({ text, format: ext, filename: file.name })
    }
    reader.onerror = () => {
      setError("Couldn't read that file. Try another.")
      setLoading(false)
    }
    reader.readAsText(file)
  }

  const submitText = (text: string): void => {
    const isLrc = isLrcText(text)
    props.onUpload({
      text,
      format: isLrc ? 'lrc' : 'txt',
      filename: `${safeBase(props.suggestion, 'pasted')}.${isLrc ? 'lrc' : 'txt'}`,
    })
  }

  const handlePasteSubmit = (): void => {
    setError('')
    const text = pastedText().trim()
    if (!text) {
      setError('Paste or type some lyrics first.')
      return
    }
    submitText(text)
  }

  // Try the clipboard directly; fall back to the textarea if the browser
  // blocks it (or there's nothing useful on the clipboard).
  const handlePasteChip = (): void => {
    // Read reactive props synchronously — the async clipboard callback below
    // isn't a tracked scope.
    const onUpload = props.onUpload
    const suggestion = props.suggestion
    navigator.clipboard
      .readText()
      .then((text) => {
        const trimmed = text.trim()
        if (trimmed.length === 0) {
          setShowPasteArea(true)
          return
        }
        const isLrc = isLrcText(trimmed)
        onUpload({
          text: trimmed,
          format: isLrc ? 'lrc' : 'txt',
          filename: `${safeBase(suggestion, 'pasted')}.${isLrc ? 'lrc' : 'txt'}`,
        })
      })
      .catch(() => setShowPasteArea(true))
  }

  const handlePasteFromClipboard = async (): Promise<void> => {
    try {
      setPastedText(await navigator.clipboard.readText())
    } catch {
      setError('Your browser blocked clipboard access — paste with Ctrl+V.')
    }
  }

  const handleDrop = (e: DragEvent): void => {
    e.preventDefault()
    setDragOver(false)
    const file = e.dataTransfer?.files?.[0]
    if (file) readFile(file)
  }

  const handleChange = (e: Event): void => {
    const file = (e.currentTarget as HTMLInputElement).files?.[0]
    if (file) readFile(file)
  }

  return (
    <div
      class={styles.root}
      classList={{ [styles.rootCompact]: props.compact === true }}
    >
      <Show when={props.compact !== true}>
        <div class={styles.message}>
          <FileText />
          <span class={styles.title}>
            No lyrics found
            {(props.suggestion ?? '') !== ''
              ? ` for "${props.suggestion}"`
              : ''}
          </span>
          <span class={styles.hint}>Add your own to sing in time.</span>
        </div>
      </Show>

      <label
        class={styles.drop}
        classList={{ [styles.dropOver]: dragOver() }}
        onDragOver={(e) => {
          e.preventDefault()
          setDragOver(true)
        }}
        onDragLeave={() => setDragOver(false)}
        onDrop={handleDrop}
      >
        <input type="file" accept=".txt,.lrc" onChange={handleChange} hidden />
        <Show
          when={!loading()}
          fallback={<span class={styles.loading}>Reading file…</span>}
        >
          <span class={styles.dropIcon}>
            <FileUpload />
          </span>
          <span class={styles.dropLabel}>Drop a .lrc or .txt, or browse</span>
          <span class={styles.dropHint}>
            Timed .lrc syncs to the beat · .txt shows the words
          </span>
        </Show>
      </label>

      <Show
        when={!showPasteArea()}
        fallback={
          <div class={styles.pasteArea}>
            <div class={styles.pasteToolbar}>
              <span class={styles.pasteTitle}>Paste your lyrics</span>
              <button
                class={styles.pasteRead}
                onClick={() => void handlePasteFromClipboard()}
                title="Read from clipboard"
              >
                Read clipboard
              </button>
            </div>
            <textarea
              class={styles.pasteTextarea}
              placeholder="Paste or type the lyrics here…"
              value={pastedText()}
              onInput={(e) => setPastedText(e.currentTarget.value)}
              rows="6"
            />
            <div class={styles.pasteActions}>
              <button
                class={`${styles.btn} ${styles.btnGhost}`}
                onClick={() => setShowPasteArea(false)}
              >
                Cancel
              </button>
              <button
                class={`${styles.btn} ${styles.btnPrimary}`}
                onClick={handlePasteSubmit}
              >
                Use these lyrics
              </button>
            </div>
          </div>
        }
      >
        <div class={styles.actions}>
          <button
            class={styles.chip}
            onClick={handlePasteChip}
            title="Paste lyrics"
          >
            <svg
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <rect x="8" y="2" width="8" height="4" rx="1" ry="1" />
              <path d="M16 4h2a2 2 0 012 2v14a2 2 0 01-2 2H6a2 2 0 01-2-2V6a2 2 0 012-2h2" />
            </svg>
            Paste lyrics
          </button>
          <Show when={props.searchUrl}>
            <a
              class={styles.chip}
              href={props.searchUrl!}
              target="_blank"
              rel="noopener noreferrer"
            >
              <MagnifyingGlass />
              Open LRCLIB
            </a>
          </Show>
        </div>
      </Show>

      <Show when={error()}>
        <span class={styles.error}>{error()}</span>
      </Show>

      <Show when={props.onDismiss}>
        <button class={styles.skip} onClick={() => props.onDismiss?.()}>
          Skip for now
        </button>
      </Show>
    </div>
  )
}

/** Legacy empty string export for backwards compatibility with tests and callers. */
export const LyricsUploaderStyles = ''
