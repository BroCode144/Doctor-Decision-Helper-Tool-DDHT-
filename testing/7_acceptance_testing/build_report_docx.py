"""Builds 09_Acceptance_Testing.docx from ACCEPTANCE_TEST_REPORT.md, in the same style as the other
submission documents (submission/docgen.py), with the screenshots as an appendix.
PDF: soffice --headless --convert-to pdf 09_Acceptance_Testing.docx"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../submission"))
from docgen import bullets, heading, new_doc, para, table  # noqa: E402
from docx.enum.text import WD_BREAK  # noqa: E402
from docx.shared import Cm  # noqa: E402

TABLE_WIDTHS = {7: [1.2, 2.2, 5.0, 2.4, 1.8, 1.3, 3.5], 2: [5.5, 11.9], 3: [3.2, 9.6, 4.6]}


def clean(text):
    """Markdown inline marks -> plain text (keeps **bold**, which docgen renders)."""
    text = text.replace("`", "")
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", text)


def cells(line):
    return [c.strip().replace("<br>", "\n") for c in line.strip().strip("|").split("|")]


def build():
    raw = open(os.path.join(HERE, "ACCEPTANCE_TEST_REPORT.md"), encoding="utf-8").read().splitlines()
    md = []
    for ln in raw:  # keep code blocks as they are
        md.append(ln if ln.startswith("```") or ln.startswith("    ") or "──" in ln else clean(ln))
    doc = new_doc("09", "Acceptance Testing", "Acceptance-level test cases for user stories US-01 to US-14, with results and evidence")
    i = 0
    in_code = False
    code = []
    while i < len(md):
        line = md[i]
        if line.startswith("```"):
            if in_code:
                para(doc, "\n".join(code), 9)
                code = []
            in_code = not in_code
            i += 1
            continue
        if in_code:
            code.append(line)
            i += 1
            continue
        if line.startswith("# "):  # document title is already on the cover
            i += 1
            continue
        if line.startswith("## "):
            heading(doc, line[3:].strip(), 1)
        elif line.startswith("### "):
            heading(doc, line[4:].strip(), 2)
        elif line.startswith("|"):
            rows = []
            while i < len(md) and md[i].startswith("|"):
                if not re.match(r"^\|[\s\-|:]+\|$", md[i].strip()):
                    rows.append(cells(md[i]))
                i += 1
            header, body = rows[0], rows[1:]
            widths = TABLE_WIDTHS.get(len(header), [17.4 / len(header)] * len(header))
            table(doc, header, body, widths, size=8 if len(header) > 3 else 9)
            continue
        elif line.startswith("- "):
            items = []
            while i < len(md) and (md[i].startswith("- ") or md[i].startswith("  ")):
                if md[i].startswith("- "):
                    items.append(md[i][2:].strip())
                else:
                    items[-1] += " " + md[i].strip()
                i += 1
            bullets(doc, items)
            continue
        elif line.strip() and line.strip() != "---":
            text = line.strip()
            while (not md[i].endswith("  ") and i + 1 < len(md) and md[i + 1].strip()
                   and not md[i + 1].startswith(("#", "|", "- ", "```", "---"))):
                i += 1
                text += " " + md[i].strip()
            para(doc, text)
        i += 1

    # Appendix: screenshots
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
    heading(doc, "Appendix: screenshots (evidence)", 1)
    shots = os.path.join(HERE, "screenshots")
    for name in sorted(os.listdir(shots)):
        if not name.endswith(".png"):
            continue
        para(doc, name[:-4].replace("_", " "), 9, bold=True)
        doc.add_picture(os.path.join(shots, name), width=Cm(15.5))
    out = os.path.join(HERE, "09_Acceptance_Testing.docx")
    doc.save(out)
    print(out)


if __name__ == "__main__":
    build()
