// Studio song hold tests — the workspace reports which whole-song render runs for as long as it is mounted, and the hold names a take before a render, in words that say what to do.
import { createRoot, createSignal } from 'solid-js'
import { afterEach, describe, expect, it } from 'vitest'
import { setStudioTakeRunning } from './record/take-running'
import { reportStudioRenders, setStudioRenderRunning, studioRenderRunning, studioSongHeld, studioSongHold, } from './song-hold'

afterEach(() => {
  setStudioTakeRunning(false)
  setStudioRenderRunning(null)
})

function renders() {
  const [balance, setBalance] = createSignal(false)
  const [exporting, setExporting] = createSignal(false)
  const [compare, setCompare] = createSignal(false)
  let running!: () => boolean
  const dispose = createRoot((dispose) => {
    running = reportStudioRenders(
      { busy: balance },
      { busy: exporting },
      { busy: compare },
    )
    return dispose
  })
  return { running, setBalance, setExporting, setCompare, dispose }
}

describe('the workspace’s render report', () => {
  it('says which render of the whole song runs, and that none does once it ends', () => {
    // Arrange
    const song = renders()

    // Act, Assert
    song.setExporting(true)
    expect(studioRenderRunning()).toBe('export')
    expect(song.running()).toBe(true)
    song.setExporting(false)
    song.setCompare(true)
    expect(studioRenderRunning()).toBe('compare')
    song.setCompare(false)
    song.setBalance(true)
    expect(studioRenderRunning()).toBe('balance')
    song.setBalance(false)
    expect(studioRenderRunning()).toBeNull()
    expect(song.running()).toBe(false)
    song.dispose()
  })

  it('says no render runs once the workspace is gone, though one ran as it went', () => {
    // Arrange
    const song = renders()
    song.setExporting(true)

    // Act
    song.dispose()

    // Assert
    expect(studioRenderRunning()).toBeNull()
  })
})

describe('the song hold', () => {
  it('holds nothing while no take or render runs', () => {
    expect(studioSongHeld()).toBe(false)
    expect(studioSongHold('Stop the take to switch songs.')).toBeNull()
  })

  it('names the render that runs and the way out of it', () => {
    setStudioRenderRunning('export')
    expect(studioSongHold('Stop the take to switch songs.')).toBe(
      'Export is rendering this song. Let it finish, or cancel it.',
    )
    setStudioRenderRunning('compare')
    expect(studioSongHold('Stop the take to switch songs.')).toBe(
      'Compare is rendering this song. Let it finish, or cancel it.',
    )
    setStudioRenderRunning('balance')
    expect(studioSongHold('Stop the take to switch songs.')).toBe(
      'Auto-balance is measuring this song. Let it finish, or cancel it.',
    )
    expect(studioSongHeld()).toBe(true)
  })

  it('says the take first, in the words of the control it holds', () => {
    setStudioRenderRunning('export')
    setStudioTakeRunning(true)

    expect(studioSongHold('Stop the take to switch songs.')).toBe(
      'Stop the take to switch songs.',
    )
    expect(studioSongHeld()).toBe(true)
  })
})
