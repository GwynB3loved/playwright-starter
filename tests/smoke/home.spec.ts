import { test } from '../../fixtures/test';

test('@smoke home exposes the primary page contract', async ({ home }) => {
  await home.goto();
  await home.expectReady();
});
