import { test, expect } from '../../fixtures/test';

test('@smoke valid contact form shows a local acknowledgement', async ({ contact }) => {
  await contact.goto();
  await contact.submit({ name: 'Demo Reader', email: 'reader@example.test', message: 'A fictional enquiry.' });
});

test('@smoke required fields prevent an empty submission', async ({ contact, page }) => {
  await contact.goto();
  await page.getByRole('button', { name: 'Submit demo message', exact: true }).click();
  await expect(page.getByRole('status')).toBeEmpty();
  await expect.poll(() => page.getByLabel('Name', { exact: true }).evaluate((input: HTMLInputElement) => input.validity.valid)).toBe(false);
});
