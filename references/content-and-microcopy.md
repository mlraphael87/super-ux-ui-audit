# Content and microcopy

Words are interface. Many "UX problems" are copy problems that cost almost nothing to fix — the best quick-win source in most audits.

## Check

- **Clarity over cleverness.** Labels say what happens. Jokes in errors and empty states only if the brand allows and the moment isn't stressful.
- **Front-load meaning.** First 2–3 words carry the point (people scan in an F- or layer-cake pattern).
- **Consistent terminology.** Build a quick glossary of core nouns and verbs from the screens; flag synonyms ("Delete" vs. "Remove" vs. "Archive" used interchangeably while they mean different things).
- **Buttons are verbs + object.** "Save changes", "Invite teammates", not "OK", "Submit", "Yes".
- **Confirmation dialogs** restate the action in the button ("Delete 3 invoices") so users don't have to read the body.
- **Errors:** what happened + why (if useful) + what to do. No blame ("You entered an invalid…"), no codes alone.
- **Empty states:** what this is for + how to start + one action.
- **Numbers and dates:** units, currency, time zone, relative vs. absolute time ("3 days ago" with exact date on hover for audit-critical data).
- **Tone:** consistent voice across screens; appropriate to the domain (finance and health need calm precision).
- **Readability:** aim for plain language (roughly grade 7–9 for general audiences); short sentences; avoid nominalisations ("perform an export" → "export").
- **Inclusive language:** neutral pronouns, no ableist idioms, culturally neutral examples.
- **Truthfulness:** marketing claims inside the product ("instant", "AI-powered") must match reality.
- **False precision and unexplained numbers:** values like "0.9528875%" or "Score: 73.42" without context look like debug output. Round to what's meaningful and say what the number means and where it comes from. *Guard:* a deliberately live, ticking counter ("payments processed right now") uses precision to signal real time. The finding then is only whether its meaning is clear.
- **Audience vocabulary drift:** copy written in the builders' vocabulary ("tokens", "LLM", "MCP", "API-first") on pages aimed at business buyers who don't use those words. Check each headline against the stated audience: would a CFO say this sentence?
- **Competing CTAs:** two or three different primary-weight calls to action in the same view ("Get started", "See a demo", "Talk to sales") split attention. One primary, the others visibly secondary.

## Formulas that work

- **Error:** [What happened] + [how to fix it] (+ [what was kept]). "Card declined by your bank. Try another card or contact your bank. Your order is saved."
- **Empty state:** [What this place is for] + [the first action] (+ [a shortcut: template, import, sample]). "Invoices you send appear here. Create your first invoice — or import from CSV."
- **Destructive confirm:** title = question with object and scope ("Delete 3 invoices?"), body = consequence ("Customers will no longer be able to pay them."), button = verb + object ("Delete invoices").
- **Success:** [What happened] + [what's next / link]. "Invoice sent to Northwind. View invoice · Send another."
- **Disabled explanation:** [Why] + [how to enable]. "Add a bank account to enable payouts."

## Mechanics

- One capitalisation style for UI labels (sentence case is easiest to read and translate); Title Case only if it's the platform/brand convention, but then everywhere.
- Consistent number, date and currency formats across screens; same abbreviations (k/M) everywhere.
- Consistent punctuation in lists and buttons (no full stops on buttons; full stops on full sentences).
- Avoid "Click here" / "Learn more" repeated with no context; links describe the destination.

## Generic-copy red flags (also AI-slop signals)

"Unlock your potential", "Seamless", "Supercharge", "Revolutionize", "Elevate", "Empower your team", "Built for modern teams", "All-in-one platform", "Effortlessly", "Harness the power of AI", "Take your X to the next level" — especially when stacked, or with no concrete claim behind them. Recommend specific, testable copy ("Close your books 5 days faster" if true).

## Quick copy audit method

1. List every button label on the key flows — flag non-verbs and vague verbs.
2. List every status label — check they form a clear, non-overlapping set.
3. Read every error and empty state aloud — does it help the user act?
4. Compare terminology across screens — note synonyms.
5. Check page titles/H1s describe the page's job.
