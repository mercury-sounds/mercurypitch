// ============================================================
// Merc stage — the app's way to put a live Merc on screen
// ============================================================
//
// mountMercStage never throws into the UI. Merc is decoration on top of an
// exercise, so when he cannot be drawn (no WebGL2, a shader the driver
// rejects, a context that never comes back) the stage reports ok: false and
// every method becomes a no-op; the exercise runs on without him. onFailure
// fires once, whenever that happens, so a host can swap in a still.
//
// A lost context (iOS drops it when the app goes to the background) is not a
// failure: the renderer rebuilds after the restore and ok stays true.
//
// A WebGL drawn on the CPU (SwiftShader, llvmpipe) is a Merc who cannot be
// drawn too: the app's GPU gate (gpu-gate.ts) says so, and the stage asks it
// before it asks for a context. There his first frame held a headless
// Chrome's main thread for 3 to 4 s (up to 7 s with six browsers running),
// and every later frame for about 55 ms, so the room under him stopped
// answering. The rooms mount him through here (MercView), so the
// gate covers them as it covers the lessons and MercPresence.

import type { MercQuality, MercState, MercView, MercViewName, } from './constants'
import { canRunLiveMerc, disableLiveMercForSession } from './gpu-gate'
import type { MercRenderer } from './renderer'
import { mount } from './renderer'
import type { MercVoice, SparkleSide } from './sim'
import type { GlideMouth } from './sim-glide'

export interface MercStageOptions {
  /**
   * Default 'medium': one sample per pixel at three quarters of the size,
   * about a quarter of High's GPU time.
   */
  quality?: MercQuality
  /** Draw over the page instead of the opaque #0d1117 stage. */
  transparent?: boolean
  /** Default 'front'. */
  view?: MercViewName | MercView
  /** Default 'idle'. */
  state?: MercState
  /** Default min(2, devicePixelRatio). */
  pixelRatio?: number
  /** Where a celebration's sparkles land. Default 'around'. */
  sparkles?: SparkleSide
  /**
   * Reduced motion, for the glide states: `ride` stands upright and `hum`'s
   * rings hold still and only fade. Default false.
   */
  still?: boolean
  /**
   * `hum`'s and `ride`'s sound rings from the front of his face while the
   * voice sounds. Default true; a room that draws its own sound there
   * turns them off.
   */
  rings?: boolean
  /**
   * His mouth while he hums or rides (GlideMouth). Default 'closed'; Lip
   * roll gives him a lip roll's buzzing lips.
   */
  mouth?: GlideMouth
  /** Called once, when Merc stops drawing for good (also during mount). */
  onFailure?: (reason: string) => void
  /**
   * Called once, when his shader has linked and his first frame is drawn
   * (the renderer's onReady). Never called when he cannot be drawn.
   */
  onReady?: () => void
}

export interface MercStage {
  /** False when Merc cannot be drawn; the methods are then no-ops. */
  readonly ok: boolean
  setState(name: MercState): void
  setVoice(voice: MercVoice): void
  /** Stops the frame loop (Merc holds his pose) until unpaused. */
  setPaused(paused: boolean): void
  /** Reduced motion turned on or off after mount (see `still`). */
  setStill(still: boolean): void
  /** Releases the loop, listeners, GL objects, the context and the canvas. */
  destroy(): void
}

const failedStage = (): MercStage => ({
  ok: false,
  setState() {},
  setVoice() {},
  setPaused() {},
  setStill() {},
  destroy() {},
})

const reasonOf = (err: unknown): string =>
  err instanceof Error ? err.message : String(err)

export function mountMercStage(
  container: HTMLElement,
  opts: MercStageOptions = {},
): MercStage {
  let reported = false
  const report = (err: unknown): void => {
    if (reported) return
    reported = true
    try {
      opts.onFailure?.(reasonOf(err))
    } catch (cbErr) {
      console.warn('[merc] onFailure threw:', cbErr)
    }
  }
  const reportRuntimeFailure = (err: unknown): void => {
    disableLiveMercForSession()
    report(err)
  }

  let destroyed = false
  const ready = (): void => {
    if (destroyed) return
    try {
      opts.onReady?.()
    } catch (cbErr) {
      console.warn('[merc] onReady threw:', cbErr)
    }
  }

  if (!canRunLiveMerc()) {
    report(new Error('WebGL2 is drawn on the CPU here'))
    return failedStage()
  }

  let renderer: MercRenderer
  try {
    renderer = mount(container, {
      quality: opts.quality ?? 'medium',
      transparent: opts.transparent ?? false,
      view: opts.view ?? 'front',
      state: opts.state ?? 'idle',
      pixelRatio: opts.pixelRatio,
      sparkles: opts.sparkles,
      still: opts.still,
      rings: opts.rings,
      glideMouth: opts.mouth,
      onFailure: reportRuntimeFailure,
      onReady: ready,
    })
  } catch (err) {
    console.warn('[merc] cannot draw Merc:', reasonOf(err))
    reportRuntimeFailure(err)
    return failedStage()
  }

  // Every call is guarded: a throw here would land in the host's handler.
  const guard = (fn: (r: MercRenderer) => void): void => {
    if (destroyed || !renderer.ok) return
    try {
      fn(renderer)
    } catch (err) {
      console.warn('[merc] stage call failed:', reasonOf(err))
      reportRuntimeFailure(err)
      destroyed = true
      try {
        renderer.destroy()
      } catch {
        // Already failing; nothing further to release safely.
      }
    }
  }

  return {
    get ok() {
      return !destroyed && renderer.ok
    },
    setState(name) {
      guard((r) => r.setState(name))
    },
    setVoice(voice) {
      guard((r) => r.setVoice(voice))
    },
    setPaused(paused) {
      guard((r) => r.setPaused(paused))
    },
    setStill(still) {
      guard((r) => r.setStill(still))
    },
    destroy() {
      if (destroyed) return
      destroyed = true
      try {
        renderer.destroy()
      } catch (err) {
        console.warn('[merc] destroy failed:', reasonOf(err))
      }
    },
  }
}
