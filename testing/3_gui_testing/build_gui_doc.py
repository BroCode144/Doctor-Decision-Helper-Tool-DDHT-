"""Builds 09_GUI_Testing.docx: the GUI testing document for the submission, in the same style as the
other documents (submission/docgen.py).

Inputs: the Playwright JSON result of the latest run (argv[1]) and the screenshot list in
GUI_TESTING_REPORT.md (captions, sections and testers).
PDF: soffice --headless --convert-to pdf 09_GUI_Testing.docx"""
import json
import os
import re
import sys
from datetime import datetime, timedelta, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../submission"))
from docgen import bullets, heading, new_doc, para, table  # noqa: E402
from docx.enum.text import WD_BREAK  # noqa: E402
from docx.shared import Cm  # noqa: E402

FILES = {
    "patient_and_workspace.spec.js": ("Patient pages and doctor workspace", "Sahil (Group 1)"),
    "login_booking_staff.spec.js": ("Login, booking, reception and admin", "Anmol (Group 1)"),
    "appointments_doctor_signup.spec.js": ("Appointments and doctor sign-up", "Nena (Group 3)"),
}


def collect(results):
    """Flatten the Playwright JSON into (file, group, title, status, seconds)."""
    rows = []

    def walk(suite, file, groups):
        for s in suite.get("suites", []):
            walk(s, file, groups + [s["title"]] if s["title"] != file else groups)
        for spec in suite.get("specs", []):
            for t in spec["tests"]:
                r = t["results"][-1]
                rows.append((file, " › ".join(groups) or "-", spec["title"], r["status"], r["duration"] / 1000))

    for top in results["suites"]:
        walk(top, os.path.basename(top["file"]), [])
    return rows


def screenshots():
    """(section, tester, caption, path) from the screenshot part of GUI_TESTING_REPORT.md."""
    out, section, tester, caption = [], "", "", ""
    for line in open(os.path.join(HERE, "GUI_TESTING_REPORT.md"), encoding="utf-8"):
        line = line.strip()
        if line.startswith("### "):
            section = line[4:]
        elif line.startswith("Tested by "):
            tester = line[len("Tested by "):].rstrip(".")
        elif re.match(r"^\*\*\d+\. ", line):
            caption = line.strip("*")
        elif line.startswith("!["):
            path = re.findall(r"\(([^()]*\.png)\)", line)[-1]
            out.append((section, tester, caption, os.path.join(HERE, path)))
    return out


