// Studio workspace notices tests — once editing went to another tab, Edit in this tab reopens the song, so it waits for an Export running here, or a take, and says why.
import { cleanup, fireEvent, render, screen } from '@solidjs/testing-library'
import { afterEach, describe, expect, it, vi } from 'vitest'
import type { StudioRecorderHandle } from './record/useStudioRecorder'
import { setStudioRenderRunning } from './song-hold'
import type { StudioWorkspaceNoticesProps } from './StudioWorkspaceNotices'
import { StudioWorkspaceNotices } from './StudioWorkspaceNotices'

afterEach(() => {
  cleanup()
  setStudioRenderRunning(null)
})

function mountReadOnly() {
  const studio = {
    writable: () => false,
    problem: () => null,
    busy: () => false,
    takeOver: vi.fn(async () => {}),
    importing: () => false,
    cancelImport: vi.fn(),
    importRefusal: () => null,
    dismissImportRefusal: vi.fn(),
    editRefusal: () => null,
    dismissEditRefusal: vi.fn(),
  } satisfies StudioWorkspaceNoticesProps['studio']
  const recorder = {
    recovery: () => [],
    phase: () => 'idle',
    view: () => ({ error: null, notice: null, notices: [] }),
    laneName: () => null,
  } as unknown as StudioRecorderHandle
  render(() => (
    <StudioWorkspaceNotices
      preparing={false}
      onShowProgress={vi.fn()}
      onShowSound={vi.fn()}
      error={null}
      studio={studio}
      recorder={recorder}
    />
  ))
  return studio
}

describe('Edit in this tab', () => {
  it('waits for an Export running in this tab, and says how to end it', () => {
    // Arrange
    const studio = mountReadOnly()
    setStudioRenderRunning('export')

    // Act
    fireEvent.click(screen.getByRole('button', { name: 'Edit in this tab' }))

    // Assert
    expect(
      screen.getByRole('button', { name: 'Edit in this tab' }),
    ).toBeDisabled()
    expect(screen.getByRole('status')).toHaveTextContent(
      'Export is rendering this song. Let it finish, or cancel it.',
    )
    expect(studio.takeOver).not.toHaveBeenCalled()
  })

  it('takes over once nothing runs', () => {
    // Arrange
    const studio = mountReadOnly()

    // Act
    fireEvent.click(screen.getByRole('button', { name: 'Edit in this tab' }))

    // Assert
    expect(studio.takeOver).toHaveBeenCalledOnce()
  })
})
