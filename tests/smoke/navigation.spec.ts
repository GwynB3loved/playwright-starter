import { test, expect } from '../../fixtures/test';

test('@smoke primary navigation reaches About and returns Home', async ({ home, page }) => {
  await home.goto();
  await home.openAbout();
  await expect(page).toHaveURL(/\/about\.html$/);
  await expect(page.getByRole('heading', { name: 'About this fictional demo', exact: true })).toBeVisible();
  await page.getByRole('navigation', { name: 'Primary' }).getByRole('link', { name: 'Home', exact: true }).click();
  await home.expectReady();
});
