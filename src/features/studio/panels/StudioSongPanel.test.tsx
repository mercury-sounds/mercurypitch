// Studio song options tests — All songs, Duplicate song, Save project backup and Delete project wait for a take, as the sidebar's song list does, and All songs waits for a whole-song render too: each one leaves the song or takes its audio. They say why under the list.
import { cleanup, fireEvent, render, screen } from '@solidjs/testing-library'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { setStudioTakeRunning } from '../record/take-running'
import { setStudioRenderRunning } from '../song-hold'
import type { StudioController } from '../useStudioController'
import { StudioSongPanel } from './StudioSongPanel'

afterEach(() => {
  cleanup()
  setStudioTakeRunning(false)
  setStudioRenderRunning(null)
})

const BUTTONS = [
  'All songs',
  'Duplicate song',
  'Save project backup',
  'Delete project',
]

function mountPanel(writable = true) {
  const studio = {
    project: () => ({ id: 'one', title: 'Window seat' }),
    busy: () => false,
    hasUnsavedChanges: () => false,
    assets: () => [],
    protection: () => null,
    rename: vi.fn(() => true),
  } as unknown as StudioController
  const actions = {
    onLibrary: vi.fn(),
    onFork: vi.fn(),
    onBackup: vi.fn(),
    onDelete: vi.fn(),
  }
  render(() => (
    <StudioSongPanel studio={studio} writable={writable} {...actions} />
  ))
  return actions
}

const button = (name: string) => screen.getByRole('button', { name })

describe('Song options while a take records', () => {
  it('holds every button that leaves or copies the song, and says why', () => {
    // Arrange
    const actions = mountPanel()
    setStudioTakeRunning(true)

    // Act
    for (const name of BUTTONS) fireEvent.click(button(name))

    // Assert
    for (const name of BUTTONS)
      expect(button(name)).toHaveAttribute('aria-disabled', 'true')
    expect(screen.getByRole('status')).toHaveTextContent(
      'Stop the take to leave or copy this song.',
    )
    for (const action of Object.values(actions))
      expect(action).not.toHaveBeenCalled()
  })

  it('lets them go once the take is kept', () => {
    // Arrange
    const actions = mountPanel()
    setStudioTakeRunning(true)
    setStudioTakeRunning(false)

    // Act
    fireEvent.click(button('All songs'))

    // Assert
    expect(button('All songs')).not.toHaveAttribute('aria-disabled')
    expect(screen.queryByRole('status')).toBeNull()
    expect(actions.onLibrary).toHaveBeenCalledOnce()
  })
})

describe('Song options while Export renders', () => {
  it('holds All songs, which would end the render, and says how to end it', () => {
    // Arrange
    const actions = mountPanel()
    setStudioRenderRunning('export')

    // Act
    fireEvent.click(button('All songs'))

    // Assert
    expect(button('All songs')).toHaveAttribute('aria-disabled', 'true')
    expect(screen.getByRole('status')).toHaveTextContent(
      'Export is rendering this song. Let it finish, or cancel it.',
    )
    expect(actions.onLibrary).not.toHaveBeenCalled()
  })
})
