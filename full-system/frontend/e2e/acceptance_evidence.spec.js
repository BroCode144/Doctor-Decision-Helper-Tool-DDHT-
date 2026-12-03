// Screenshots used as evidence in the acceptance test report (testing/7_acceptance_testing).
// Nothing is submitted: no booking, no sign-up, no upload.
import { expect, test } from "@playwright/test";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { login, openFromMenu } from "./helpers";

const OUT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../../testing/7_acceptance_testing/screenshots");
const shot = (page, name) => page.screenshot({ path: path.join(OUT, `${name}.png`), fullPage: true });

test("US-01 register form (patient sign-up with e-mail code)", async ({ page }) => {
  await page.goto("/login");
  await page.getByRole("tab", { name: "Register" }).or(page.getByRole("button", { name: "Register" })).first().click();
  await expect(page.getByRole("button", { name: "Create account" })).toBeVisible();
  await shot(page, "AT01_register_form");
});

test("US-03 a warning sign shows the 108 emergency message", async ({ page }) => {
  await login(page, "patient");
  await openFromMenu(page, "Book an appointment");
  await page.locator("button:enabled", { hasText: "See times" }).first().click();
  await page.getByRole("button", { name: "Later days" }).click();
  await page.getByRole("listbox", { name: "Available times" }).getByRole("option").first().click();
  await page.getByRole("button", { name: "Continue" }).click();
  await expect(page.getByText(/Step 3 of 3/)).toBeVisible();
  await page.getByLabel("Your answer").fill("Chest pain since this morning");
  await page.getByRole("button", { name: "Send" }).click();
  await page.locator("label", { has: page.locator("input[type=checkbox]") }).first().click();
  await page.getByRole("button", { name: /I have this/ }).click();
  await expect(page.getByText(/call 108/).first()).toBeVisible();
  await shot(page, "AT03_warning_sign_108");
});

test("US-04 / US-13 doctor without consent is denied", async ({ page }) => {
  await page.goto("/login");
  await page.getByLabel("Email").fill("anjali@ddht.demo");
  await page.getByLabel("Password").fill("doctor123");
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page).toHaveURL(/\/doctor\/dashboard$/);
  await page.goto("/doctor/patients/P003");
  await expect(page.getByText(/access|denied|not authori[sz]ed|consent/i).first()).toBeVisible({ timeout: 15_000 });
  await shot(page, "AT04_doctor_without_consent_denied");
});