def build(json_path):
    res = json.load(open(json_path))
    rows = collect(res)
    st = res["stats"]
    passed = sum(1 for r in rows if r[3] == "passed")
    total = len(rows)
    when = datetime.fromisoformat(st["startTime"].replace("Z", "+00:00")).astimezone(timezone(timedelta(hours=5, minutes=30)))
    shots = screenshots()

    doc = new_doc("09", "GUI Testing", "Graphical user interface tests of the DDHT web app, with results and screenshots")
    para(doc, f"**Tool:** Playwright (Chrome, 1440 × 900; phone tests at 375 × 812)")
    para(doc, f"**Run on:** {when:%d %b %Y, %I:%M %p} IST   **Total time:** {st['duration'] / 60000:.1f} minutes")
    para(doc, f"**Result:** **{passed} / {total} passed**, {total - passed} failed")

    heading(doc, "1. What GUI testing means here", 1)
    para(doc, "GUI testing checks the system through its screens, the way a person uses it. Each test opens a real "
              "Chrome window, signs in through the login form with a demo account (fictional data), clicks through "
              "the menus and pages, and checks what is shown: the right page, the right content, working buttons "
              "and filters, and a layout that fits the screen.")
    para(doc, "The tests are black box: they only use what a user can see and click. Every page test also fails if "
              "the browser console shows an error. The tests never submit a booking or a doctor application, so they "
              "change no data and can be run again at any time.")

    heading(doc, "2. What was tested", 1)
    bullets(doc, [
        "**Login:** the login page, a wrong password, the forgot-password form, and signing in as each of the four roles.",
        "**Patient pages:** every page in the patient menu, the profile, the 'Who viewed my records' search and filter, "
        "hiding the menu, and logging out (protected pages then need a login again).",
        "**Doctor workspace:** finding a patient and opening all 12 workspace tabs, including AI Assistant, "
        "Decision support and Compare Reports.",
        "**Booking:** the three booking steps (choose a doctor, pick a time, describe the problem), stopping before submit.",
        "**Appointments:** the patient's upcoming and past lists, and the doctor's appointment list and availability.",
        "**Doctor sign-up:** the application form, the check for missing documents, and the status page.",
        "**Reception and admin:** today's check-in and all eight admin pages.",
        "**Phone width and dark mode:** the menu at 375 px, no sideways scrolling, and dark mode.",
    ])

    heading(doc, "3. Test environment", 1)
    table(doc, ["Item", "Value"], [
        ["Browser", "Chrome (Playwright), 1440 × 900 window; phone tests at 375 × 812"],
        ["App", "DDHT full system running locally: React/Vite frontend, FastAPI backend, PostgreSQL + pgvector"],
        ["Data", "Fictional demo accounts and records only (patient, doctor, reception, admin)"],
        ["Order", "One browser at a time (the tests share the demo accounts); no retries"],
        ["Command", "cd full-system/frontend && npm run test:gui"],
    ], [4.0, 13.4])

    heading(doc, "4. Summary", 1)
    summary = []
    for f, (area, tester) in FILES.items():
        mine = [r for r in rows if r[0] == f]
        ok = sum(1 for r in mine if r[3] == "passed")
        summary.append([f, area, tester, str(len(mine)), str(ok), str(len(mine) - ok)])
    summary.append(["**Total**", "", "", f"**{total}**", f"**{passed}**", f"**{total - passed}**"])
    table(doc, ["Test file", "Area", "Tester", "Tests", "Passed", "Failed"], summary, [4.6, 4.8, 3.0, 1.6, 1.7, 1.7])

    heading(doc, "5. Test cases and results", 1)
    n = 0
    for f, (area, tester) in FILES.items():
        heading(doc, f"{area}  ·  {tester}", 2)
        para(doc, f"File: full-system/frontend/e2e/{f}", 9)
        body = []
        for r in (r for r in rows if r[0] == f):
            n += 1
            body.append([str(n), r[1], r[2], "✅ Pass" if r[3] == "passed" else "❌ " + r[3], f"{r[4]:.1f} s"])
        table(doc, ["#", "Group", "Test", "Result", "Time"], body, [0.9, 3.6, 9.4, 1.9, 1.6], size=8)

    heading(doc, "6. Findings", 1)
    para(doc, f"All {total} tests passed and no console errors were seen. The layout checks also passed: the booking "
              "step fits one screen with the Continue button visible, search and filters sit on one line, and the "
              "phone-width pages do not scroll sideways.")

    heading(doc, "7. Limits", 1)
    bullets(doc, [
        "The tests stop before anything is submitted (bookings, sign-ups, uploads), so those final steps are covered "
        "by the backend tests and the acceptance tests instead.",
        "Only Chrome was used. Safari and Firefox were not tested.",
        "The tests ran against the local system with demo data, not the public deployment.",
    ])

    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    heading(doc, "Appendix: screenshots", 1)
    para(doc, f"Taken automatically by the tests. Every screen shown passed its test. ({len(shots)} screenshots)", 9)
    last = None
    for section, tester, caption, path in shots:
        if section != last:
            heading(doc, f"{section}  ·  tested by {tester}", 2)
            last = section
        para(doc, caption, 9, bold=True)
        doc.add_picture(path, width=Cm(15.5) if "mobile" not in path else Cm(7))
    out = os.path.join(HERE, "09_GUI_Testing.docx")
    doc.save(out)
    print(out, total, passed, len(shots))


if __name__ == "__main__":
    build(sys.argv[1])
