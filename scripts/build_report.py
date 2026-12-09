#!/usr/bin/env python3
"""Build the client Markdown report (or the designer checklist) from a findings JSON file.

Usage:
  python build_report.py findings.json "Product UX-UI Audit.md"   # final client report
  python build_report.py findings.json --checklist                 # print designer checklist skeleton

The report is a complete, consistent skeleton generated from the same data as
the Excel sheet (same IDs, same order). Claude should then polish the
executive summary and next steps in prose; don't hand-edit finding data in the
Markdown, change the JSON and rebuild instead.

meta.include_slop: "keep" | "reframe" (default) | "drop"
meta.include_consider: true (default) | false
"""
import json
import sys

SEV = {4: "Blocker", 3: "Major", 2: "Minor", 1: "Cosmetic", 0: "Opportunity"}
ORDER = {"Fix now": 0, "Next": 1, "Later": 2, "Consider": 3}
SCORE_ORDER = ["Usability", "Visual / UI", "Accessibility", "Content", "Navigation & IA",
               "Forms", "States & feedback", "Modern UX", "AI experience", "Conversion", "Platform fit", "Trust & ethics"]


def screens_label(f, names):
    return ", ".join(f"{s} {names.get(s, '')}".strip() for s in f.get("screens", []))


def full_finding(f, names):
    lines = [f"### {f['id']} · {f['title']}",
             f"**Where:** {screens_label(f, names)} → {f.get('location', '')}  ",
             f"**What we saw:** {f.get('evidence', '')}  ",
             f"**Why it matters:** {f.get('impact', '')}  ",
             f"**Recommendation:** {f.get('recommendation', '')}  "]
    alt = " ".join(x for x in (f.get("modern_alternative"), f.get("ai_opportunity")) if x)
    if alt:
        lines.append(f"**Modern / AI alternative:** {alt}  ")
    if f.get("progress"):
        lines.append(f"**Since last audit:** {f['progress']}  ")
    lines.append(f"**Severity:** {SEV[f['severity']]} ({f['severity']}) · **Effort:** {f.get('effort')}"
                 + (f" · **Principles:** {'; '.join(f['principles'])}" if f.get("principles") else ""))
    return "\n".join(lines) + "\n"


def short_row(f, names):
    return (f"| {f['id']} | {f['title']} | {screens_label(f, names)} | "
            f"{f.get('recommendation', '').replace('|', '/')} | {SEV[f['severity']]} |")


