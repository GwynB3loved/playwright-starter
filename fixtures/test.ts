import { test as base, expect } from '@playwright/test';
import { HomePage } from '../pages/home.page';
import { SignInPage } from '../pages/sign-in.page';
import { ContactPage } from '../pages/contact.page';

type Pages = { home: HomePage; signIn: SignInPage; contact: ContactPage };

// Playwright supplies a fresh browser context for each test. No shared account.
export const test = base.extend<Pages>({
  home: async ({ page }, use) => { await use(new HomePage(page)); },
  signIn: async ({ page }, use) => { await use(new SignInPage(page)); },
  contact: async ({ page }, use) => { await use(new ContactPage(page)); },
});
export { expect };
