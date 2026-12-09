# Ledgerly (fictional) — Draft UX & UI audit

> Example of a **Stage 4 draft**, the output before the designer gate. It's shortened: the full finding set is in `sample-findings.json`.

## Assumptions & limits
- Inputs: 6 screenshots at 1440px, admin role. No mobile, no error or loading states, no live product.
- Users (from brief): finance managers at 10–200 person companies; key tasks are sending invoices, chasing overdue payments and approving expenses.
- Goal: improve trial-to-paid activation (first invoice sent within 7 days).
- Not verified: hover/focus states, keyboard use, speed, screen-reader behaviour, real-data edge cases.

## Snapshot
Ledgerly's main screens are clean and easy to scan, with good number formatting. The biggest risks sit on the activation path: a 6-step survey before first use, and empty lists that say only "No data". The AI drafting panel can send invoices without a review, which is the only blocker found. Three quick wins (survey trim, empty states, overdue status) would remove most first-session friction.

## Scores
Usability 3 · Visual/UI 4 · Accessibility 3 (visual checks only) · Content 3 · Navigation 4 · States 2 · Modern UX 3 · AI experience 2 · Trust 4
**AI-slop likelihood: Medium.** Several patterns commonly seen in AI-generated or template-based design: the generic "Supercharge" headline (S01), emoji checklist icons (S02) and identical "+12.5%" KPI tiles (S02). Core product screens (S03, S04) read as intentionally designed.

## Fix now
### F04 · AI-drafted invoices can be sent without a review step — Blocker (4)
**Where:** S05 AI side panel → "Generate & send" … *(full format as in finding-format.md)*

### F01 · New users answer six survey questions before seeing the product — Major (3)
…

## Next / Later / Consider
…

## Strengths
- **S03 — Amounts use tabular figures, right-aligned.** Easy column comparison; keep it.
- …

## ✅ Designer review checklist
Reply with decisions, e.g. "F03 drop · F07 → severity 3 · confirmed".

**Verify before confirming**
- [ ] F05: secondary text contrast was estimated from the screenshot. Sample the real colour.
- [ ] F10: does the customer column already show a tooltip on hover?

**States/behaviour not visible in the inputs**
- [ ] Error state when an invoice fails to send (S03/S05)
- [ ] Loading state of the dashboard tiles (S02)

**Possible constraints**
- [ ] F01: does sales use the survey answers for lead routing?
- [ ] F02: do the four proposed statuses match the backend states?

**Severity judgement calls**
- [ ] F07 (seat price): severity 2 or 3? Raise it if billing tickets are frequent.

**Framing decisions**
- [ ] AI-slop section: keep / reframe as "Distinctiveness" / drop
- [ ] Include "Consider" ideas (F09) in the client report: yes / no

**Spot checks**
- [ ] Locations correct · no misreads · recommendations feasible · no customer data quoted

When you reply **confirmed**, I'll create the final client report (.md) and the Excel issue sheet.
