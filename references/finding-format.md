# Finding format

One format for every finding, so the draft, the final report and the Excel sheet all line up. The fields map 1:1 to `assets/findings-schema.json`.

## Fields

| Field | Required | Notes |
|---|---|---|
| `id` | ✓ | `F01`, `F02`… stable through review; don't renumber after the reviewer comments |
| `title` | ✓ | The problem in ≤ 12 words, user-centred ("Users can't tell which invoices are overdue") — not the fix, not the heuristic name |
| `type` | ✓ | `UX` or `UI` (pick the main nature; content/a11y issues still get UX or UI) |
| `lens` | ✓ | Usability, Visual, Accessibility, Content, Navigation, Forms, States, Modern UX, AI UX, AI-slop, Conversion (websites), Trust & ethics, Platform, Localisation |
| `screens` | ✓ | Screen IDs, e.g. `["S03","S05"]` |
| `location` | ✓ | Exactly where: region + element ("Row actions column, three-dot menu") |
| `evidence` | ✓ | What is observed. Quote copy verbatim; describe visuals precisely |
| `impact` | ✓ | Who is affected and what happens to them / the business |
| `principles` | ✓ | 1–3 references (e.g. "Nielsen #1 Visibility of status", "Fitts's law", "WCAG 1.4.3") — supporting, not the argument |
| `severity` | ✓ | 0–4 with a one-line `severity_reason` |
| `effort` | ✓ | S / M / L |
| `confidence` | ✓ | High / Medium / Low |
| `priority` | ✓ | Fix now / Next / Later / Consider |
| `recommendation` | ✓ | Specific, sketchable change. If there are options, give the preferred one first |
| `modern_alternative` | – | When a dated pattern has a better modern option (from `modern-ux-patterns.md`) |
| `ai_opportunity` | – | When AI could remove the step entirely (from `ai-ux.md`) |
| `verify` | – | What the designer must check before confirming (feeds the checklist) |
| `boxes` | – | Markers for annotated screenshots: `[{"screen":"S03","x":55,"y":18,"w":12,"h":60}]`, in percent of image width/height, measured from the top-left corner. Estimate from the screenshot; a slightly generous box is better than a tight wrong one |
| `progress` | – | Re-audits only: `new`, `fixed`, `partly fixed`, `still open`, `regressed` |
| `product` | – | Compare mode only: which product/version the finding belongs to |
| `status` | ✓ | `draft` → `confirmed` / `changed` / `dropped` |
| `reviewer_note` | – | Added during the gate |

## Draft layout (Markdown)

```markdown
### F07 · Users can't tell which invoices are overdue — Major (3) · Fix now
**Where:** S03 Invoices list → Status column
**Type / lens:** UX · Usability
**Evidence:** "Pending", "Open" and "Due" use the same grey pill; overdue rows look identical to new ones. No filter or sort for due date is visible.
**Impact:** Finance users scanning for what to chase must open each invoice; overdue items are missed, delaying collections.
**Principles:** Nielsen #1 Visibility of system status · Von Restorff effect · Recognition over recall
**Severity reason:** Daily task for every finance user; leads to missed payments.
**Recommendation:** Collapse statuses to Draft / Sent / Overdue / Paid; give Overdue a red-tinted pill with the days overdue ("12 days overdue"); add a default "Overdue first" sort and a saved filter.
**Modern alternative:** Smart default view "Needs attention" that surfaces overdue + failed payments at the top.
**Effort:** S · **Confidence:** High
**Verify:** Confirm the four statuses match the real billing states in the backend.
```

## Writing rules

- **Title states the user problem**, not "Inconsistent buttons". Good: "Two different 'primary' button styles make the main action unclear on S02 and S06".
- **Evidence is checkable.** Someone looking at the same screenshot should see exactly what you describe.
- **Impact names a person and a consequence.** Use the users from intake ("new workspace admins", "approvers on mobile").
- **One recommendation, then alternatives.** Avoid "consider maybe exploring". Say what to do.
- **Don't stack principles to look rigorous.** One strong reference beats four weak ones.
- **Locate like a map.** Name the region first, then the element: "top bar, right side → bell icon", "table row actions → three-dot menu", "modal footer → secondary button". Use visible text in quotes whenever there is any. Avoid "the button" or "this section".
- **Problem → insight → recommendation.** The evidence says what's there, the impact says why it matters, the recommendation follows from both. If the recommendation could be pasted under any other finding, it's too generic.
- **Group systemic issues.** If the same problem appears on 6 screens, one finding with all screen IDs, flagged `systemic` in the title ("Systemic: …").

## Finding strengths (they're easy to skip — don't)

Look for: a clear primary action per screen; thoughtful empty states; good number formatting; consistent components; helpful microcopy; undo instead of confirmations; visible system status; accessible contrast; keyboard shortcuts shown in tooltips; honest pricing; well-designed AI review steps. A strength must be specific and tied to a screen, just like a finding. "Clean design" is not a strength; "Every list shows a count and last-updated time (S02, S03)" is.

## Strengths format

```markdown
- **S02 Dashboard — clear "next step" card.** First-run users see one obvious action ("Connect your bank"), which matches the activation goal. Keep it when redesigning.
```