def build(data):
    m = data.get("meta", {})
    names = {s["id"]: s.get("name", "") for s in data.get("screens", [])}
    fs = [f for f in data["findings"] if f.get("status") != "dropped"]
    fs.sort(key=lambda f: (ORDER.get(f.get("priority"), 9), -f["severity"], f["id"]))
    slop_mode = m.get("include_slop", "reframe")
    include_consider = m.get("include_consider", True)
    if slop_mode == "drop":
        fs = [f for f in fs if f.get("lens") != "AI-slop"]
    if not include_consider:
        fs = [f for f in fs if f.get("priority") != "Consider"]
    qw = [f for f in fs if f["severity"] >= 2 and f.get("effort") == "S"]
    count = {p: sum(1 for f in fs if f.get("priority") == p) for p in ORDER}

    out = [f"# {m.get('product', 'Product')} — UX & UI Audit", "",
           f"**Date:** {m.get('date', '')} · **Prepared by:** {m.get('auditor', '')}"
           + (f" · **Reviewed by:** {m.get('reviewer')}" if m.get("reviewer") else ""),
           f"**Scope:** {m.get('scope', '')} · **Platform:** {m.get('platform', '')}",
           f"**Inputs reviewed:** {m.get('inputs', '')}", "", "---", "",
           "## Executive summary", "", m.get("summary", "_Write ≤150 words: verdict, top 3 risks, top 3 quick wins._"), ""]

    fi = m.get("first_impression") or {}
    if fi:
        labels = {"what": "What is it?", "who": "Who is it for?", "why": "Why should I care?",
                  "next": "What do I do next?", "trust": "Can I trust it?"}
        out += ["## First impression (5-second test)", "", "| Question | Clear? | Note |", "|---|---|---|"]
        for k in ("what", "who", "why", "next", "trust"):
            if k in fi:
                out.append(f"| {labels[k]} | {'✓' if fi[k].get('clear') else '✗'} | {fi[k].get('note', '')} |")
        out.append("")

    scores = m.get("scores") or {}
    if scores:
        out += ["## Scorecard", "", "| Area | Score (1–5) |", "|---|---|"]
        keys = [k for k in SCORE_ORDER if k in scores] + [k for k in scores if k not in SCORE_ORDER]
        out += [f"| {k} | {scores[k] if scores[k] is not None else 'n/a'} |" for k in keys]
        out.append("")
    out += [f"**Findings:** {len(fs)} total · {count['Fix now']} Fix now · {count['Next']} Next · "
            f"{count['Later']} Later · {count['Consider']} Consider · **Quick wins:** {len(qw)}", ""]

    groups = [("Fix now", "## Fix now"), ("Next", "## Next"), ("Later", "## Later")]
    for prio, heading in groups:
        items = [f for f in fs if f.get("priority") == prio and f.get("lens") != "AI-slop"]
        if not items:
            continue
        out += [heading, ""]
        if prio == "Fix now":
            out += [full_finding(f, names) for f in items]
        else:
            out += ["| ID | Issue | Screen | Recommendation | Severity |", "|---|---|---|---|---|"]
            out += [short_row(f, names) for f in items]
            out.append("")
        if prio == "Fix now" and qw:
            out += ["## Quick wins", "", "| ID | Issue | Screen | Fix | Severity |", "|---|---|---|---|---|"]
            out += [short_row(f, names) for f in qw]
            out.append("")

    slop = [f for f in fs if f.get("lens") == "AI-slop"]
    if slop_mode != "drop" and (slop or m.get("slop_signals")):
        title = "AI-slop likelihood" if slop_mode == "keep" else "Distinctiveness & brand expression"
        out += [f"## {title}", ""]
        if slop_mode == "keep" and m.get("slop_likelihood"):
            out += [f"**Likelihood:** {m['slop_likelihood']} (pattern-based; not a claim about who made it)", ""]
        else:
            out += ["Some parts of the interface rely on generic, widely used patterns that make the product "
                    "harder to tell apart from others. Making these choices intentional strengthens credibility.", ""]
        out += [f"- {s}" for s in m.get("slop_signals", [])]
        out += [""] + [full_finding(f, names) for f in slop]

    consider = [f for f in fs if f.get("priority") == "Consider" and f.get("lens") != "AI-slop"]
    if consider:
        out += ["## Opportunities", ""] + [full_finding(f, names) for f in consider]

    if data.get("strengths"):
        out += ["## What's working well", ""]
        out += [f"- **{s.get('screen', '')} {names.get(s.get('screen', ''), '')} — {s.get('title', '')}.** {s.get('why', '')}"
                for s in data["strengths"]]
        out.append("")

    out += ["## Method and limitations", "",
            "This is an expert review (heuristic evaluation, UI review, accessibility spot-check and content review) "
            "of the inputs listed above. It is not a usability test with real users. "
            + m.get("limitations", ""), "",
            "## Recommended next steps", "",
            "1. Fix the *Fix now* items, starting with the quick wins.",
            "2. Validate open questions with a short usability test (5 users per key segment).",
            "3. Re-audit the same screens after fixes to track progress.", "",
            "## Appendix — Screen index", "", "| ID | Screen | Notes |", "|---|---|---|"]
    out += [f"| {s['id']} | {s.get('name', '')} | {s.get('description', '')} |" for s in data.get("screens", [])]
    out += ["", "---", "*Prepared with the Super UX UI Audit skill"
            + (f" and reviewed by {m['reviewer']}" if m.get("reviewer") else "") + ".*"]
    return "\n".join(out) + "\n"


def checklist(data):
    out = ["## ✅ Designer review checklist",
           'Reply with decisions, e.g. "F03 drop · F07 → severity 2 · confirmed".', "",
           "**Verify before confirming**"]
    fs = [f for f in data["findings"] if f.get("status") != "dropped"]
    for f in fs:
        if f.get("confidence") == "Low" or f.get("verify"):
            out.append(f"- [ ] {f['id']} ({f.get('confidence')} confidence) — {f.get('verify') or 'confirm the evidence'}")
    calls = [f"- [ ] {f['id']}: severity {f['severity']} rests on a {f.get('confidence', '').lower()}-confidence reading"
             for f in fs if f["severity"] in (3, 4) and f.get("confidence") != "High"]
    out += ["", "**Severity judgement calls**"] + (calls or ["- [ ] Severities look clear-cut; skim the Fix now list for agreement"])
    out += ["", "**Framing decisions**",
            "- [ ] AI-slop section: keep / reframe as 'Distinctiveness' / drop",
            "- [ ] Include 'Consider' ideas in the client report: yes / no", "",
            "**Spot checks**",
            "- [ ] Locations correct · no misreads · recommendations feasible · no sensitive data quoted"]
    return "\n".join(out) + "\n"


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(2)
    data = json.load(open(sys.argv[1], encoding="utf-8"))
    if sys.argv[2] == "--checklist":
        print(checklist(data))
        return
    with open(sys.argv[2], "w", encoding="utf-8") as fh:
        fh.write(build(data))
    print(f"Wrote {sys.argv[2]}")


if __name__ == "__main__":
    main()
