import { expect, type Page } from '@playwright/test';

export class HomePage {
  constructor(readonly page: Page) {}

  async goto() { await this.page.goto('/'); }

  async expectReady() {
    await expect(this.page).toHaveTitle('Paper Kite Demo | Home');
    await expect(this.page.getByRole('heading', { name: 'A small site, ready to explore', exact: true })).toBeVisible();
    await expect(this.page.getByRole('main')).toBeVisible();
  }

  async openAbout() {
    await this.page.getByRole('navigation', { name: 'Primary' }).getByRole('link', { name: 'About', exact: true }).click();
  }
}
