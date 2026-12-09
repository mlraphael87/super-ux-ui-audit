# Dark patterns and ethical design

Deceptive design hurts users and, increasingly, creates legal risk. Regulators in the EU (DSA, GDPR consent rules, Consumer Rights), the US (FTC "click to cancel" enforcement and negative-option rules), the UK (CMA, DMCC Act) and elsewhere have acted against these patterns. Report findings factually ("the cancel path requires 5 screens and a phone call"). Don't speculate about intent, and don't give legal advice.

Taxonomy based on Harry Brignull's deceptive.design catalogue and the academic literature (Mathur et al., Gray et al.), in our own grouping:

| Pattern | What to look for | Typical severity |
|---|---|---|
| **Sneaking** | Items or add-ons added to cart/plan by default; hidden costs appearing at the last step; drip pricing | 4 |
| **Obstruction / roach motel** | Easy signup, hard cancel (hidden, multi-step, phone-only); data export made hard | 4 |
| **Forced action** | Must invite contacts, enable notifications or create an account before value; mandatory data not needed for the task | 3 |
| **Interface interference** | Visual hierarchy steering users to the business's choice ("Accept all" bright, "Reject" grey link); pre-ticked consent | 3–4 |
| **Confirmshaming** | Decline options that guilt users ("No thanks, I don't like saving money") | 2–3 |
| **Fake urgency / scarcity** | Countdown timers that reset; "only 2 left" that never changes; fake "X people viewing" | 3 |
| **Fake social proof** | Unverifiable testimonials, invented user counts, stock-photo "customers" | 3 |
| **Nagging** | Repeated prompts (upgrade, rate us, enable notifications) with no "don't ask again" | 2 |
| **Disguised ads / bait-and-switch** | Ads styled as content; a button that does something different from its label | 3–4 |
| **Trick wording** | Double negatives in opt-outs; ambiguous checkbox wording | 3 |
| **Privacy zuckering** | Defaults that share more data than needed; buried privacy settings; unclear AI training use of user data | 3–4 |
| **Subscription traps** | Free trial auto-converts with no reminder; unclear renewal date/price | 4 |

## Mobile-app variants
- Paywall close button delayed, tiny or low-contrast; "Continue" buttons that start a trial
- Trial terms in small print below the fold of a paywall; yearly price shown as a monthly figure without saying it's billed yearly
- Permission or notification prompts disguised as app features ("Tap OK to continue")
- Rating prompts that gate features, or ask only happy users through a pre-screen to inflate ratings
- Cancellation only possible through a support chat or email when the platform's subscription settings would allow it

## AI-era variants
- **Default opt-in to model training** on customer content, with the opt-out buried in settings
- **AI upsell nagging:** "Try AI" prompts on every screen, or AI buttons that open a paywall without saying so
- **Anthropomorphic pressure:** assistants that guilt or flatter users into actions ("I'd be sad if you left")
- **Hidden AI involvement:** AI-written replies sent in a human's name, or AI "agents" presented as human support staff
- **Credit burn traps:** actions that silently consume paid credits or trigger overage charges

## SaaS hotspots
Pricing page and checkout · trial-to-paid conversion · seat additions · plan downgrade and cancellation · notification/email preferences · cookie consent · data export · AI features that use customer data · "contact sales" walls for basic pricing.

## Healthy alternatives to recommend
- Show full price, renewal date and cancellation path before payment.
- Cancellation as easy as signup; offer pause or downgrade options honestly (not as obstacles).
- Equal visual weight for accept/reject in consent.
- Trial reminder before charging.
- Real, attributable social proof.

## Guard
Persuasive design isn't automatically dark: highlighting a recommended plan, honest scarcity (real seat limits), and default-on features that benefit users are fine when transparent and easy to change.
