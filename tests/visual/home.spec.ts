import { test, expect } from '../../fixtures/test';

// Baselines are generated and reviewed on a stable OS/browser, never invented.
test('@visual home matches its reviewed baseline', async ({ home, page }) => {
  test.skip(process.env.RUN_VISUAL !== '1', 'Opt in with RUN_VISUAL=1 and review a baseline first.');
  await home.goto();
  await home.expectReady();
  await expect(page).toHaveScreenshot('home.png', {
    fullPage: true,
    animations: 'disabled',
    maxDiffPixelRatio: 0.001,
  });
});
