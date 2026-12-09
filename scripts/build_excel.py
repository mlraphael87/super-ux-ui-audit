#!/usr/bin/env python3
"""Build the client Excel issue sheet from a confirmed findings JSON file.

Usage: python build_excel.py findings.json "Product UX-UI Audit.xlsx" [--include-dropped]

Sheets: Summary · Findings · By Screen · Quick Wins · Strengths · Screens
Requires openpyxl. If it's missing, writes a CSV of the Findings sheet instead.
Dropped findings are excluded unless --include-dropped is given.
"""
import csv
import json
import os
import sys

SEV_LABEL = {4: "Blocker", 3: "Major", 2: "Minor", 1: "Cosmetic", 0: "Opportunity"}
PRIORITY_ORDER = {"Fix now": 0, "Next": 1, "Later": 2, "Consider": 3}
COLUMNS = [
    ("ID", "id", 7), ("Priority", "priority", 10), ("Severity", "_sev", 13),
    ("Issue", "title", 40), ("Screen(s)", "_screens", 22), ("Where exactly", "location", 30),
    ("What we saw", "evidence", 45), ("Why it matters", "impact", 40),
    ("Recommendation", "recommendation", 50), ("Modern / AI alternative", "_alt", 38),
    ("Type", "type", 6), ("Area", "lens", 14), ("Principles", "_principles", 26),
    ("Effort", "effort", 7), ("Confidence", "confidence", 11),
    ("Since last audit", "progress", 13), ("Fix status", "_fixstatus", 12), ("Team owner", "_blank", 14), ("Team notes", "_blank", 30),
]
SEV_FILL = {4: "F8D7DA", 3: "FDE2C4", 2: "FFF3BF", 1: "E7F0FB", 0: "E8F5E9"}


def load(path):
    with open(path, encoding="utf-8") as fh:
        return json.load(fh)


def screen_names(data):
    return {s["id"]: s.get("name", "") for s in data.get("screens", [])}


def cell_value(f, key, names):
    if key == "_sev":
        return f"{f['severity']} · {SEV_LABEL.get(f['severity'], '')}"
    if key == "_screens":
        return ", ".join(f"{s} {names.get(s, '')}".strip() for s in f.get("screens", []))
    if key == "_alt":
        return " | ".join(x for x in (f.get("modern_alternative"), f.get("ai_opportunity")) if x)
    if key == "_principles":
        return "; ".join(f.get("principles", []))
    if key == "_blank":
        return ""
    if key == "_fixstatus":
        return "Done" if f.get("progress") == "fixed" else "To do"
    return f.get(key, "")


def active_columns(findings):
    """Hide optional columns nobody filled (e.g. 'Since last audit' outside re-audits)."""
    optional = {"progress", "_alt"}
    cols = []
    for col in COLUMNS:
        if col[1] in optional and not any(cell_value(f, col[1], {}) for f in findings):
            continue
        cols.append(col)
    return cols


def sorted_findings(data, include_dropped):
    """Apply the reviewer's framing decisions (meta.include_slop / include_consider), then sort."""
    meta = data.get("meta", {})
    slop_mode = meta.get("include_slop", "reframe")
    fs = []
    for f in data["findings"]:
        if f.get("status") == "dropped" and not include_dropped:
            continue
        if f.get("lens") == "AI-slop":
            if slop_mode == "drop":
                continue
            if slop_mode == "reframe":
                f = dict(f, lens="Distinctiveness")
        if f.get("priority") == "Consider" and meta.get("include_consider", True) is False:
            continue
        fs.append(f)
    return sorted(fs, key=lambda f: (PRIORITY_ORDER.get(f.get("priority"), 9), -f.get("severity", 0), f["id"]))


def write_csv(data, out, include_dropped):
    out = os.path.splitext(out)[0] + ".csv"
    names = screen_names(data)
    with open(out, "w", newline="", encoding="utf-8-sig") as fh:
        w = csv.writer(fh)
        items = sorted_findings(data, include_dropped)
        cols = active_columns(items)
        w.writerow([c[0] for c in cols])
        for f in items:
            w.writerow([cell_value(f, c[1], names) for c in cols])
    print(f"openpyxl not available — wrote CSV instead: {out}")


