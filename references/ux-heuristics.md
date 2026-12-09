# Master usability heuristic set

The classic heuristic sets overlap heavily. Running them one after another produces duplicate findings. This file merges them into **12 master heuristics**. Each one lists the sources it consolidates, so a finding can still cite the familiar name ("Nielsen #1"). For each heuristic you get **look for** cues (what a violation looks like on screen), **SaaS signals** and **false-positive guards** (when it is *not* a problem).

Sources merged: Nielsen's 10 usability heuristics (1994/2020) · Shneiderman's 8 golden rules · Norman's design principles (affordances, signifiers, mapping, constraints, feedback, conceptual models) · Tognazzini's first principles of interaction design · Gerhardt-Powals' cognitive engineering principles · Krug's "Don't make me think" · ISO 9241-110 interaction principles. See `SOURCES.md` in the repo.

---

## H1 · Visibility of status and feedback
*Nielsen #1 · Shneiderman "informative feedback" · Norman "feedback" · ISO "self-descriptiveness"*

**Look for**
- Actions with no visible response (save, send, upload, sync, AI generation)
- Long operations without progress (spinner only, no estimate, no "you can leave this page")
- Status shown only by colour, or only on a detail page instead of the list where decisions are made
- Stale data with no "last updated" / sync indicator
- Background jobs (imports, exports, reports) that finish silently
- Current location missing (no active nav state, no page title, no breadcrumb in deep hierarchies)

**SaaS signals:** sync status, seat/usage limits, trial days left, integration health, approval state, who else is editing.

**Guards:** instant actions (toggle, inline edit that visibly changes) don't need extra toasts — adding them creates noise.

## H2 · Match with users' world and language
*Nielsen #2 · Norman "conceptual model" · Gerhardt-Powals "familiar units"*

**Look for**
- Internal/system jargon in UI ("Entity", "Object ID", "Sync job failed: 409")
- Labels that reflect the database structure rather than the user's job
- Icons whose meaning is cultural or ambiguous without labels
- Units, date formats, currency not matching the user's locale or industry convention
- Order of steps that doesn't match the real-world process

**Guards:** domain jargon is fine when it *is* the users' language (accountants say "accrual"). Check against the stated user group.

## H3 · User control, reversibility and freedom
*Nielsen #3 · Shneiderman "permit easy reversal", "keep users in control" · Tognazzini "protect users' work"*

**Look for**
- Destructive actions without undo, or with confirmation dialogs as the only safety net
- Modals/wizards with no visible way out, or "Cancel" that discards work silently
- Multi-step flows where going back loses data
- Automations or AI actions applied without preview or revert
- Forced tours, forced upgrades, unskippable steps

**Guards:** irreversible actions with legal/financial weight (sending money) legitimately use confirmation — the finding is only if the confirmation lacks the key details (amount, recipient).

## H4 · Consistency and standards
*Nielsen #4 · Shneiderman "strive for consistency" · Tognazzini "consistency" · Jakob's law*

Split this into three checks, because they get confused:
- **Internal** — same thing looks/behaves/is named the same across the product (buttons, terms, icons, date formats, placement of primary action)
- **External** — follows platform and web conventions (logo → home, underlined/colour links, ⌘/Ctrl shortcuts, standard form controls)
- **Visual-system** — see `ui-visual-audit.md` (tokens, spacing, components)

**Look for:** two names for one concept ("Workspace" / "Team" / "Org"); two differently labelled entry points for the same action ("Add a page" and "New page") that make users wonder whether they differ; primary action switching sides between screens; custom controls replacing standard ones with no benefit.

**Guards:** deliberate differentiation for a reason (destructive actions styled differently) is not inconsistency.

## H5 · Error prevention
*Nielsen #5 · Shneiderman "prevent errors" · Norman "constraints"*

