# Writing the final report

The final report is for people who didn't watch you audit: founders, PMs, engineers, sometimes investors. It has to make them act. Lessons from practitioners who run audits for a living keep pointing to the same things:

- **Lead with business impact, not heuristics.** Stakeholders act on "this blocks activation" or "this causes support tickets", not on "violates Nielsen #4". Keep principle references in a small line or in the Excel sheet.
- **Prioritise ruthlessly.** A 90-finding report gets filed and forgotten. Put the top 5–10 issues and the quick wins up front; the rest goes in the sheet.
- **Show, don't tell.** Reference screen IDs and, where the format allows, annotated screenshots. If you can't embed images, make locations precise enough that the team can find them in seconds.
- **Pair every problem with a direction.** A finding without a recommendation reads as criticism; a recommendation without a problem reads as opinion.
- **Include strengths.** They show you understood the product and protect good things from being "fixed".
- **Be honest about limits.** State the method (expert review, not user testing) and what wasn't covered. This builds credibility rather than weakening the report.
- **End with next steps.** What to fix first, what to validate with users, what to measure.
- **Tone:** direct, specific, never mocking. Criticise the design, not the designers.

## Structure (see `assets/report-template.md`)

1. Title, product, date, auditor, scope and inputs
2. Executive summary (≤ 150 words): overall verdict, top 3 risks, top 3 quick wins
3. Scorecard: lens health scores (1–5) with one-line explanations
4. Top priorities (Fix now), each finding in full
5. Quick wins
6. Other findings (Next / Later), grouped by lens or by flow (whichever the client thinks in)
7. Distinctiveness & brand expression (reframed AI-slop section, if kept)
8. Opportunities: modern UX and AI ideas (Consider), if included
9. Strengths
10. Method, limitations and what wasn't verified
11. Recommended next steps (validate, fix, measure)
12. Appendix: screen index (ID → name → description)

## Executive summary: weak vs. strong

Weak: *"Overall the product has a modern look but there are several usability issues across navigation, consistency and accessibility that should be addressed to improve the user experience."* (says nothing anyone can act on)

Strong: *"Ledgerly's day-to-day screens are fast to scan, but new accounts stall before sending their first invoice: a 6-step survey and empty lists that say only "No data" sit right on the activation path. The AI drafting panel can send invoices with no review, the one blocker in this audit. Fixing three items (survey, empty states, overdue status) is about a week of work and targets the activation goal directly."*

## Delivering hard findings

- Name the impact, not the fault: "users can't tell…" rather than "the designer forgot…".
- Acknowledge constraints when known ("likely a result of the fast launch timeline").
- Pair a hard finding with the closest strength, so the team sees what to build on.
- For founders who designed the product themselves, lead with strengths and the 3 highest-impact fixes; keep the long tail in the sheet.

## Website reports: open with the 5-second test

For websites and landing pages, add a short **"First impression"** block right after the executive summary: what a first-time visitor would understand in 5 seconds (what / for whom / why / next step / trust), marked clear ✓ or unclear ✗, with one line on each unclear point. It's the most persuasive part of a website audit because anyone can check it themselves.

## Style rules

- Plain language; define necessary jargon once.
- Short paragraphs; one idea each.
- Use the finding IDs consistently with the Excel sheet so the team can cross-reference.
- Markdown that converts cleanly to PDF: headings, tables, bullet lists; no HTML; avoid very wide tables (max ~6 columns); keep emojis out of the client version except simple ✓/✗ if needed.

## Turning open questions into a test plan

An expert review settles things a reviewer can see: contrast, consistency, labels, missing states. It can't settle comprehension or motivation ("will users understand 'Workspace' vs. 'Team'?", "will they trust the AI draft?"). In the next-steps section, turn the low-confidence and comprehension-type findings into **3–5 questions for a short usability test** (5 users per key segment), so the audit hands over a research plan rather than leaving open guesses.

## Make it a backlog, not a document

The audit has done its job when its findings become tickets. The Excel sheet has *Team owner* and *Fix status* columns for this. Suggest the team import it into their tracker (Jira, Linear, Asana) or work in the sheet directly. Re-auditing after fixes (same screens, same IDs) shows progress and catches regressions.

## What to measure after fixes (suggest where relevant)

Activation rate and time-to-first-value · task success and time on task (usability test) · conversion at the flow's steps · support tickets by topic · feature adoption · error rates · NPS/CSAT comments by theme · accessibility scan results.
