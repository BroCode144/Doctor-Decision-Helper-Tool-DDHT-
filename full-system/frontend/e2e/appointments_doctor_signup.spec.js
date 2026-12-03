// GUI tests: appointment screens and the doctor sign-up pages (Nena, Group 3).
// The sign-up form is checked without sending it, so no application is created.
import { test, expect } from "@playwright/test";
import { login, openFromMenu, expectNoError, shot } from "./helpers";

test.describe("Appointments", () => {
  test("Patient sees upcoming and past appointments and can start a booking", async ({ page }) => {
    await login(page, "patient");
    await openFromMenu(page, "My appointments");
    await expect(page.getByRole("heading", { level: 1, name: "Appointments" })).toBeVisible();
    await expectNoError(page);
    await shot(page, "appointments", "patient_upcoming");
    await page.getByRole("tab", { name: "Past & cancelled" }).click();
    await expect(page.getByRole("tab", { name: "Past & cancelled" })).toHaveAttribute("aria-selected", "true");
    await expectNoError(page);
    await shot(page, "appointments", "patient_past");
    await page.getByRole("link", { name: "Book appointment" }).click();
    await expect(page).toHaveURL(/\/patient\/appointments\/book$/);
  });

  test("Doctor sees the appointments list with a link to availability", async ({ page }) => {
    await login(page, "doctor");
    await openFromMenu(page, "Appointments");
    await expect(page.getByRole("heading", { level: 1, name: "Appointments" })).toBeVisible();
    await expectNoError(page);
    await shot(page, "appointments", "doctor_appointments");
    await page.getByRole("link", { name: "Set availability" }).click();
    await expect(page.getByRole("heading", { level: 1, name: "Availability" })).toBeVisible();
    await expectNoError(page);
    await shot(page, "appointments", "doctor_availability");
  });
});

test.describe("Doctor sign-up", () => {
  test("The application form opens from the login page area and shows every required field", async ({ page }) => {
    await page.goto("/doctor/apply");
    for (const label of ["Full name (as on your certificates)", "Email", "Specialization", "Qualification", "Registration number", "Year of registration"]) {
      await expect(page.getByLabel(label, { exact: false }).first()).toBeVisible();
    }
    await expect(page.getByText("Medical Council registration certificate")).toBeVisible();
    await expect(page.getByText("MBBS degree certificate")).toBeVisible();
    await shot(page, "doctor_signup", "apply_form");
  });

  test("Submitting an empty application is blocked", async ({ page }) => {
    await page.goto("/doctor/apply");
    await page.getByRole("button", { name: "Submit application" }).click();
    await expect(page).toHaveURL(/\/doctor\/apply$/);
    const name = page.getByLabel("Full name (as on your certificates)");
    expect(await name.evaluate((el) => el.validity.valueMissing)).toBe(true);
  });

  test("Filling the details but no documents asks for the documents", async ({ page }) => {
    await page.goto("/doctor/apply");
    await page.getByLabel("Full name (as on your certificates)").fill("Dr. Test Applicant");
    await page.getByLabel("Email").fill("gui.test.applicant@example.com");
    await page.getByLabel("Specialization").fill("General Medicine");
    await page.getByLabel("Qualification").fill("MBBS");
    await page.getByRole("combobox", { name: /Medical council/ }).selectOption({ index: 1 });
    await page.getByLabel("Registration number").fill("12345");
    await page.getByLabel("Year of registration").fill("2015");
    await page.getByRole("button", { name: "Submit application" }).click();
    await expect(page.getByText("Please attach every required document")).toBeVisible();
    await shot(page, "doctor_signup", "missing_documents");
  });

  test("The application status page opens", async ({ page }) => {
    await page.goto("/doctor/application-status");
    await expectNoError(page);
    await shot(page, "doctor_signup", "application_status");
  });
});
