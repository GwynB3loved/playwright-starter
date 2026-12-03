import { defineConfig, devices } from '@playwright/test';

// Environment variables are read, never logged. .env is documentation only;
// export variables in your shell or configure them in your CI environment.
const baseURL = process.env.BASE_URL ?? 'http://127.0.0.1:4173';
const useDemo = !process.env.BASE_URL;

export default defineConfig({
  testDir: './tests',
  fullyParallel: false,
  forbidOnly: !!process.env.CI,
  retries: process.env.CI ? 2 : 0,
  workers: 1,
  timeout: 30_000,
  expect: { timeout: 5_000 },
  reporter: [
    ['html', { outputFolder: 'playwright-report', open: 'never' }],
    ['junit', { outputFile: 'test-results/junit.xml' }],
  ],
  use: {
    baseURL,
    trace: 'on-first-retry',
    screenshot: 'only-on-failure',
    video: 'off',
    actionTimeout: 10_000,
    locale: 'en-US',
    timezoneId: 'UTC',
    contextOptions: { reducedMotion: 'reduce' },
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox', use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit', use: { ...devices['Desktop Safari'] } },
  ],
  // No app runs until a person explicitly runs Playwright on their machine.
  webServer: useDemo ? {
    command: 'python3 -m http.server 4173 --bind 127.0.0.1 --directory demo-site',
    url: baseURL,
    reuseExistingServer: false,
    timeout: 15_000,
  } : undefined,
});
