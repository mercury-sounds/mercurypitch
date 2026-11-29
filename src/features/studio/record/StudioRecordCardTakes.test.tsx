// Studio record card takes tests — on a phone the armed lane's card covers the clip note, so it lists the selected clip's takes itself, in the list the note's Takes opens, and offers nothing for a clip of one take or once the note is gone.
import { cleanup, fireEvent, render, within } from '@solidjs/testing-library'
import { createSignal, Show } from 'solid-js'
import { afterEach, describe, expect, it } from 'vitest'
import { studioClipWithTakes } from '@/lib/studio/model/clip-takes'
import type { StudioCommand } from '@/lib/studio/model/commands'
import { applyStudioCommand } from '@/lib/studio/model/commands'
import { studioFixture, TEST_NOW } from '@/lib/studio/model/model.test-fixtures'
import type { StudioAsset, StudioProject } from '@/lib/studio/model/types'
import { StudioPhoneClipNote } from '../timeline/StudioPhoneClipNote'
import { StudioRecordCardTakes } from './StudioRecordCardTakes'

afterEach(() => {
  cleanup()
  document.body.replaceChildren()
})

/** A phone's clip note for a clip of `takes` takes, the newest playing, beside the armed lane's card. */
function phoneSong(takes: 1 | 2) {
  const base = studioFixture()
  const assets: StudioAsset[] = [1, 2].map((n) => ({
    ...base.asset,
    id: `take-${n}`,
    canonicalPcmId: `pcm-${n}`,
    originalName: `Take ${n}.wav`,
  }))
  const one = { ...base.clip, fades: { curve: 'linear-amplitude' as const } }
  const clip =
    takes === 2
      ? studioClipWithTakes(
          assets.map((asset) => ({ ...one, assetId: asset.id })),
          1,
        )
      : { ...one, assetId: 'take-1' }
  const [project, setProject] = createSignal<StudioProject>({
    ...base.project,
    clips: [clip],
  })
  const [noted, setNoted] = createSignal(true)
  const onCommand = (command: StudioCommand) => {
    setProject((song) =>
      applyStudioCommand(song, command, { assets, now: TEST_NOW }),
    )
    return true
  }
  const view = render(() => (
    <>
      <Show when={noted()}>
        <StudioPhoneClipNote
          name="Voice"
          clip={project().clips[0]!}
          assets={new Map(assets.map((asset) => [asset.id, asset]))}
          writable
          onCommand={onCommand}
        />
      </Show>
      <div data-testid="card">
        <StudioRecordCardTakes />
      </div>
    </>
  ))
  const card = within(view.getByTestId('card'))
  return { card, project, setNoted }
}

describe('the armed lane card on a phone', () => {
  it('lists the selected clip’s takes, and plays the one picked there', () => {
    // Arrange
    const { card, project } = phoneSong(2)

    // Act
    fireEvent.click(card.getByRole('button', { name: 'Takes' }))
    fireEvent.click(
      within(document.body).getByRole('menuitemradio', { name: 'Take 1' }),
    )

    // Assert
    expect(project().clips[0]!.assetId).toBe('take-1')
    expect(card.getByRole('button', { name: 'Takes' })).toBeInTheDocument()
  })

  it('offers no Takes for a clip of one take', () => {
    // Act
    const { card } = phoneSong(1)

    // Assert
    expect(card.queryByRole('button', { name: 'Takes' })).toBeNull()
  })

  it('offers no Takes once the clip note is gone', () => {
    // Arrange
    const { card, setNoted } = phoneSong(2)

    // Act
    setNoted(false)

    // Assert
    expect(card.queryByRole('button', { name: 'Takes' })).toBeNull()
  })
})
