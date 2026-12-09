# Severity, scoring and prioritisation

## Severity (0–4)

Judge each finding on three factors, then pick the level that best fits. Write one sentence of reasoning per finding so a reviewer can disagree with something concrete.

- **Frequency** — how many users hit it, how often (every session vs. rare edge case)
- **Impact** — how badly it hurts when it happens (annoyance → wrong decision → data loss / money lost / task impossible)
- **Persistence** — do users get past it once they learn it, or does it bite every time?

| Level | Label | Meaning | Typical examples |
|---|---|---|---|
| 4 | **Blocker** | Users can't complete a key task, or lose money/data, or are exposed to legal/accessibility risk | Primary CTA unreachable on mobile; destructive action with no confirmation or undo; form error that wipes input; keyboard trap |
| 3 | **Major** | Key task is slowed, error-prone or confusing for many users; likely hurts activation, conversion or trust | Unclear pricing before commitment; ambiguous status labels on a core list; no feedback after save |
| 2 | **Minor** | Friction or inconsistency users work around | Inconsistent button styles across screens; table not sortable by the obvious column |
| 1 | **Cosmetic** | Polish issue; fix when nearby work happens | Slight misalignment; inconsistent icon stroke |
| 0 | **Not a problem / Opportunity** | Not a usability problem; logged as an idea | "Could offer a ⌘K command palette" |

Boosters — raise one level when: the issue is on the activation path or a money/health/legal flow; it affects users with disabilities in a way that blocks them; it damages trust (unexpected charges, unclear data use).

Damper — lower one level when the affected feature is used rarely *and* by experts who are known to cope.

**Reach in B2B:** an admin-only screen may be used by 1 person per account, but if that person is blocked, the whole account is (SSO setup, billing, integrations). Judge frequency by the *accounts* affected, not just by the users.

### Calibration examples (SaaS)

| Situation | Severity | Why |
|---|---|---|
| "Delete workspace" sits next to "Save" with the same style, no confirmation | 4 | Irreversible, whole account affected |
| Trial users can't find how to connect their bank, the step that unlocks all value | 4 | Blocks activation for everyone |
| Invoice status labels overlap ("Open" vs. "Pending") | 3 | Daily decisions made on wrong reading |
| Filters reset when returning from a detail page | 3 | Repeated friction on a core loop |
| Settings save silently with no confirmation | 2 | Users unsure, re-check; no damage |
| Inconsistent date formats between list and detail | 2 | Confusing, workaround obvious |
| Icon stroke widths differ between sidebar and toolbar | 1 | Polish only |
| No command palette in a mid-complexity tool | 0 | Opportunity, not a defect |

### Calibration examples (websites)

| Situation | Severity | Why |
|---|---|---|
| Checkout adds a fee at the last step | 4 | Abandonment and legal risk |
| Primary CTA hidden behind a chat widget on mobile | 4 | Blocks the main conversion |
| Headline doesn't say what the product does; subhead doesn't either | 3 | Fails the 5-second test for every new visitor |
| Pricing only via "Contact sales" for a self-serve product | 3 | High-intent visitors leave |
| Testimonials without names or companies | 2 | Weakens trust; not blocking |
| Footer links inconsistent across pages | 1 | Minor |

For websites, add **Conversion** and **Trust** to the scorecard areas when the audit's goal involves leads or sales.

### Calibration examples (mobile apps)

| Situation | Severity | Why |
|---|---|---|
| Paywall close button appears only after a delay or is nearly invisible | 4 | Deceptive; store-rule and trust risk |
| Submit button hidden behind the keyboard on small phones | 4 | Task impossible for some users |
| All permissions requested in a burst on first launch | 3 | Denials are hard to recover; core features lose access |
| Back gesture from a sub-screen exits the app | 3 | Disorienting; frequent |
| Large text sizes truncate key labels | 2–3 | Depends on whether a task is blocked |
| Tab icons without labels | 2 | Recognition harder; workaround is trial and error |
| Haptics on every tap | 1 | Annoying, not blocking |

For mobile apps, add **Platform fit** (conventions, gestures, system integration) to the scorecard areas.

## Effort (rough, for prioritisation only)

- **S** — copy, colour, spacing, single-component change; hours to a day
- **M** — new state, component variant, flow tweak; days
- **L** — IA change, new feature, cross-team work; weeks

Say effort is an estimate from the outside; the team's estimate wins.

## Confidence

- **High** — directly visible in the input
- **Medium** — inferred from strong visual cues (e.g. likely contrast failure, probable missing feedback)
- **Low** — depends on behaviour or context the input doesn't show; always goes on the designer checklist

## Priority buckets

| Bucket | Rule of thumb |
|---|---|
| **Fix now** | Severity 4; or severity 3 on a key task |
| **Next** | Other severity 3; severity 2 with effort S on a key task (quick wins live here too) |
| **Later** | Remaining severity 2; severity 1 |
| **Consider** | Severity 0 opportunities, modern-pattern and AI ideas that aren't fixing a problem |

**Quick wins** = severity ≥ 2 and effort S. Always list them separately — they are what gets done first and builds trust in the audit.

## Lens health scores (1–5)

Give each lens a score for the snapshot. Base it on the findings, not on vibes:

- **5** — no findings above severity 1; strong examples of good practice
- **4** — a few minor (2) issues
- **3** — at least one major (3) issue or many minor ones
- **2** — several majors, or one blocker
- **1** — multiple blockers; the lens is fundamentally broken

Lenses: Usability · Visual/UI · Accessibility · Content · Navigation/IA · Forms (if any) · States & feedback · Modern UX · AI experience (if any) · Trust & ethics. Leave a lens out rather than scoring it without evidence.

Finding `lens` values map to scorecard areas like this: Usability → Usability · Visual → Visual / UI · Accessibility → Accessibility · Content → Content · Navigation → Navigation & IA · Forms → Forms · States → States & feedback · Modern UX → Modern UX · AI UX → AI experience · Conversion → Conversion · Trust & ethics → Trust & ethics. Platform findings count toward **Platform fit** on mobile audits (otherwise toward the area they affect most); Localisation findings count toward the area they affect most.

Severity-0 "Consider" ideas don't lower a lens score. A product isn't worse for lacking an idea; score only real problems. AI-slop findings feed the *Visual/UI* and *Content* scores at their own (usually low) severity, so the score doesn't double-count them.

Don't average into a single "UX score out of 100" unless the user asks. A single number hides where the problems are and invites arguing about the number.

## Severity sanity check

Before finishing the draft, look at the distribution. A typical audit of a working product has few blockers, a handful of majors and many minors. If more than ~30% of findings are severity 4, re-check: are they really blocking, or just annoying you?
