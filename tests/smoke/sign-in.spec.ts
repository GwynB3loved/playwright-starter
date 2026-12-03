import { test } from '../../fixtures/test';

test('@smoke sign-in stub acknowledges a fictional display name', async ({ signIn }) => {
  await signIn.goto();
  await signIn.enterDemo('Demo Reader');
});
