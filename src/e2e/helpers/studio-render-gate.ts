// Studio render gate for browser tests — hold every offline render at its start until the test lets it go, so an Export, Compare or Auto-balance stays running for as long as a check needs it.
import type { Page } from '@playwright/test'

interface GateWindow {
  __studioHoldRenders?: () => void
  __studioReleaseRenders?: () => void
}

/**
 * Wrap OfflineAudioContext's startRendering before the page loads. Renders
 * run as usual until `holdStudioRenders`; from then on each one waits at its
 * start until `releaseStudioRenders`.
 */
export async function installStudioRenderGate(page: Page): Promise<void> {
  await page.addInitScript(() => {
    const gateWindow = window as unknown as GateWindow
    let gate: Promise<void> | null = null
    gateWindow.__studioHoldRenders = () => {
      gate = new Promise((release) => {
        gateWindow.__studioReleaseRenders = () => {
          gate = null
          release()
        }
      })
    }
    const start = OfflineAudioContext.prototype.startRendering
    OfflineAudioContext.prototype.startRendering = async function (
      this: OfflineAudioContext,
    ) {
      if (gate) await gate
      return start.call(this)
    }
  })
}

export async function holdStudioRenders(page: Page): Promise<void> {
  await page.evaluate(() =>
    (window as unknown as GateWindow).__studioHoldRenders?.(),
  )
}

export async function releaseStudioRenders(page: Page): Promise<void> {
  await page.evaluate(() =>
    (window as unknown as GateWindow).__studioReleaseRenders?.(),
  )
}
