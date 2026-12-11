// ============================================================
// The Karaoke guide's find-by-singing section, per build
// ============================================================
//
// The section is named Mercury Sing on every build and never says Shazam.
// Its steps name what the singer sees: a microphone to tap, not a Listen
// button. On the web a match opens the mixer; on the phone it goes back to
// the Karaoke room. On the web a voice tip names "Mercury sing", which
// opens the full-screen listener from any tab of the app or from the
// Karaoke Night stage; the phone has no voice control here and names none.
// The settings tip names the path the singer can actually follow:
// Settings, Karaoke, Mercury Sing on the web, and More, Settings, Karaoke,
// Find by singing on the phone, which has no denoise switch to mention.
//
// `IS_NATIVE_BUILD` is a build constant, so each case imports the guide
// afresh under a mocked `@/lib/native-build`.

import { cleanup, fireEvent, render, screen } from '@solidjs/testing-library'
import { afterEach, describe, expect, it, vi } from 'vitest'

async function renderGuide(isNative: boolean): Promise<void> {
  vi.resetModules()
  vi.doMock('@/lib/native-build', async (importOriginal) => ({
    ...((await importOriginal()) as Record<string, unknown>),
    IS_NATIVE_BUILD: isNative,
    CAN_TAKE_PAYMENT: !isNative,
  }))
  const { UvrGuide } = await import('@/components/UvrGuide')
  render(() => <UvrGuide />)
}

const stepCount = (): number =>
  screen.getAllByRole('button', { name: /^Go to step \d+$/ }).length

/** Every section's title and words, walked one step at a time. */
function everySection(): string {
  const texts: string[] = []
  for (let step = 1; step <= stepCount(); step += 1) {
    fireEvent.click(screen.getByRole('button', { name: `Go to step ${step}` }))
    texts.push(document.body.textContent ?? '')
  }
  return texts.join('\n')
}

function openLastSection(): string {
  fireEvent.click(
    screen.getByRole('button', { name: `Go to step ${stepCount()}` }),
  )
  return document.body.textContent ?? ''
}

const IMPORT_BUDGET_MS = 30_000

afterEach(() => {
  cleanup()
  vi.doUnmock('@/lib/native-build')
  vi.resetModules()
})

describe('the guide names Mercury Sing', () => {
  for (const isNative of [false, true]) {
    it(
      `on the ${isNative ? 'phone' : 'web'}, and no section says Shazam`,
      async () => {
        await renderGuide(isNative)

        expect(everySection()).not.toMatch(/shazam/i)
        openLastSection()
        expect(
          screen.getByRole('heading', { name: /Mercury Sing/ }),
        ).toBeInTheDocument()
      },
      IMPORT_BUDGET_MS,
    )
  }
})

describe('the Mercury Sing section', () => {
  it(
    'on the web names Mercury sing, its steps and the web Settings path',
    async () => {
      await renderGuide(false)
      const text = openLastSection()

      expect(text).toContain(
        'Say “Mercury sing” with voice control on, and a full-screen listener opens from any tab of the app or from the Karaoke Night stage.',
      )
      expect(text).toContain('Tap the microphone')
      expect(text).not.toContain('Press Listen')
      expect(text).toContain('Straight to the mixer')
      expect(text).toContain('Settings → Karaoke → Mercury Sing')
      expect(text).toContain('denoised')
      expect(text).not.toContain('More →')
    },
    IMPORT_BUDGET_MS,
  )

  it(
    "on the phone names no voice phrase, the room, and the phone's own Settings path",
    async () => {
      await renderGuide(true)
      const text = openLastSection()

      expect(text).not.toMatch(/\bsay\b/i)
      expect(text).not.toMatch(/voice control/i)
      expect(text).not.toMatch(/listener/i)
      expect(text).toContain('Tap the microphone')
      expect(text).not.toContain('Press Listen')
      expect(text).not.toMatch(/mixer/i)
      expect(text).toContain('Back to the room')
      expect(text).toContain('The Karaoke room plays the match, ready to sing.')
      expect(text).toContain('More → Settings → Karaoke → Find by singing')
      expect(text).not.toContain('denoise')
    },
    IMPORT_BUDGET_MS,
  )
})
