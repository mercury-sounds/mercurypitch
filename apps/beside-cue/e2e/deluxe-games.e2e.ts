// ============================================================
// Deluxe game boundary — free introduction and locked expansion previews
// ============================================================

import { expect, test } from '@playwright/test'

for (const viewport of [
  { width: 390, height: 844 },
  { width: 1280, height: 900 },
]) {
  test(`free introduction and locked expansion at ${viewport.width}px`, async ({
    page,
  }) => {
    await page.setViewportSize(viewport)
    await page.goto('/?devSeed')
    await page.getByRole('button', { name: /B-side games/ }).click()

    await page.getByRole('button', { name: /Merc's Journey/ }).click()
    await expect(page.locator('.games-stage')).toBeVisible()
    await page.getByRole('button', { name: 'Leave' }).click()

    const cabinet = page.getByRole('button', { name: /The Cabinet/ })
    await expect(cabinet).toHaveClass(/game-card--locked/)
    await expect(cabinet).toContainText('Deluxe')
    await cabinet.click()
    await expect(page.locator('.games-stage')).toHaveCount(0)
  })
}
