const { test, expect } = require('@playwright/test');

test('Login Page', async ({ page }) => {
  await page.goto('https://qa-cci.smartcmobile.net/AdminPortal/Default.aspx', { waitUntil: 'networkidle' });
  await page.getByLabel('Please enter your username').fill('admin');
  await page.getByLabel('Please enter your password').fill('Demo@123');

  const signIn = page.locator('input#btnlogin, input[name="btnlogin"], input[value="Sign In"]');
  await signIn.waitFor({ state: 'visible', timeout: 15000 });
  await signIn.click();

  await expect(page).toHaveURL(/Home.aspx/, { timeout: 60000 });
});