**Look for**
- Free-text where a picker/constraint would prevent invalid input
- Destructive and safe actions placed adjacently with similar styling
- No warning before an action with wide blast radius ("apply to all 3,000 records")
- Ambiguous options in selects; defaults that are risky
- Bulk actions with unclear scope (selected vs. all filtered vs. all)

## H6 · Recognition over recall
*Nielsen #6 · Shneiderman "reduce short-term memory load" · Gerhardt-Powals*

**Look for**
- Users must remember IDs, codes, earlier choices or info from another screen
- Icon-only toolbars without labels or tooltips for non-universal actions
- Filters that are applied but not visibly displayed
- Empty search with no recent items, suggestions or examples
- Settings whose effect isn't visible where it applies

## H7 · Efficiency and flexibility
*Nielsen #7 · Shneiderman "enable shortcuts" · Tognazzini "efficiency of the user"*

**Look for**
- Frequent tasks needing many clicks or page loads
- No bulk actions on lists where users handle many items
- No keyboard shortcuts / command palette in a power-user tool
- No saved views, templates, duplicates or defaults for repeated work
- Re-entering data the system already has

**Guards:** don't recommend power features for occasional-use consumer flows. Keyboard-first design works when the audience already thinks in shortcuts (developers, PMs, ops, finance power users); for occasional users it's a nice extra, never the main route.

## H8 · Aesthetic and minimalist design (signal over noise)
*Nielsen #8 · Krug "get rid of half the words" · Gerhardt-Powals "reduce uncertainty"*

**Look for**
- Competing focal points; everything bold/coloured so nothing stands out
- Decoration that pushes key data or actions below the fold
- Repeated or obvious copy (instructions restating labels)
- Dashboards showing every metric instead of the ones tied to decisions

**Guards:** density is not clutter. Expert tools can be dense *and* clear if hierarchy and alignment are strong. A useful test, borrowed from teams known for calm, dense UIs: does each element *earn* the attention it takes? Muted chrome with colour reserved for status and primary actions usually beats colourful everything.

## H9 · Error recognition, diagnosis and recovery
*Nielsen #9 · Shneiderman "simple error handling"*

**Look for**
- Error messages that blame, are vague ("Something went wrong") or show codes only
- Errors far from the field or only at the top of long forms
- No path forward (retry, edit, contact support with context)
- Input cleared after an error
- Silent failures (nothing happens)

## H10 · Help, guidance and learnability
*Nielsen #10 · ISO "suitability for learning"*

**Look for**
- Complex features with no inline help, examples or "learn more"
- Help that lives only in an external docs site
- Onboarding that explains UI chrome rather than getting the user to first value
- Empty states that don't teach the next action

## H11 · Clear affordances, signifiers and mapping
*Norman · Tognazzini "visible interface" · Fitts's law link*

**Look for**
- Clickable things that don't look clickable (flat text links, cards with hidden click areas); non-clickable things that look clickable
- Controls far from what they affect (bulk action bar at the top of a 200-row table when rows are selected at the bottom)
- Toggle/switch states that are ambiguous (is it ON now, or what clicking will do?)
- Hidden gestures or hover-only actions with no other route

## H12 · Users' trust, safety and data
*Tognazzini "protect users' work" · trust research · dark-pattern literature*

**Look for**
- Unclear what data is shared, saved, visible to others, or sent to AI
- Autosave unclear → fear of losing work
- Unexpected costs, unclear plan limits, surprise seat charges
- Permissions/visibility of shared items unclear ("Who can see this?")
- Security moments (2FA, API keys, payouts) without reassurance and clarity

See `dark-patterns.md` for deceptive design.

---

## Cross-screen checks (do these after single-screen review)

1. **Task completion:** for each key task, count steps, decisions, context switches. Flag steps that add no value.
2. **Terminology map:** list every noun used for core objects; flag synonyms.
3. **Primary action placement:** same position and style across comparable screens?
4. **State coverage:** for every list/detail, were empty/loading/error/partial states provided? (unknown → checklist)
5. **Dead ends:** screens with no obvious next step.