def build(data, out, include_dropped=False):
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
        from openpyxl.utils import get_column_letter
        from openpyxl.worksheet.datavalidation import DataValidation
    except ImportError:
        return write_csv(data, out, include_dropped)

    names = screen_names(data)
    findings = sorted_findings(data, include_dropped)
    meta = data.get("meta", {})

    wb = Workbook()
    head_font = Font(bold=True, color="FFFFFF")
    head_fill = PatternFill("solid", fgColor="1F2937")
    wrap = Alignment(wrap_text=True, vertical="top")
    thin = Side(style="thin", color="D1D5DB")
    border = Border(bottom=thin)

    def header(ws, cols):
        for i, (title, _, width) in enumerate(cols, 1):
            c = ws.cell(row=1, column=i, value=title)
            c.font, c.fill = head_font, head_fill
            c.alignment = Alignment(vertical="center", wrap_text=True)
            ws.column_dimensions[get_column_letter(i)].width = width
        ws.freeze_panes = "B2"
        ws.row_dimensions[1].height = 30

    # Summary
    ws = wb.active
    ws.title = "Summary"
    ws.column_dimensions["A"].width = 26
    ws.column_dimensions["B"].width = 90
    rows = [
        ("Product", meta.get("product", "")), ("Date", meta.get("date", "")),
        ("Platform", meta.get("platform", "")), ("Scope", meta.get("scope", "")),
        ("Inputs reviewed", meta.get("inputs", "")), ("Business goal", meta.get("business_goal", "")),
        ("Auditor", meta.get("auditor", "")), ("Reviewed by", meta.get("reviewer", "")),
        ("Summary", meta.get("summary", "")), ("Limitations", meta.get("limitations", "")),
    ]
    if meta.get("include_slop") == "keep" and meta.get("slop_likelihood"):
        rows.append(("AI-slop likelihood", f"{meta['slop_likelihood']} (pattern-based, not a claim of authorship)"))
    ws.cell(row=1, column=1, value=f"{meta.get('product', 'Product')} — UX & UI Audit").font = Font(bold=True, size=16)
    r = 3
    for k, v in rows:
        ws.cell(row=r, column=1, value=k).font = Font(bold=True)
        ws.cell(row=r, column=2, value=v).alignment = wrap
        r += 1
    r += 1
    ws.cell(row=r, column=1, value="Findings by priority").font = Font(bold=True, size=12)
    r += 1
    for p in PRIORITY_ORDER:
        ws.cell(row=r, column=1, value=p)
        ws.cell(row=r, column=2, value=sum(1 for f in findings if f.get("priority") == p))
        r += 1
    qw = [f for f in findings if f.get("severity", 0) >= 2 and f.get("effort") == "S"]
    ws.cell(row=r, column=1, value="Quick wins").font = Font(bold=True)
    ws.cell(row=r, column=2, value=len(qw))
    r += 2
    scores = meta.get("scores") or {}
    if scores:
        ws.cell(row=r, column=1, value="Scorecard (1–5)").font = Font(bold=True, size=12)
        r += 1
        for k, v in scores.items():
            ws.cell(row=r, column=1, value=k)
            ws.cell(row=r, column=2, value=v if v is not None else "n/a")
            r += 1

    # Findings
    def findings_sheet(title, items):
        ws = wb.create_sheet(title)
        cols = active_columns(findings)
        header(ws, cols)
        for ri, f in enumerate(items, 2):
            for ci, (_, key, _) in enumerate(cols, 1):
                c = ws.cell(row=ri, column=ci, value=cell_value(f, key, names))
                c.alignment, c.border = wrap, border
            ws.cell(row=ri, column=3).fill = PatternFill("solid", fgColor=SEV_FILL.get(f.get("severity"), "FFFFFF"))
        if items:
            ws.auto_filter.ref = f"A1:{get_column_letter(len(cols))}{len(items) + 1}"
            dv = DataValidation(type="list", formula1='"To do,In progress,Done,Won\'t fix"', allow_blank=True)
            ws.add_data_validation(dv)
            status_col = get_column_letter([c[0] for c in cols].index("Fix status") + 1)
            dv.add(f"{status_col}2:{status_col}{len(items) + 1}")
        return ws

    findings_sheet("Findings", findings)

    # By Screen — one row per (screen, finding)
    ws = wb.create_sheet("By Screen")
    cols = [("Screen", None, 26), ("ID", None, 7), ("Severity", None, 13), ("Issue", None, 45),
            ("Where exactly", None, 32), ("Recommendation", None, 55)]
    header(ws, cols)
    rr = 2
    by_screen = []
    for f in findings:
        for s in f.get("screens", []):
            by_screen.append((s, f))
    by_screen.sort(key=lambda x: (x[0], -x[1].get("severity", 0)))
    for s, f in by_screen:
        vals = [f"{s} {names.get(s, '')}".strip(), f["id"], cell_value(f, "_sev", names),
                f["title"], f.get("location", ""), f.get("recommendation", "")]
        for ci, v in enumerate(vals, 1):
            c = ws.cell(row=rr, column=ci, value=v)
            c.alignment, c.border = wrap, border
        ws.cell(row=rr, column=3).fill = PatternFill("solid", fgColor=SEV_FILL.get(f.get("severity"), "FFFFFF"))
        rr += 1

    findings_sheet("Quick Wins", qw)

    # Strengths
    ws = wb.create_sheet("Strengths")
    cols = [("Screen", None, 26), ("Strength", None, 50), ("Why it works", None, 70)]
    header(ws, cols)
    for ri, s in enumerate(data.get("strengths", []), 2):
        for ci, v in enumerate([f"{s.get('screen', '')} {names.get(s.get('screen', ''), '')}".strip(),
                                s.get("title", ""), s.get("why", "")], 1):
            ws.cell(row=ri, column=ci, value=v).alignment = wrap

    # Screens
    ws = wb.create_sheet("Screens")
    cols = [("ID", None, 8), ("Screen", None, 32), ("Description", None, 60), ("Source", None, 40)]
    header(ws, cols)
    for ri, s in enumerate(data.get("screens", []), 2):
        for ci, v in enumerate([s.get("id"), s.get("name"), s.get("description", ""), s.get("source", "")], 1):
            ws.cell(row=ri, column=ci, value=v).alignment = wrap

    # Overview: findings by area and severity (helps teams see where the problems cluster)
    ws = wb.create_sheet("By Area", 1)
    lenses = sorted({f.get("lens", "") for f in findings})
    cols = [("Area", None, 22)] + [(f"{n} · {SEV_LABEL[n]}", None, 14) for n in (4, 3, 2, 1, 0)] + [("Total", None, 9)]
    header(ws, cols)
    for ri, lens in enumerate(lenses, 2):
        ws.cell(row=ri, column=1, value=lens)
        row_total = 0
        for ci, n in enumerate((4, 3, 2, 1, 0), 2):
            v = sum(1 for f in findings if f.get("lens") == lens and f.get("severity") == n)
            row_total += v
            c = ws.cell(row=ri, column=ci, value=v or None)
            if v:
                c.fill = PatternFill("solid", fgColor=SEV_FILL[n])
        ws.cell(row=ri, column=7, value=row_total).font = Font(bold=True)

    for sheet in wb.worksheets:
        sheet.page_setup.orientation = "landscape"
        sheet.page_setup.fitToWidth = 1
        sheet.page_setup.fitToHeight = 0
        sheet.sheet_properties.pageSetUpPr.fitToPage = True
        sheet.print_title_rows = "1:1"

    wb.save(out)
    print(f"Wrote {out}: {len(findings)} findings, {len(qw)} quick wins")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    data = load(sys.argv[1])
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from validate_findings import validate
        problems, warnings = validate(data, final=True)
        for w in warnings:
            print("WARN ", w)
        if problems:
            for p in problems:
                print("ERROR", p)
            print("Fix the errors above (or confirm draft findings) before building the client sheet.")
            sys.exit(1)
    except ImportError:
        pass
    build(data, sys.argv[2], include_dropped="--include-dropped" in sys.argv)


if __name__ == "__main__":
    main()
