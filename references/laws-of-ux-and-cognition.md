# Laws of UX, cognition and behaviour

Use these to *explain* and *strengthen* findings, not to generate them. A finding should start from something a user struggles with; a law then explains why and predicts how much it matters. Cite at most one or two per finding.

Each entry: what it predicts → how it shows up in an interface → audit cue.

## Motor and perception

| Principle | Audit cue |
|---|---|
| **Fitts's law** — time to hit a target depends on its size and distance | Small or far-away primary actions; tiny icon buttons; important targets crammed in corners of large screens; destructive buttons next to frequent ones. Targets < 24×24 CSS px on web (WCAG 2.5.8) or < 44pt/48dp on touch |
| **Gestalt: proximity** | Labels closer to the wrong field; equal spacing everywhere so groups dissolve |
| **Gestalt: similarity** | Different things styled alike (tags vs. buttons); same things styled differently |
| **Gestalt: common region** | Related controls not enclosed together; or everything boxed (card-in-card noise) |
| **Gestalt: continuity / alignment** | Ragged alignment breaks reading lines in forms and tables |
| **Gestalt: figure–ground** | Modals/popovers that don't separate from the page; low-contrast overlays |
| **Von Restorff (isolation) effect** | The thing that should stand out (overdue, error, primary CTA) doesn't; or too many things stand out |
| **Selective attention / banner blindness** | Important info styled like an ad or a generic banner gets ignored |
| **Change blindness / attentional tunnelling** | Updates far from where the user is looking go unnoticed: a toast in the bottom-left while the user works top-right, a counter that changes silently, validation shown at the top of a long form. Feedback belongs near the user's focus |
| **Gestalt: uniform connectedness & Prägnanz** | Lines, shared backgrounds and connectors group elements more strongly than proximity; ambiguous, busy shapes are read as the simplest form, so overly complex visuals get misread |

## Memory and cognitive load

| Principle | Audit cue |
|---|---|
| **Miller's law / working-memory limits** | Users must hold several values in mind across screens; long unchunked numbers (IBAN, IDs) |
| **Cognitive load (intrinsic vs. extraneous)** | Extraneous load from layout, jargon, inconsistent patterns; flag that, not the inherent complexity of the task |
| **Chunking** | Long forms not grouped; long numbers not formatted; dense paragraphs |
| **Serial position effect** | Key nav items buried in the middle of long lists; best info at start and end |
| **Zeigarnik effect** | Incomplete setup not surfaced (checklists help users finish) |
| **Recognition over recall** | See H6 |

## Decision-making and time

| Principle | Audit cue |
|---|---|
| **Hick's law** — decision time grows with the number and complexity of choices | Menus with 15 equal-weight options; pricing pages with too many plans/toggles; settings with no grouping or defaults |
| **Choice overload / paradox of choice** | Many templates with no recommendation or preview |
| **Default effect** | Risky or unhelpful defaults; or no sensible default at all |
| **Doherty threshold** (~400ms feels instant) | Slow interactions without optimistic UI or progress (verify — static inputs can't show speed) |
| **Goal-gradient effect** | Progress indicators missing on multi-step setup; users motivated near the end |
| **Peak–end rule** | Onboarding/checkout ends flat (no success moment); worst moment in a flow left unaddressed |
| **Parkinson's law** | Open-ended tasks with no structure/time framing; forms without "takes 2 minutes" |
| **Loss aversion / framing** | Plan downgrade or cancellation flows; billing language (used ethically, not as a dark pattern) |
| **Anchoring** | Pricing order; first number seen influences judgement |
| **Decoy effect** | A plan or option added mainly to make another look better. Legitimate when the decoy is a real, sensible option; deceptive when it's designed never to be chosen. Flag only clear manipulation, under dark patterns |
| **Status quo / inertia** | Users rarely change defaults, so whatever is default *is* the product for most users; audit defaults as carefully as options |

## Simplicity and expectations

| Principle | Audit cue |
|---|---|
| **Jakob's law** — users expect your product to work like the ones they already use | Reinvented conventions (custom scrollbars, unusual nav placement, non-standard icons for save/search/share) without clear benefit |
| **Tesler's law** (conservation of complexity) | Complexity pushed to the user that the system could absorb (manual formatting, re-entering data, picking options the system could infer) |
| **Occam's razor / KISS** | Extra steps, fields, options that serve no task |
| **Pareto principle** | Equal emphasis on rarely used features vs. the 20% used constantly |
| **Postel's law** — be liberal in what you accept | Inputs rejecting harmless variations (spaces in card numbers, phone formats, case-sensitive codes) |
| **Aesthetic–usability effect** | Polished visuals hiding real usability problems in testing — note when the UI *looks* finished but flows are broken (also an AI-slop tell) |
| **Mental model mismatch** | Objects behaving differently from what their name suggests ("Archive" deletes) |

## Motivation and habit (use carefully)

| Principle | Audit cue |
|---|---|
| **Activation / aha moment** | Path to first value unclear or long; value delayed behind setup |
| **Fogg behaviour model** (motivation × ability × prompt) | Prompts arriving when ability is low (asking for invites before value); prompts missing at the right moment |
| **Social proof** | Missing where it would reduce risk (B2B trust), or fake/unverifiable |
| **Reciprocity** | Asking for data/payment before giving value |
| **Commitment & consistency** | Small first commitments lead to larger ones — check they're honest, not manipulative |

If a principle is used to push users against their interest (fake scarcity, confirmshaming), audit it under `dark-patterns.md`.

## Cognitive biases to watch in *your own* audit

- **Expert blind spot** — you understand jargon users don't
- **Not-the-user bias** — finding a product confusing may just mean you're not its target user; re-check against the stated users and their tasks before logging it
- **Familiarity bias** — the product you're used to isn't the standard
- **Severity inflation** — annoyance ≠ blocker
- **Screenshot bias** — static images exaggerate density and hide motion/feedback; mark interaction claims Medium/Low confidence
