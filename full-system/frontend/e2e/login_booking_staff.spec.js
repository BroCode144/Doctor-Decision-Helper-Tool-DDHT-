// GUI tests: login, booking, reception and admin screens, plus phone width (Anmol / GUI team).
// Booking stops before "Request appointment", so no appointment is created.
import { test, expect } from "@playwright/test";
import { USERS, login, openFromMenu, expectNoError, shot, watchConsole } from "./helpers";

test.describe("Login", () => {
  for (const role of Object.keys(USERS)) {
    test(`${role} signs in with the right password and lands on their home page`, async ({ page }) => {
      await login(page, role);
      await expectNoError(page);
      await shot(page, "login", `home_${role}`);
    });
  }

  test("A wrong password is refused with a message and stays on the login page", async ({ page }) => {
    await page.goto("/login");
    await shot(page, "login", "login_page");
    await page.getByLabel("Email").fill("no.such.user@ddht.demo"); // not a real account, so no demo account gets locked
    await page.getByLabel("Password").fill("wrong-password-1");
    await page.getByRole("button", { name: "Sign in" }).click();
    await expect(page.getByRole("alert")).toContainText(/incorrect|invalid|wrong/i);
    await expect(page).toHaveURL(/\/login$/);
    await shot(page, "login", "wrong_password");
  });

  test("An empty form cannot be submitted", async ({ page }) => {
    await page.goto("/login");
    await page.getByRole("button", { name: "Sign in" }).click();
    await expect(page).toHaveURL(/\/login$/);
    expect(await page.getByLabel("Email").evaluate((el) => el.validity.valueMissing)).toBe(true);
  });

  test("The Register tab shows the patient sign-up form", async ({ page }) => {
    await page.goto("/login");
    await page.getByRole("tab", { name: "Register" }).click();
    await expect(page.getByLabel("Full name")).toBeVisible();
    await expect(page.getByRole("button", { name: "Create account" })).toBeVisible();
  });

  test("Forgot password opens the reset form", async ({ page }) => {
    await page.goto("/login");
    await page.getByRole("button", { name: "Forgot password?" }).click();
    await expect(page.getByText(/reset/i).first()).toBeVisible();
    await shot(page, "login", "forgot_password");
  });
});

test.describe("Booking (patient)", () => {
  test("Choose a doctor, see times, pick one and reach step 3 without side-scrolling", async ({ page }) => {
    await login(page, "patient");
    await openFromMenu(page, "Book an appointment");
    await expect(page.getByText("Step 1 of 3")).toBeVisible();
    await shot(page, "booking", "step1_choose_doctor");
    // doctors without availability have a disabled button: pick the first one that has times
    await page.locator("button:enabled", { hasText: "See times" }).first().click();
    await expect(page.getByText(/Step 2 of 3/)).toBeVisible();
    // the whole step fits the window: no sideways scroll, Continue button on screen
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(1440);
    await expect(page.getByRole("button", { name: "Continue" })).toBeInViewport();
    await page.getByRole("button", { name: "Later days" }).click();
    const time = page.getByRole("listbox", { name: "Available times" }).getByRole("option").first();
    await time.click();
    await expect(time).toHaveAttribute("aria-selected", "true");
    await expect(time).toHaveCSS("color", "rgb(255, 255, 255)"); // the chosen time is highlighted
    await expect(page.getByText("No time selected yet")).toHaveCount(0);
    await shot(page, "booking", "step2_pick_time");
    await expect(page.getByRole("button", { name: "Continue" })).toBeEnabled();
    await page.getByRole("button", { name: "Continue" }).click();
    await expect(page.getByText(/Step 3 of 3/)).toBeVisible();
    await shot(page, "booking", "step3_details");
  });
});

test.describe("Reception", () => {
  test("Today's check-in page loads", async ({ page }) => {
    await login(page, "reception");
    await expect(page.getByRole("heading", { level: 1, name: "Today's check-in" })).toBeVisible();
    await expectNoError(page);
    await shot(page, "staff", "reception_checkin");
  });
});

const ADMIN_PAGES = [["Dashboard", "System overview"], ["Users", "User management"], ["Doctors & Visits", "Doctors & visits"],
  ["Doctor Verification", "Doctor verification"], ["Doctor applications", "Doctor applications"], ["Uploads", "Uploads"],
  ["Access History", "Access history"], ["Local diseases", "Local diseases"]];

test.describe("Admin", () => {
  test.beforeEach(async ({ page }) => { await login(page, "admin"); });

  for (const [menu, heading] of ADMIN_PAGES) {
    test(`Admin "${menu}" opens`, async ({ page }) => {
      const errors = watchConsole(page);
      if (menu !== "Dashboard") await openFromMenu(page, menu);
      await expect(page.getByRole("heading", { level: 1, name: heading })).toBeVisible();
      await expectNoError(page);
      await shot(page, "staff", `admin_${menu.toLowerCase().replace(/[^a-z]+/g, "_")}`);
      expect(errors).toEqual([]);
    });
  }

  test("Users: search and role filter on one line; filtering by role works", async ({ page }) => {
    await openFromMenu(page, "Users");
    const search = page.getByPlaceholder("Search name or email");
    const role = page.locator("main select");
    expect(Math.abs((await search.boundingBox()).y - (await role.boundingBox()).y)).toBeLessThan(4);
    await role.selectOption("ADMIN");
    const rows = page.locator("main tbody tr");
    await expect(rows.first()).toBeVisible();
    for (const r of await rows.all()) await expect(r).toContainText("ADMIN");
    await search.fill("Meera");
    await expect(rows).toHaveCount(1);
  });

  test("Access history: search, actions and results on one line", async ({ page }) => {
    await openFromMenu(page, "Access History");
    await expect(page.locator("main select")).toHaveCount(2);
    const boxes = await Promise.all([page.getByPlaceholder(/Search user/), ...(await page.locator("main select").all())].map((l) => l.boundingBox()));
    expect(boxes).toHaveLength(3);
    for (const b of boxes) expect(Math.abs(b.y - boxes[0].y)).toBeLessThan(4);
  });
});

test.describe("Phone width and dark mode", () => {
  test.use({ viewport: { width: 375, height: 812 } });

  test("On a phone the menu opens as a drawer and no page scrolls sideways", async ({ page }) => {
    await login(page, "patient");
    await expect(page.locator("#main-sidebar")).not.toBeInViewport();
    await page.getByRole("button", { name: "Show the navigation menu" }).click();
    await expect(page.locator("#main-sidebar")).toBeInViewport();
    await shot(page, "mobile", "patient_menu_open");
    await openFromMenu(page, "Test reports");
    await expect(page.locator("#main-sidebar")).not.toBeInViewport();
    expect(await page.evaluate(() => document.documentElement.scrollWidth)).toBeLessThanOrEqual(375);
    await shot(page, "mobile", "patient_test_reports");
  });

  test("Dark mode switches the page colours", async ({ page }) => {
    await login(page, "patient");
    const bg = () => page.evaluate(() => getComputedStyle(document.body).backgroundColor);
    const before = await bg();
    await page.getByRole("button", { name: /dark|theme/i }).click();
    await expect.poll(bg).not.toBe(before);
    await shot(page, "mobile", "dark_mode");
    await page.getByRole("button", { name: /light|theme/i }).click(); // put it back
  });
});
