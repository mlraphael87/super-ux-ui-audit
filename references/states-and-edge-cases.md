# States, feedback and edge cases

Products are usually designed in their happy path: sample data that fits perfectly, everything loaded, nothing wrong. Real users meet the other states constantly. Missing states are one of the highest-value finding categories, and one of the clearest signs of an unfinished or AI-generated design.

## The state matrix

For each key list, detail view and flow, check which states exist. If the input doesn't show a state, don't assume it's missing — put it on the checklist.

| State | What good looks like | Common failure |
|---|---|---|
| **First-use empty** | Explains what will appear here, why it matters, one clear first action, maybe a template/sample/import | Blank table with "No data" |
| **User-cleared empty** | Positive confirmation ("All caught up") | Same scary empty state as first use |
| **No results (search/filter)** | Shows the active query/filters, offers to clear or broaden | "No results" with filters hidden |
| **Loading** | Skeletons matching layout for content; progress for long jobs; keeps previous data visible on refresh | Full-page spinner; layout jumps |
| **Partial / slow** | Content renders as it arrives; long tasks run in background with notification | Everything blocked waiting for the slowest call |
| **Error (recoverable)** | Says what happened in plain words, keeps input, offers retry/fix | Code-only errors, lost input |
| **Error (system/outage)** | Honest status, link to status page, what still works | Generic "Oops" illustration |
| **Offline / sync conflict** | Clear indicator, queued changes, conflict resolution | Silent data loss |
| **Permission denied** | Explains who has access and how to request it | Hidden features with no explanation, or 403 page |
| **Limit reached / plan gate** | Explains the limit, the impact, options (upgrade, clean up) without blocking urgent work unfairly | Surprise hard block mid-task |
| **Success** | Confirms what happened and what's next; links to the created thing | Toast that vanishes before reading; no next step |
| **Destructive confirm** | States consequence and scope; offers undo where possible | "Are you sure?" with no details |
| **Disabled** | Explains why it's disabled and how to enable | Greyed button with no reason |

## Undo and optimistic updates (when the product uses them)

- Undo is offered right where the action happened, stays long enough to use (≈5–10s, longer for bulk actions), and works with the keyboard (⌘/Ctrl+Z where it fits).
- Bulk undo restores everything the bulk action touched.
- Optimistic UI must handle failure visibly: the item returns to its previous state *and* the user is told why, with a retry. Silent rollbacks are worse than a spinner.

## Mobile lifecycle states

- **Backgrounded and resumed:** form input and scroll position kept; data refreshes without jumping the user to the top
- **Interrupted:** a phone call or switching apps mid-payment or mid-upload doesn't lose progress or double-charge
- **Killed and relaunched:** returns to a sensible place, not always to the splash screen and home
- **Low storage / low battery / data saver:** heavy features degrade gracefully

## Data edge cases (the "real data" test)

Mentally replace the demo content with realistic data and see what breaks:

- **Long values:** 60-character company names, long emails, German/Finnish words, unbroken URLs
- **Short / missing values:** no avatar, no description, null amounts, first name only
- **Volume:** 0 items, 1 item, 10,000 items (pagination, virtualisation, bulk actions, search)
- **Numbers:** negative amounts, very large numbers, many decimals, multiple currencies, time zones
- **Dates:** past due, today, far future, different formats, relative vs. absolute time
- **Text direction & scripts:** RTL, CJK, emoji in names
- **Roles:** viewer vs. editor vs. admin vs. billing owner — what does each see?
- **Concurrency:** two people editing; item deleted while open

Findings from this test are often **Medium confidence** ("Company names in the S02 sidebar truncate at ~18 characters without a tooltip, so similar names will be indistinguishable"). They're still valuable — real data breaks most "finished" designs.

## Feedback timing (verify with recordings or live product)

- < 100ms: direct manipulation feels instant
- ~1s: user notices delay; show a subtle indicator
- > 1s: show a loading state
- > 10s: show progress and let users do something else

## AI-specific states

See `ai-ux.md`: generating/streaming, partial output, low-confidence, refusal, wrong answer, rate limit, and the user editing the AI's output.
