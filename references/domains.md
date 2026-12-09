# Domain packs

Extra checks for domains where UX errors cost money, health or legal standing. Load the relevant section only. These sections are good places for new contributors to add depth (see CONTRIBUTING.md).

## Fintech and finance operations
- **Money clarity:** amounts always show currency; signs and colours for debit/credit are consistent; totals, fees, FX rates and timing ("arrives in 1–2 business days") shown *before* confirmation.
- **Irreversible actions:** payments, transfers and payouts use a review step with all key details (amount, recipient, account ending, date). Not a generic "Are you sure?".
- **Status vocabulary** for transactions (pending, processing, posted, failed, reversed) is clear and explained.
- **Reconciliation workflows:** matching suggestions with confidence, bulk accept, exceptions queue.
- **Approvals:** who approves, policy reason visible, approval chain status, mobile approval.
- **Audit trail:** every change attributable (who, when, before/after).
- **Security:** step-up authentication for sensitive actions, explained calmly; session timeouts that warn and preserve work.
- **Test vs. live mode** unmistakable.
- **Number formatting:** tabular figures, consistent decimals, negative numbers unambiguous (not just red).
- **Regulatory copy:** required disclosures present but readable (verify with compliance; don't give legal advice).

## Healthtech
- **Safety first:** medication names, doses, units and times displayed unambiguously (avoid trailing zeros like "5.0 mg", which can be misread as "50 mg"; avoid unclear abbreviations).
- **Critical values and alerts:** stand out without alarm fatigue; clear next action.
- **Patient-facing language:** plain language, non-alarming, culturally sensitive; avoid jargon or explain it.
- **Privacy:** what's shared with whom (doctor, family, insurer) clearly stated; sensitive data hidden on shared screens/notifications.
- **Accessibility weight:** older users, low vision, low health literacy, high stress — larger defaults, simple flows.
- **Appointments and telehealth:** time zones, reminders, joining instructions, device checks before calls.
- **Data entry** for logs (meals, glucose, weight, symptoms): fast, forgiving, with recent/favourite entries and units clear.
- **Clinical claims:** no overpromising; disclaimers where AI gives health information, with an escalation path to a human professional.
- **Reminders and adherence** (medication, measurements, appointments): reliable, snoozable, actionable from the notification ("Taken", "Snooze 15 min"), with missed-dose guidance that defers to the clinician's instructions; no guilt-based copy.
- **Wearable and device data:** source and time of each reading shown; manual corrections possible; sync status visible.

## E-commerce
The full checklist (listing, search, product page, cart, checkout, post-purchase) lives in `platforms/websites.md` §5. Domain-specific additions:
- Fashion/apparel: fit and size guidance, model measurements, returns friction
- Electronics/robotics/components: compatibility checks ("works with…"), specs in comparable tables, datasheets downloadable, stock and lead times
- Groceries/quick commerce: substitutions policy, delivery slots, minimum order clarity
- Cash-on-delivery markets (e.g. South Asia, MENA): COD availability and fees shown early, mobile-wallet payments (bKash-style) and phone-based checkout

## Edtech
- Progress and motivation without manipulative streak pressure; accessibility for younger/older learners; offline access to content; teacher vs. learner roles.

## Developer tools
- Copyable code with language tabs; clear API keys/secrets handling; environment visibility; error messages with docs links; CLI and dashboard parity.

## HR and people tools
- Sensitive fields (salary, performance, health leave) visible only to the right roles; visibility shown on the field ("Visible to HR and your manager")
- Approval chains for leave and expenses with clear status and delegate/backup approvers
- Employee self-service usable on mobile; plain language for policy content

## Legal and compliance tools
- Version history and clear "current vs. draft" status on documents; redlines readable
- E-signature flows: who signs, in what order, what each party sees; reminders and expiry clear
- Deadlines and obligations surfaced proactively with owners

## Contributing a domain pack
Follow the format above: short bullets, each a checkable cue, with severity guidance where the domain raises stakes. Cite public sources in SOURCES.md.
