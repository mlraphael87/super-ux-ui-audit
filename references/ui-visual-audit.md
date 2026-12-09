# UI / visual audit

The UI audit asks: does the visual layer make the product easier to understand and use, and is it built as a coherent system? Findings here are typed `UI`.

Work from the outside in: **hierarchy → layout → typography → colour → components → iconography & imagery → states & motion → design-system health → brand & distinctiveness**.

## 1. Visual hierarchy
- The squint test: blur the screenshot mentally — is the most important element still the most prominent? Is there exactly one primary action per view?
- Count focal points. More than 2–3 competing (bold headings, saturated buttons, badges, illustrations) = no hierarchy.
- Data hierarchy in dashboards: the number that drives decisions should dominate, not the chart decoration.
- Secondary/tertiary actions visually subordinate (ghost, link, menu), not three filled buttons in a row.

## 2. Layout, grid and spacing
- Consistent grid/columns; content edges align; no "almost aligned" elements (off by a few px are the most noticeable).
- A spacing scale in use (e.g. multiples of 4/8). Look for random values: 13px here, 18px there.
- Spacing expresses grouping: space *within* a group < space *between* groups (proximity). Equal spacing everywhere is a common failure.
- Line length for reading text ~45–90 characters; long paragraphs spanning a 1440px screen are hard to read.
- Density appropriate to users: expert tables can be compact; onboarding should breathe.
- Responsive: if multiple widths are provided, check reflow, truncation, tap targets, horizontal scrolling of tables.

## 3. Typography
- Limited type scale with clear steps (a modular ratio is a good sign); too many near-identical sizes (14/15/16) blur hierarchy.
- 1–2 families; weights used purposefully (not bold for everything).
- Body text size comfortable (≥ 16px for reading-heavy web; 14px acceptable in dense app UI); line height ~1.4–1.6 for body.
- Numbers: tabular figures and right alignment in tables; consistent decimals; currency/units placed consistently.
- Truncation: ellipses hiding critical info (names, amounts) without tooltip or expand.
- ALL CAPS used sparingly (labels/overlines only), not for sentences.

## 4. Colour
- Colour has meaning: one primary/brand colour for primary actions; semantic colours (success, warning, error, info) used consistently and not for decoration.
- Colour never the only carrier of meaning (status also uses text/icon) — WCAG 1.4.1.
- Contrast: text 4.5:1 (3:1 for large text), UI components and meaningful graphics 3:1 — see `accessibility.md`. Light grey placeholder-ish body text is a common failure.
- Palette size: many slightly different greys/blues = no token system.
- Dark mode (if present): not just inverted; elevation shown with lighter surfaces; saturated colours toned down.
- Charts: distinguishable series (also for colour-blind users), labelled axes, legend near data.

## 4b. Data visualisation (dashboards, reports)
- Chart type fits the question: trends → line; ranking/comparison → horizontal bar (sorted); composition with 2–5 parts → stacked bar; correlation → scatter. Pie/donut only for 2–4 parts, never for comparisons over time. No 3D charts.
- Bar charts start at zero; truncated axes on bars exaggerate differences (misleading).
- Axes labelled with units; gridlines light; values labelled directly where possible instead of a distant legend.
- Series distinguishable without colour (labels, patterns, direct annotation) and with colour-blind-safe palettes; ≤ 5–7 series per chart.
- Sparklines and KPI deltas say what they compare against ("vs. last 30 days").
- Empty, partial and "not enough data yet" states designed for every chart.
- Tooltips show exact values and dates; time ranges consistent across widgets.
- Decorative charts with no axes or values (common in AI-generated dashboards) are a finding: they look like data but inform nothing.

## 5. Components and patterns
- Buttons: clear variants (primary/secondary/tertiary/destructive), consistent sizes, labels as verbs ("Create invoice" not "Submit").
- Inputs: visible labels (not placeholder-only), consistent heights, clear focus/error states.
- Tables: sticky headers for long lists, aligned columns, sortable where needed, row hover, sensible column order (identity → key status → key numbers → actions).
- Cards: used for genuinely separate objects — not every section in a card (card-in-card is a slop tell).
- Modals: used for focused, short tasks; not for complex forms or nested modals.
- Toasts: for confirmations of non-critical actions; never for errors that need action.
- Tabs vs. segmented controls vs. dropdowns used consistently.
- Toasts: auto-dismiss no faster than ~5s for anything with text to read, pause on hover/focus, stack sensibly, and never carry the only copy of an error or an undo link users need later.
- Modals: one at a time (no modal-on-modal), close with Esc and a visible close button, primary action on the consistent side, fit small laptop heights (scrolling body, fixed footer), not used for content users need to compare with the page behind.
- Popovers/menus: don't clip at screen edges; menus of 10+ items get search or grouping.
- Elevation: shadows/elevation levels consistent and meaningful (menus above cards above page), not a different soft shadow on every component.
- Radius logic: nested rounded corners look right when inner radius ≈ outer radius − padding; identical big radii on nested elements look "off".
- Optical alignment: icons vertically centred with text (not just mathematically), text baselines aligned across adjacent columns/cards.

## 6. Iconography and imagery
- One icon set, one style (stroke width, corner radius, filled vs. outline) and consistent size.
- Icons paired with labels unless universally understood (search, close, menu are borderline for some audiences).
- Emoji used as UI icons → inconsistent rendering across platforms and a common slop tell.
- Illustrations: purposeful (empty states, onboarding), consistent style; not generic 3D blobs.
- Product imagery shows the real product rather than abstract decoration.

## 7. States and motion
- Every interactive component has visible states: default, hover, focus, active/pressed, disabled, loading, error, selected. Static screens usually show only default → put missing ones on the checklist.
- Disabled buttons explain why (tooltip/helper) when users can't proceed.
- Motion purposeful (feedback, continuity), short (150–300ms for UI), respects reduced-motion preferences (verify).

## 7b. Interface inventory (fast consistency method)

With several screens, build a quick inventory before judging consistency: list every distinct button style, input style, text colour, heading size, icon style, card style and status-pill style you can see, with the screens where each appears. Counting variants ("7 button styles, 4 of them filled") turns a vague "inconsistent" into a precise, fixable systemic finding, and the inventory itself is a useful appendix for the client's design-system work.

## 8. Design-system health
(strongest with Figma access, partly visible in screenshots)
- Same component rendered differently across screens = drift.
- One-off colours/text styles not mapped to tokens (Figma: unattached styles, detached instances).
- Components missing variants (no error state for inputs, no loading state for buttons).
- Spacing and radius values outside the scale.
- Naming: layers/components named meaningfully (matters for handoff and AI tooling).
- Report design-system issues as systemic findings with all affected screens, not one finding per screen.

## 9. Brand and distinctiveness
- Does the UI express a recognisable identity (type choice, colour, illustration, voice), or could it be any product? Cross-check with `ai-slop-signals.md`.
- Brand expression must not hurt usability (brand colour as low-contrast text, decorative fonts for body).

## UI finding examples

- "Three filled buttons with equal weight on S04 make the primary action ('Send invoice') unclear" — UI · Visual · severity 2
- "Systemic: 11 different grey text colours across S01–S09 — no clear secondary/tertiary text tokens" — UI · Visual · severity 1–2, effort M
- "Amounts in S03 table are left-aligned in proportional figures, making columns hard to compare" — UI · Visual · severity 2, effort S (quick win)
