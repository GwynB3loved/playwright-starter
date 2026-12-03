import AxeBuilder from '@axe-core/playwright';
import { test, expect } from '../../fixtures/test';

const routes = ['/', '/about.html', '/sign-in.html', '/contact.html'];
for (const route of routes) {
  test(`@a11y ${route} has no serious or critical accessibility findings`, async ({ page }) => {
    await page.goto(route);
    await expect(page.getByRole('main')).toBeVisible();
    const results = await new AxeBuilder({ page })
      .options({ rules: { 'target-size': { enabled: true } } })
      .analyze();
    const blocking = results.violations.filter(
      violation => violation.impact === 'serious' || violation.impact === 'critical',
    );
    // Summarise rule IDs and impacts only; do not dump DOM or input values.
    expect(blocking.map(({ id, impact }) => ({ id, impact }))).toEqual([]);
  });
}
