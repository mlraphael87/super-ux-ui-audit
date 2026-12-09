---
name: super-ux-ui-audit
description: Run a full UX and UI audit of a SaaS product, web app, website or mobile app from screenshots, live URLs, PDFs or Figma links, and produce an evidence-based findings report (Markdown) and a client-ready Excel issue sheet after a designer review step. Covers usability heuristics, laws of UX, visual/UI quality, accessibility, content, forms, navigation, states, dark patterns, modern and AI-era UX patterns, AI feature quality, and an "AI-slop" likelihood check. Use this skill whenever someone asks to audit, review, critique, tear down, score or "find what's wrong with" an interface, screen, flow, dashboard, landing page or app, or asks for a heuristic evaluation, UX review, UI review, design QA or usability report, even if they don't say "audit". Also for re-audits, before/after comparisons and outreach mini-audits. Not for designing new screens from scratch.
license: MIT
metadata:
  author: Shahriar Sultan (https://shahriarsultan.com)
  version: 0.1.0
---

# Super UX UI Audit

An audit is only useful if someone acts on it. That is the standard for everything below: every finding must point at something visible, say who it hurts and how much, and give a fix a designer could start on today. A short list of sharp, evidenced findings beats a long list of generic advice.

The skill runs in **two stages with a human gate in between**:

1. **Draft audit** → findings + a designer review checklist. No client files yet.
2. **Final delivery** → only after the person running the audit confirms (or edits) the findings: a Markdown report (PDF-ready) and an Excel issue sheet.

Why the gate: AI audits from screenshots miss context (business constraints, research the team already did, states that aren't visible) and sometimes misread pixels. A designer has to stand behind anything a client sees.

---

## Stage 0 — Intake (keep it short)

Before auditing, establish these. Ask only for what you can't infer from the material; if the user wants you to just go, state your assumptions at the top of the draft and continue.

| Ask / infer | Why it matters |
|---|---|
| **Product type** — SaaS/web app, website, mobile app (or mix) | Picks the platform pack |
| **Primary users and their top 1–3 tasks** | Findings are judged against real tasks, not taste |
| **Business goal of the audit** — activation, conversion, retention, support load, redesign prep, investor/demo polish | Drives prioritisation |
| **Scope** — which screens/flows | Prevents a shallow audit of everything |
| **Known constraints** — design system, brand, tech, regulation (finance, health) | Avoids recommending the impossible |
| **For websites: traffic sources** — where visitors arrive from (ads, search, referrals, outreach) | Landing pages are judged against the promise that brought visitors there |
| **Audit depth** — Quick (top 10–15 issues), Standard, Deep | Sets effort and length |

If the users aren't known, sketch 1–2 **provisional users** from the product type ("finance manager at a 50-person company, uses it daily to chase invoices"), label them as assumptions, and judge findings against them. An audit without a user in mind drifts into personal taste.

Input handling and what each input type can and cannot prove: read `references/intake-and-inputs.md`. Key rule: say what you could not verify (hover, keyboard, performance, real data, other states) instead of guessing.

## Stage 1 — Inventory

List every screen/state you were given, give each a short stable ID (`S01 Dashboard`, `S02 Invoices list`…; states of the same screen as `S03a`, `S03b` if needed) and note which task(s) it serves. Findings will reference these IDs, and so will the Excel sheet — this is what makes "which screen, exactly where" possible.

Large input sets (≈20+ screens): inventory everything first, group screens by flow, then audit flow by flow and merge systemic issues at the end. Don't let early screens get deep attention while late ones get skimmed.

Then reconstruct the **key task flows** (e.g. "create first project", "approve an expense") across screens. Many of the most valuable findings live between screens, not on them.

## Stage 2 — Evaluate (lenses)

Work through the lenses below. Don't recite theory — Claude already knows what Nielsen's heuristics are. The reference files contain *detection cues*, product-specific manifestations and false-positive guards; load the ones relevant to the material.

| Lens | Load | Always? |
|---|---|---|
| Core usability (master heuristic set) | `references/ux-heuristics.md` | Yes |
| Cognition, laws of UX, decision-making | `references/laws-of-ux-and-cognition.md` | Yes |
| UI / visual quality | `references/ui-visual-audit.md` | Yes |
| Accessibility (what's checkable visually) | `references/accessibility.md` | Yes |
| States, feedback, errors, edge cases | `references/states-and-edge-cases.md` | Yes |
| Navigation & information architecture | `references/navigation-and-ia.md` | When >1 screen |
| Forms, inputs, data entry | `references/forms-and-inputs.md` | When forms exist |
| Content, microcopy, UX writing | `references/content-and-microcopy.md` | Yes |
| Dark patterns & ethics | `references/dark-patterns.md` | When pricing, consent, cancellation, signup, notifications appear |
| **Modern UX** (dated pattern → better pattern) | `references/modern-ux-patterns.md` | Yes |
| **AI-era UX** (AI opportunities + auditing AI features) | `references/ai-ux.md` | Yes |
| **AI-slop likelihood** | `references/ai-slop-signals.md` | Yes |
| Platform pack | `references/platforms/saas-web-apps.md`, `websites.md`, `mobile-apps.md` | Matching product type |
| Localisation & RTL | `references/localization-rtl.md` | Multilingual / RTL / global products |
| Domain pack (fintech, health, etc.) | `references/domains.md` | Regulated or specialised domains |

How to evaluate well:

- **Walk the tasks as the user**, screen by screen, before scanning for rule violations. A violation that doesn't hurt a task is low priority; a task blocker matters even if no named heuristic fits it.
- **Evidence first.** Every finding names the screen ID and the exact element/region ("S03, top-right, the 'Export' kebab menu"). If you can't point at it, it's not a finding — it's a question for the designer checklist.
- **One problem per finding.** Merge duplicates that share a root cause (e.g. one finding "no system-wide empty states" listing S02, S05, S07 — not three findings).
- **Separate observation from inference.** "The total isn't shown before confirming" is observed. "Users will abandon checkout" is inference — phrase it as likely impact.
- **Note what works.** Record 3–6 strengths. Teams accept criticism better when the audit shows it understood what's good, and strengths tell them what not to break.
- **Respect intentional choices.** A dense table in an expert finance tool may be correct. Judge against the users and tasks from Stage 0, not against a generic consumer-app ideal.

## Stage 3 — Score and prioritise

Use `references/severity-and-scoring.md`. In short: severity 0–4 (cosmetic → blocker) from *frequency × impact × persistence*, effort S/M/L, confidence High/Medium/Low (lower for anything inferred from a static image), and a priority bucket: **Fix now / Next / Later / Consider**. Quick wins = high severity + small effort; surface them.

## Stage 4 — Draft output (stop here and wait)

Produce, in chat or as a draft Markdown file:

1. **Assumptions & limits** — inputs received, what couldn't be verified, and a one-line **lens coverage** note (lenses run / skipped and why). This keeps the audit from drifting toward whatever jumps out first.
2. **Snapshot** — 3–5 sentences: overall state, the biggest risks, quick wins. For websites, add the **5-second first impression** (what / for whom / why / next step / trust: clear or not), stored as `meta.first_impression`.
3. **Scores** — per-lens 1–5 health scores (see scoring reference), plus the **AI-slop likelihood** (Low / Medium / High with the signals found — worded as "looks like", never as a claim of authorship).
4. **Findings** — grouped by priority, each in the format in `references/finding-format.md`.
5. **Strengths.**
6. **Designer review checklist** — generated from `references/designer-review-checklist.md`, tailored to *these* findings: which ones are low-confidence, which need a state/flow the audit couldn't see, which recommendations conflict with possible constraints, which severities are judgement calls. If you've already written the findings JSON, `python scripts/build_report.py findings.json --checklist` gives you the skeleton; add the context-specific items yourself.

End the draft with a clear prompt such as:

> Review the checklist above. Tell me which findings to keep, change or drop (e.g. "drop F07, F12 is severity 2, confirmed"). When you reply **confirmed**, I'll create the final client report (.md) and the Excel issue sheet.

Do **not** create the client deliverables in this stage, even if asked to "do everything at once" — instead, produce the draft and the checklist and explain the gate in one sentence. The person may of course confirm immediately.

## Stage 5 — Final delivery (after confirmation)

When the reviewer confirms:

1. Apply their edits (dropped findings → `status: dropped`, severities changed, notes in `reviewer_note`). Mark the rest `confirmed`. Don't silently re-add dropped findings. Record framing decisions in `meta.include_slop` (`keep` / `reframe` / `drop`, default `reframe`) and `meta.include_consider`.
2. Write everything to one findings JSON file following `assets/findings-schema.json`. This single file feeds every deliverable, so the report and the sheet can never disagree. Check it: `python scripts/validate_findings.py findings.json --final`.
3. **Markdown report:** `python scripts/build_report.py findings.json "<Product> UX-UI Audit.md"`, then polish the executive summary and next steps in plain, client-facing prose (structure and tone: `references/report-writing.md`; template reference: `assets/report-template.md`). To change a finding, edit the JSON and rebuild; don't hand-edit finding data in the Markdown.
4. **Excel issue sheet:** `python scripts/build_excel.py findings.json "<Product> UX-UI Audit.xlsx"`. Sheets: Summary, By Area, Findings, By Screen, Quick Wins, Strengths, Screens, with filters, severity colours, a *Fix status* dropdown and *Team owner* column so it works as a backlog. If openpyxl is missing, it writes a CSV and says so.
5. **Annotated screenshots (optional, when image files are available):** add `boxes` (percent coordinates) to findings and run `python scripts/annotate_screens.py findings.json <screenshots_dir> <out_dir>` to get numbered markers coloured by severity. Reference the images in the report.
6. Deliver the files. Mention in one line that the Markdown converts cleanly to PDF.

If scripts can't run in this environment, write the report by following `assets/report-template.md` directly, and give the sheet as a Markdown table with the same columns.

Writing the final report well: `references/report-writing.md` (structure, tone, how practitioners present audits so they get acted on).

---

## Audit modes

- **Quick** — top 10–15 findings, Fix now + quick wins only, short checklist. Good for sales/outreach audits and first impressions.
- **Standard** — the full workflow above.
- **Deep** — Standard + every relevant reference file + real-data stress test on each key screen + domain pack + test plan for open questions.
- **Re-audit** — when given a previous findings JSON: keep the old IDs, mark each finding *fixed / partly fixed / still open / regressed*, add new ones from the next free ID, and lead the report with progress since last time.
- **Compare** — two products or two versions: same screens, same lenses, findings tagged per product, plus a side-by-side scorecard. Judge each against its own users' tasks, not against each other's style.
- **Outreach mini-audit** — for freelancers and agencies pitching a prospect: 3–5 high-impact, clearly evidenced findings from public pages, each with a concrete fix, one strength, friendly tone, no scores, no AI-slop label. Value first; it must stand on its own even if the prospect never replies. Still goes through the gate.
- **Single screen** — one screenshot: skip flow analysis, say so, and keep findings to what that screen can prove.

Write the audit in the language the user writes in, keeping IDs, severity labels and sheet column names consistent so the files stay usable across teams.

## Quality bar (check before showing any draft)

- Every finding has: screen ID + location, evidence, user impact, severity, recommendation. No exceptions.
- No generic findings ("improve consistency", "enhance UX"). Name the inconsistency.
- Recommendations are specific enough to sketch ("Replace the kebab on each row with inline Approve / Reject buttons; keep rare actions in the menu").
- Modern-pattern recommendations include *why it's better here* — never "because it's modern".
- Nothing claimed about states, interactions or data that the inputs don't show; those go to the checklist.
- Severity distribution is believable — if everything is "critical", nothing is.
- The draft never says the product "was made by AI"; it reports pattern likelihood with evidence.

## Files in this skill

```
SKILL.md                         ← you are here (workflow)
references/                      ← lenses; load only what's relevant
  intake-and-inputs.md  severity-and-scoring.md  finding-format.md
  ux-heuristics.md  laws-of-ux-and-cognition.md  ui-visual-audit.md
  accessibility.md  states-and-edge-cases.md  navigation-and-ia.md
  forms-and-inputs.md  content-and-microcopy.md  dark-patterns.md
  modern-ux-patterns.md  ai-ux.md  ai-slop-signals.md
  localization-rtl.md  domains.md  report-writing.md
  designer-review-checklist.md
  platforms/ saas-web-apps.md  websites.md  mobile-apps.md
assets/  report-template.md  findings-schema.json
scripts/ validate_findings.py  build_report.py  build_excel.py  annotate_screens.py
examples/ sample-findings.json  sample-draft.md  sample-outreach-mini-audit.md
```
