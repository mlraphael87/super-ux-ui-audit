# Platform pack: SaaS and web apps

Use this for logged-in products: B2B SaaS, internal tools, admin panels, dashboards, productivity and collaboration apps. It adds the checks the general lenses don't cover, organised along the **SaaS lifecycle**. In SaaS, the money is in activation and retention, so findings that block either of them get boosted severity.

## Contents
1. Signup and first run
2. Onboarding and activation
3. Home and dashboards
4. Lists, tables and data-heavy views
5. Detail views and editing
6. Search, filters and views
7. Creation flows and templates
8. Collaboration, sharing and permissions
9. Notifications and inbox
10. Settings, admin and integrations
11. Plans, billing, limits and upgrades
12. Help, support and changelog
13. Power-user efficiency
14. Trust, security and reliability signals
15. Multi-tenant, roles and context
16. SaaS audit question bank

---

## 1. Signup and first run
- Steps between "Sign up" and seeing the product. Each extra screen (company size, role, "how did you hear about us") must earn its place — move survey questions after first value or make them skippable.
- **Guard:** onboarding questions are good when the answer visibly changes what the user gets next (a use-case question that preloads a matching starter workspace). They're friction when the answers only feed sales/marketing. Ask "what does the user get for answering?"
- Starting point is neither a blank canvas nor an overwhelming fully-populated template: a small, tailored starter the user can understand in one look and delete easily.
- SSO options matching the audience (Google/Microsoft for B2B; SAML mention for enterprise).
- Email verification blocking access before any value (allow limited use while unverified).
- Workspace creation: name prefilled from email domain; invite step skippable.
- Clear what happens next and how long setup takes.

## 2. Onboarding and activation
- Is the **activation moment** (first real value: first invoice sent, first dashboard connected, first teammate collaborating) obvious, and is the shortest path to it designed?
- Setup checklist persistent, progress visible, items completable in any order, dismissible once done (Zeigarnik, goal gradient).
- Onboarding teaches *by doing* in the real product — not a 7-step tooltip tour pointing at chrome. Tour red flags: starts automatically before the user has seen anything, can't be skipped or resumed, explains obvious UI ("This is the sidebar"), blocks interaction, reappears after dismissal.
- Contextual education beats upfront tours: tips appear the first time a feature is relevant, once.
- Sample data/templates so value is visible before integrations are connected.
- Role-specific paths (admin sets up; member just joins and works).
- **Switching from a competitor:** import/migration path visible early (CSV templates, direct importers, field mapping with preview, error report, "what didn't import"). For many B2B buyers, migration effort is the biggest adoption barrier.
- Integrations needed for value: connect flow clear, permissions explained, failure handled.
- Invited users get a different first run from creators (context: who invited them, to what).

## 3. Home and dashboards
- Home answers "what should I do now?" — tasks needing attention first, metrics second.
- Each metric is tied to a decision: does it have a comparison (vs. last period, vs. target), and a link to the underlying list?
- Chart choice fits the question (trend → line; comparison → bar; part-to-whole with few parts → stacked bar; avoid pies with many slices and 3D charts).
- Time range and filters visible and applied consistently to all widgets (or clearly scoped).
- Empty dashboard for new accounts designed (not a grid of zeros).
- Customisation (if any) doesn't push the default to be weak.
- Numbers formatted for scanning (abbreviations with exact values on hover, consistent decimals).

## 4. Lists, tables and data-heavy views
- Column order by importance; identity column first and frozen on horizontal scroll.
- Status columns: clear, non-overlapping states; colour + text.
- Sort, filter, search and column visibility where users handle more than a screenful.
- Row click target clear (whole row vs. name link); row actions per `modern-ux-patterns.md`.
- Bulk select: scope explicit ("12 selected · Select all 3,240 matching").
- Pagination/virtualisation with total count; position preserved when returning from a detail view.
- Density options for expert users; sticky headers.
- Numeric columns right-aligned, tabular figures; units in header not every cell.
- Export (CSV) available where users need to report elsewhere; import with mapping preview and error report.
- **Whitespace has a cost at scale.** Generous row padding that looks calm with 5 demo rows becomes scrolling fatigue at 500. Check how many rows fit above the fold at the primary breakpoint; offer compact density for working views.
- Expandable rows or a side panel for secondary detail, instead of adding more columns.
- Horizontal scroll: frozen identity column and visible scroll affordance; no important column hidden off-screen by default.
- Inline cell editing for quick fixes, with clear editable affordance and per-cell save/error feedback.
- Column headers say units and are not truncated; long headers wrap or abbreviate with a tooltip.
- Totals/aggregates row where users sum or compare (finance, inventory).

## 5. Detail views and editing
- Key facts and status at the top; primary action obvious.
- Related objects linked (customer ↔ invoices ↔ payments).
- Activity/history log for audit-critical objects (who changed what, when).
- Editing: inline for single fields; clear save model (autosave vs. explicit) and unsaved-change protection.
- Side panel (drawer) vs. full page used consistently; drawer preserves list context.

## 6. Search, filters and views
- Global search across object types, with type labels and recent items.
- Filters visible as chips when applied; easy clear all; filter state in URL (shareable).
- Saved views / smart views for repeated queries; team-shared views.
- Zero-results state helps (shows the query, suggests broadening).

