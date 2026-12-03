// GUI tests (Playwright). They open a real Chrome window, click through the app like a user and check the screen.
// Start the app first (./start.sh --no-tunnel from full-system/), then run:  npm run test:gui
// Screenshots for the reports are saved under testing/3_gui_testing/screenshots/ at the repo root.
import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "./e2e",
  outputDir: "./e2e/.results", // traces and failure screenshots (not uploaded)
  timeout: 30_000,
  expect: { timeout: 8_000 },
  fullyParallel: false,
  workers: 1, // one browser at a time: the tests share the demo accounts
  retries: 0,
  reporter: [["list"], ["html", { outputFolder: "./e2e/.report", open: "never" }]],
  use: {
    baseURL: process.env.DDHT_URL || "http://localhost:5174",
    viewport: { width: 1440, height: 900 },
    trace: "retain-on-failure",
    screenshot: "only-on-failure",
    // SLOWMO=500 waits 0.5 s between clicks so people can follow along (used by `npm run test:gui:demo`)
    launchOptions: { slowMo: Number(process.env.SLOWMO || 0) },
  },
  projects: [{ name: "chrome", use: { ...devices["Desktop Chrome"], viewport: { width: 1440, height: 900 } } }],
});
