import { expect, type Page } from '@playwright/test';

// A UI contract stub. Replace with approved test authentication for a client.
// It deliberately creates no account, cookie, token or authenticated session.
export class SignInPage {
  constructor(readonly page: Page) {}

  async goto() { await this.page.goto('/sign-in.html'); }

  async enterDemo(displayName: string) {
    await this.page.getByLabel('Demo display name', { exact: true }).fill(displayName);
    await this.page.getByRole('button', { name: 'Enter demo', exact: true }).click();
    await expect(this.page.getByRole('status')).toHaveText(`Demo session ready for ${displayName}.`);
  }
}