### Reports and exports
- Scheduled/recurring reports and email digests for people who don't log in daily (execs, clients)
- Export respects current filters and columns, and says so
- Large exports run in the background with notification, not a frozen page

## 7. Creation flows and templates
- Fast create for frequent objects (inline, quick-add, keyboard shortcut).
- Templates: few, recommended, previewable; "start from scratch" always available.
- Duplicate/clone for repetitive work.
- Draft state explicit; publishing/sending is a distinct, confirmed step when it notifies others.

## 8. Collaboration, sharing and permissions
- "Who can see this?" answerable from the object itself.
- Share dialog: people + link access + role, with clear role definitions (Viewer/Commenter/Editor/Admin).
- Invites show what the invitee will get access to and cost implications (seat billing).
- Presence/real-time indicators where co-editing happens; conflict handling.
- Mentions and comments notify the right people; resolving is clear.
- Permission-denied states explain how to get access ("Request access from Maria (Owner)").

## 9. Notifications and inbox
- In-app inbox/notification centre with actionable items; mark as done; filter by type.
- Granular preferences (per type, per channel); sensible defaults; easy unsubscribe from email.
- No notification spam on first use; digest options.
- Notifications deep-link to the exact item and state.

## 10. Settings, admin and integrations
- Personal vs. workspace vs. billing settings clearly separated; settings search for large products.
- Dangerous settings (delete workspace, change SSO, rotate keys) visually isolated in a "danger zone" with specific confirmation.
- Integrations: status (connected / error / needs re-auth), last sync time, what data flows where, easy disconnect.
- API keys: create with name/scope, shown once with copy, revoke, last-used date.
- Audit log for admins in B2B.
- Role management: role descriptions, permission matrix readable.

## 11. Plans, billing, limits and upgrades
- Current plan, usage vs. limits and renewal date visible in billing.
- Limits warned *before* being hit (80%/100%), with clear options.
- Upgrade prompts contextual (at the moment of need), showing what the user gets and the price; not blocking unrelated work.
- Pricing transparent inside the product (no "contact sales" for basic info unless enterprise-only).
- Seat changes: proration explained before confirming.
- **Indirect charges:** seats added by *other* people (a member inviting a guest, auto-join by email domain, SCIM provisioning) are visible to the billing owner, with notification and a setting to require approval. Users report large surprise bills from exactly this.
- Invoices downloadable; payment method update easy; failed payment flow clear and non-destructive (grace period).
- Downgrade/cancel path findable and honest (see `dark-patterns.md`).
- Trial: days left visible; what happens at the end stated; reminder before charge.

## 12. Help, support and changelog
- Contextual help (inline tips, "learn more" links to the exact doc).
- Support reachable from inside the product, with context passed (page, account) so users don't re-explain.
- Status page link during incidents.
- Changelog / "what's new" that's discoverable but not intrusive; new features introduced in context.

## 13. Power-user efficiency
- Keyboard shortcuts for frequent actions, discoverable (`?` overlay, shown in tooltips/menus).
- Command palette for navigation and actions.
- Bulk edit, multi-select, templates, saved views, recent items, favourites/pins.
- No forced confirmations for low-risk repeated actions (undo instead).
- Performance: perceived speed (optimistic updates, skeletons) — verify live.

### Time, sessions and devices
- Times shown in the viewer's time zone with the zone indicated where collaboration crosses zones; deadlines unambiguous ("due 5 Mar, 17:00 GST")
- Session timeouts warn before expiry, allow extending, and preserve unsaved work (also WCAG 2.2.1)
- Key "on the go" tasks (approve, reply, check status) work on a phone browser even if the full app is desktop-first; links from email/Slack notifications land on a usable mobile view

## 14. Trust, security and reliability signals
- Security-sensitive moments (2FA setup, SSO, payouts, data export) are calm, explicit and reversible where possible.
- Data residency/compliance info findable for B2B buyers (SOC 2, GDPR, HIPAA where relevant).
- Autosave and sync status visible; no fear of losing work.
- System status and incident communication accessible.

## 15. Multi-tenant, roles and context
- Current workspace/org/environment (prod vs. test, live vs. sandbox mode) always visible — critical in finance and dev tools.
- Switching context is easy and clearly confirmed.
- Each role sees a home and nav tailored to their job; features they can't use are hidden or explained, consistently.
- Impersonation/"view as" for admins clearly bannered.

## 16. SaaS audit question bank
Use these to drive the walkthrough. Each "no" is a candidate finding.

1. Can a new user explain what the product does after 10 seconds on the first logged-in screen?
2. Is the shortest path to first value ≤ 3 meaningful steps after signup?
3. Does every empty state lead to the first useful action?
4. Can a returning user see what changed and what needs them, without searching?
5. Can the most frequent task be done in one or two interactions from home?
6. Is every list's status vocabulary clear, consistent and visible without opening items?
7. Can users undo the last action on any non-financial object?
8. Is it always clear which workspace/account/environment you're acting in?
9. Can users find out who can see a given object?
10. Are limits and costs visible before users hit them?
11. Can an admin understand and fix an integration error without contacting support?
12. Is there a keyboard-first path for daily power users?
13. Does every AI feature show its sources/context and allow editing and undo?
14. Would the product still look and work right with real, messy customer data?
15. Can a user cancel or downgrade as easily as they upgraded?
