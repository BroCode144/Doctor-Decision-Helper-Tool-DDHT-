// Shared steps for the GUI tests: demo logins (fictional seed data from backend/app/db/init_db.py),
// signing in through the real login form, and saving screenshots for the reports.
import { expect } from "@playwright/test";
import path from "node:path";
import { fileURLToPath } from "node:url";

export const USERS = {
  patient: { email: "patient@ddht.demo", password: "patient123", home: "/patient/dashboard", title: "Patient Portal" },
  doctor: { email: "doctor@ddht.demo", password: "doctor123", home: "/doctor/dashboard", title: "Doctor Workspace" },
  admin: { email: "admin@ddht.demo", password: "admin123", home: "/admin/dashboard", title: "Admin Console" },
  reception: { email: "reception@ddht.demo", password: "reception123", home: "/reception/dashboard", title: "Reception" },
};

const SHOTS = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "../../../testing/3_gui_testing/screenshots");

/** Sign in through the login form and wait for the role's home page. */
export async function login(page, role) {
  const u = USERS[role];
  await page.goto("/login");
  await page.getByLabel("Email").fill(u.email);
  await page.getByLabel("Password").fill(u.password);
  await page.getByRole("button", { name: "Sign in" }).click();
  await expect(page).toHaveURL(new RegExp(`${u.home}$`));
  await expect(page.getByRole("banner").getByText(u.title, { exact: true })).toBeVisible();
}

/** Open a page from the left menu, like a user would. */
export async function openFromMenu(page, label) {
  await page.getByRole("navigation", { name: "Main navigation" }).getByRole("link", { name: label, exact: true }).click();
}

/** Wait for loading to finish and check no error box is shown. */
export async function expectNoError(page) {
  await expect(page.locator("main [role=status]")).toHaveCount(0, { timeout: 15_000 });
  await expect(page.locator("main [role=alert]").filter({ hasText: /error|failed|went wrong/i })).toHaveCount(0);
}

/** Full-page screenshot into testing/3_gui_testing/screenshots/<folder>/<name>.png */
export async function shot(page, folder, name) {
  await page.screenshot({ path: path.join(SHOTS, folder, `${name}.png`), fullPage: true });
}

/** Collects console errors from the page so a test can assert there were none.
 *  "No internet" errors are ignored: they come from outside files (Google Fonts), not from the app. */
export function watchConsole(page) {
  const errors = [];
  const offline = /net::ERR_(INTERNET_DISCONNECTED|NAME_NOT_RESOLVED|NETWORK_CHANGED)/;
  page.on("pageerror", (e) => errors.push(e.message));
  page.on("console", (m) => { if (m.type() === "error" && !offline.test(m.text())) errors.push(m.text()); });
  return errors;
}
