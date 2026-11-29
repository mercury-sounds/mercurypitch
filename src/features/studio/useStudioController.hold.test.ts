// Studio controller song hold tests — Duplicate song, Edit in this tab and Reload open a song past the switch's checks, and wait for a take or a whole-song render as a switch does: opening a song unmounts the workspace that runs them.
import { createRoot } from 'solid-js'
import { afterEach, describe, expect, it } from 'vitest'
import { controllerServiceFixture } from './controller/controller.fixture'
import { setStudioTakeRunning } from './record/take-running'
import { setStudioRenderRunning } from './song-hold'
import type { StudioController } from './useStudioController'
import { useStudioController } from './useStudioController'

const cleanups: (() => void)[] = []
afterEach(() => {
  for (const cleanup of cleanups.splice(0)) cleanup()
  setStudioTakeRunning(false)
  setStudioRenderRunning(null)
})

async function songOne() {
  const service = controllerServiceFixture()
  let controller!: StudioController
  createRoot((dispose) => {
    cleanups.push(dispose)
    controller = useStudioController({ service, createId: () => 'id' })
  })
  await controller.open('one')
  return { controller, service }
}

const holds: [string, () => void][] = [
  ['a take records', () => setStudioTakeRunning(true)],
  ['Export renders', () => setStudioRenderRunning('export')],
  ['Auto-balance measures', () => setStudioRenderRunning('balance')],
]

describe.each(holds)('while %s', (_, hold) => {
  it('makes no copy and stays on the song', async () => {
    // Arrange
    const { controller, service } = await songOne()
    hold()

    // Act
    await controller.fork()

    // Assert
    expect(service.forkProject).not.toHaveBeenCalled()
    expect(controller.project()?.id).toBe('one')
  })

  it('neither takes over editing nor reloads the song', async () => {
    // Arrange
    const { controller, service } = await songOne()
    hold()

    // Act
    await controller.takeOver()
    await controller.discardAndReload()

    // Assert
    expect(service.loadProject).toHaveBeenCalledOnce()
    expect(controller.loading()).toBe(false)
  })
})

describe('a whole-song render', () => {
  it('refuses a switch to another song, and says how to end it', async () => {
    // Arrange
    const { controller, service } = await songOne()
    setStudioRenderRunning('compare')

    // Act
    await controller.open('two')

    // Assert
    expect(controller.project()?.id).toBe('one')
    expect(service.loadProject).toHaveBeenCalledOnce()
    expect(controller.problem()).toBe(
      'Compare is rendering this song. Let it finish, or cancel it.',
    )
  })

  it('lets the copy go ahead once it has finished', async () => {
    // Arrange
    const { controller, service } = await songOne()
    setStudioRenderRunning('export')
    setStudioRenderRunning(null)

    // Act
    await controller.fork()

    // Assert
    expect(service.forkProject).toHaveBeenCalledOnce()
  })
})
