import { expect, type Page } from '@playwright/test';

export class ContactPage {
  constructor(readonly page: Page) {}

  async goto() { await this.page.goto('/contact.html'); }

  async submit(details: { name: string; email: string; message: string }) {
    await this.page.getByLabel('Name', { exact: true }).fill(details.name);
    await this.page.getByLabel('Email', { exact: true }).fill(details.email);
    await this.page.getByLabel('Message', { exact: true }).fill(details.message);
    await this.page.getByRole('button', { name: 'Submit demo message', exact: true }).click();
    await expect(this.page.getByRole('status')).toHaveText('Demo message accepted. Nothing was sent.');
    await expect(this.page.getByLabel('Message', { exact: true })).toHaveValue('');
  }
}
