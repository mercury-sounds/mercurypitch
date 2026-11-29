// Studio song hold — while Export renders the song, or a take records, nothing leaves the song: the sidebar's Your songs and Song options's All songs, Duplicate song, Save project backup and Delete project wait, say why, and work again once it is over.
import { expect, type Locator, type Page, test } from '@playwright/test'
import { openArrangement, studioRegion, } from './helpers/dedicatedstudio-fixture'
import { recordButton } from './helpers/studio-arming'
import { holdStudioRenders, installStudioRenderGate, releaseStudioRenders, } from './helpers/studio-render-gate'
import { fakeMicArgs, TONE_HZ, writeToneWav } from './helpers/tone-wav'

test.use({
  launchOptions: { args: fakeMicArgs(writeToneWav(TONE_HZ, 20)) },
  permissions: ['microphone'],
})

const EXPORT_HOLD =
  'Export is rendering this song. Let it finish, or cancel it.'
const TAKE_HOLD = 'Stop the take to leave or copy this song.'
const VIEWPORTS = [
  { width: 1440, height: 900 },
  { width: 390, height: 844 },
]

/** The Your songs section of the sidebar: New song, the hold line and the list. */
function railSection(page: Page): Locator {
  return page.locator('[data-tour="studio.rail-songs"]')
}

/** Open the sidebar: a computer's rail starts collapsed, a phone's is a drawer. */
async function openRail(page: Page, phone: boolean): Promise<void> {
  if (phone) await page.locator('.sidebar-toggle-btn').click()
  else
    await page
      .getByRole('button', { name: 'Expand sidebar', exact: true })
      .click()
  await expect(
    railSection(page).getByRole('button', { name: 'New song', exact: true }),
  ).toBeVisible()
}

/** Song options's buttons that leave or copy the song. */
function songButtons(page: Page): Locator[] {
  const studio = studioRegion(page)
  return [
    'All songs',
    'Duplicate song',
    'Save project backup',
    'Delete project',
  ].map((name) => studio.getByRole('button', { name, exact: true }))
}

async function openSongOptions(page: Page): Promise<void> {
  await studioRegion(page)
    .getByRole('button', { name: 'Song options', exact: true })
    .click()
  await expect(songButtons(page)[0]).toBeVisible()
}

async function closeSongOptions(page: Page): Promise<void> {
  await studioRegion(page)
    .getByRole('button', { name: 'Close Song', exact: true })
    .click()
}

/** The line Song options says its hold in. */
function songHold(page: Page): Locator {
  return studioRegion(page).locator('[data-studio-song-hold]')
}

for (const viewport of VIEWPORTS) {
  const phone = viewport.width < 600
  test.describe(`Studio song hold at ${viewport.width} wide`, () => {
    test.use({ viewport })

    test('an Export that renders holds Your songs and All songs, says why, and lets go once it finishes', async ({
      page,
    }) => {
      test.setTimeout(120_000)
      await installStudioRenderGate(page)
      await openArrangement(page)
      const studio = studioRegion(page)

      await holdStudioRenders(page)
      await studio.getByRole('button', { name: 'Export', exact: true }).click()
      await studio
        .getByRole('button', { name: 'Export WAV', exact: true })
        .click()
      await expect(
        studio.getByRole('button', { name: 'Cancel export', exact: true }),
      ).toBeVisible()
      await studio
        .getByRole('button', { name: 'Close Export', exact: true })
        .click()

      // Song options: All songs waits, and says why.
      await openSongOptions(page)
      const allSongs = songButtons(page)[0]
      await expect(allSongs).toHaveAttribute('aria-disabled', 'true')
      await expect(songHold(page)).toHaveText(EXPORT_HOLD)
      await allSongs.click({ force: true })
      await expect(
        studio.getByRole('textbox', { name: 'Project name' }),
      ).toBeVisible()
      await closeSongOptions(page)

      // The sidebar's song list waits on the same render.
      await openRail(page, phone)
      const newSong = railSection(page).getByRole('button', {
        name: 'New song',
        exact: true,
      })
      await expect(newSong).toHaveAttribute('aria-disabled', 'true')
      await expect(railSection(page).getByRole('status')).toHaveText(
        EXPORT_HOLD,
      )

      await releaseStudioRenders(page)
      await expect(newSong).not.toHaveAttribute('aria-disabled', {
        timeout: 60_000,
      })
      await expect(railSection(page).getByRole('status')).toHaveText('')
      if (phone)
        await page
          .getByRole('button', { name: 'Close menu', exact: true })
          .click()
      await openSongOptions(page)
      await expect(songHold(page)).toHaveCount(0)
      await songButtons(page)[0].click()
      await expect(
        studio.getByRole('button', { name: 'New song', exact: true }),
      ).toBeVisible()
    })

    test('a take holds All songs, Duplicate song, Save project backup and Delete project, says why, and lets go once it is kept', async ({
      page,
    }) => {
      test.setTimeout(120_000)
      await openArrangement(page)
      const studio = studioRegion(page)
      // With no lane armed, Record arms the first lane and starts on it:
      // a phone's lane headers have no arm button.
      await recordButton(page).click()
      await expect(recordButton(page)).toHaveAccessibleName('Stop recording', {
        timeout: 20_000,
      })

      await openSongOptions(page)
      for (const button of songButtons(page))
        await expect(button).toHaveAttribute('aria-disabled', 'true')
      await expect(songHold(page)).toHaveText(TAKE_HOLD)
      for (const button of songButtons(page).slice(0, 2))
        await button.click({ force: true })
      await expect(recordButton(page)).toHaveAccessibleName('Stop recording')
      await expect(
        studio.getByRole('textbox', { name: 'Project name' }),
      ).toHaveValue('Untitled song')

      await recordButton(page).click()
      await expect(recordButton(page)).toHaveAccessibleName('Record', {
        timeout: 30_000,
      })
      await expect(songHold(page)).toHaveCount(0)
      await expect(
        studio.getByText('Saved in this browser', { exact: true }),
      ).toBeVisible({ timeout: 30_000 })
      for (const button of songButtons(page))
        await expect(button).not.toHaveAttribute('aria-disabled')
    })
  })
}
