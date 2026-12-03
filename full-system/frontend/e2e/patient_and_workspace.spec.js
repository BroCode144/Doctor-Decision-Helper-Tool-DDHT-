// GUI tests: patient pages and the doctor's patient workspace (Sahil, Group 1).
// Each test signs in through the real login form, clicks through the screens and checks what is shown.
// Nothing here saves or changes data.
import { test, expect } from "@playwright/test";
import { login, openFromMenu, expectNoError, shot, watchConsole } from "./helpers";

const PATIENT_PAGES = [
  ["Home", /^Good (morning|afternoon|evening), Rahul$/],
  ["My appointments", "Appointments"],
  ["Book an appointment", "Book an online consultation"],
  ["Test reports", "Test reports"],
  ["Medicines", "Medicines"],
  ["All health records", "All health records"],
  ["Health timeline", "Medical timeline"],
  ["My documents", "My documents"],
  ["Upload a document", "Upload a medical document"],
  ["Doctor access", "Doctor access"],
  ["Who viewed my records", "Who viewed my records"],
  ["My profile", "My profile"],
  ["Allergies & history", "Allergies and health history"],
];

test.describe("Patient pages", () => {
  test.beforeEach(async ({ page }) => { await login(page, "patient"); });

  for (const [menu, heading] of PATIENT_PAGES) {
    test(`"${menu}" opens from the menu and shows its page`, async ({ page }) => {
      const errors = watchConsole(page);
      if (menu !== "Home") await openFromMenu(page, menu);
      await expect(page.getByRole("heading", { level: 1, name: heading })).toBeVisible();
      await expectNoError(page);
      // the current page is highlighted in the menu
      await expect(page.getByRole("link", { name: menu, exact: true })).toHaveAttribute("aria-current", "page");
      await shot(page, "patient", menu.toLowerCase().replace(/[^a-z]+/g, "_"));
      expect(errors, "no errors in the browser console").toEqual([]);
    });
  }

  test("My profile shows the patient's own details and a Save button", async ({ page }) => {
    await openFromMenu(page, "My profile");
    await expect(page.getByText("Patient ID P001")).toBeVisible();
    await expect(page.getByLabel("Full name")).toHaveValue("Rahul Sharma");
    await expect(page.getByRole("button", { name: /Save changes/ })).toBeVisible();
  });

  test("Who viewed my records: search and filter sit on one line, and search narrows the list", async ({ page }) => {
    await openFromMenu(page, "Who viewed my records");
    const search = page.getByPlaceholder("Search by name");
    const filter = page.locator("main select");
    await expect(search).toBeVisible();
    const [a, b] = [await search.boundingBox(), await filter.boundingBox()];
    expect(Math.abs(a.y - b.y), "search and filter on the same line").toBeLessThan(4);
    const rows = page.locator("main ul > li");
    await expect(rows.first()).toBeVisible();
    await search.fill("zzzz-no-such-name");
    await expect(rows).toHaveCount(0);
    await search.fill("Raj Mehta");
    await expect(rows.first()).toContainText("Raj Mehta");
  });

  test("The left menu hides with the ☰ button and comes back", async ({ page }) => {
    const sidebar = page.locator("#main-sidebar");
    await page.getByRole("button", { name: "Hide the menu" }).click();
    await expect.poll(async () => (await sidebar.boundingBox())?.width ?? 0).toBe(0);
    await shot(page, "patient", "menu_hidden");
    await page.getByRole("button", { name: "Show the navigation menu" }).click();
    await expect.poll(async () => (await sidebar.boundingBox())?.width ?? 0).toBe(256);
  });

  test("Logging out returns to the login page and protected pages need a login again", async ({ page }) => {
    await page.getByRole("button", { name: "Log out" }).click();
    await expect(page).toHaveURL(/\/login$/);
    await page.goto("/patient/records");
    await expect(page).toHaveURL(/\/login/);
  });
});

const WORKSPACE_TABS = ["Overview", "Decision support", "History", "Timeline", "Records", "Documents", "Diagnoses",
  "Prescriptions", "Consultations", "Upload", "AI Assistant", "Compare Reports"];

test.describe("Doctor patient workspace", () => {
  test.beforeEach(async ({ page }) => { await login(page, "doctor"); });

  test("The doctor finds a patient by search and opens the workspace", async ({ page }) => {
    await openFromMenu(page, "Patients");
    await expect(page.getByRole("heading", { level: 1, name: "Patients" })).toBeVisible();
    await page.getByPlaceholder(/Search/).first().fill("P001");
    // search can match more than one patient: open P001's own card
    await page.locator('a[href="/doctor/patients/P001"]').click();
    await expect(page).toHaveURL(/\/doctor\/patients\/P001/);
    await expect(page.getByRole("navigation", { name: "Patient sections" })).toBeVisible();
    await shot(page, "workspace", "overview");
  });

  for (const tab of WORKSPACE_TABS) {
    test(`Workspace tab "${tab}" opens`, async ({ page }) => {
      const errors = watchConsole(page);
      await page.goto("/doctor/patients/P001");
      const tabs = page.getByRole("navigation", { name: "Patient sections" });
      await tabs.getByRole("link", { name: tab, exact: true }).click();
      await expect(tabs.getByRole("link", { name: tab, exact: true })).toHaveAttribute("aria-current", "page");
      await expectNoError(page);
      await shot(page, "workspace", tab.toLowerCase().replace(/[^a-z]+/g, "_"));
      expect(errors.filter((e) => !/\b(429|503)\b/.test(e)), "no errors in the browser console").toEqual([]);
    });
  }

  test("Decision support shows the symptoms first", async ({ page }) => {
    await page.goto("/doctor/patients/P001/decision");
    const first = page.locator("main section h2").first();
    await expect(first).toHaveText("Symptoms");
  });
});
