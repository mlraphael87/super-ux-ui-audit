# Modern UX patterns: dated pattern → better pattern

Most heuristic sets were written before today's best products existed. This lens asks a different question from "does it break a rule?": **is there now a simpler, faster or more direct way to do this?**

Every recommendation here must pass the **"better here?" test**. Write down why the modern pattern is better *for these users and this task*. Modern isn't automatically better: hidden gestures, over-minimal UIs and AI everywhere have real costs (discoverability, trust, learnability). If the dated pattern is fine in context, leave it.

Log these as `lens: Modern UX`. They're usually severity 1–2 unless the dated pattern causes a real problem, or severity 0 ("Consider") when it's an opportunity rather than a defect.

---

## Actions and menus

| Dated pattern | Modern alternative | Better when… | Keep the old one when… |
|---|---|---|---|
| Three-dot (kebab) menu hiding the 1–2 most common row actions | Inline actions (visible, or on row hover with a keyboard-accessible fallback) for frequent actions; menu only for rare ones | An action is used on most visits (approve, assign, open) | Actions are rare, destructive or numerous; mobile with no hover |
| Right-click-only actions | Visible affordance + context menu as an accelerator | Any action users need to discover | – |
| Separate "Edit" mode / edit page for small changes | Inline editing (click the value to edit, autosave) | Single-field edits on lists and details | Changes need review/approval or affect many fields at once |
| Modal form for creating simple items | Inline create row / quick-add with smart parsing ("Lunch with Sam tomorrow 1pm") | High-frequency creation (tasks, issues, entries) | Creation needs many required fields or validation steps |
| Confirmation dialog for reversible deletes | Immediate action + undo toast (5–10s) | The action is reversible | Truly irreversible actions (payments, permanent deletion) — confirm with specifics |
| "Save" button for settings and documents | Autosave + visible "Saved" state + version history | Settings, docs, drafts | Multi-field changes that must apply atomically (pricing rules), or legal submissions |
| Bulk action only via "select all + dropdown" | Floating bulk action bar on selection, showing count and scope | Lists where users process many items | – |
| Drag-only reordering | Drag + keyboard/menu alternative ("Move to…") | Always (also WCAG 2.5.7) | – |

## Navigation and finding

| Dated pattern | Modern alternative | Better when… | Keep when… |
|---|---|---|---|
| Deep nested menus to reach features | Command palette (⌘K / Ctrl+K) with actions *and* objects, plus recent items | Power users, many features, keyboard-heavy tools | Consumer/occasional-use products (palette as extra, never the only route) |
| Search that only matches exact titles | Typo-tolerant search across objects, with filters inline and results showing location/context | Content-heavy products | Tiny datasets |
| Complex filter panels with many dropdowns | Filter chips + natural-language filter ("unpaid invoices over $5k this quarter") that converts to visible, editable chips | Many filter dimensions | Few filters — simple chips suffice |
| Static dashboards showing everything | "Needs attention" / inbox view that surfaces items requiring action; dashboards that link each metric to the list behind it | Operational tools | Pure monitoring (wallboards) |
| Pagination for browsing feeds | Infinite/virtualised scroll with position memory | Browsing, timelines | Tables users need to reference or share ("page 3"), footers that must be reachable |
| Breadcrumb-only orientation in deep apps | Persistent context header (current workspace/object) + recent items | Multi-tenant SaaS | – |

| Full page navigation to glance at a referenced object | Peek previews: hover/focus cards or a side panel showing key facts, with "open" for the full page | Lists and documents full of references (customers, issues, people) | Touch-first products (use tap-to-preview instead) |
| One-pane views forcing back-and-forth between list and detail | Split view / resizable list + detail panes, with keyboard up/down to move through items | Triage, inbox, review and approval work | Narrow screens (collapse to stacked views) |
| Activity feeds listing everything that happened | Triage queue: incoming items needing a decision, with accept / snooze / decline / assign actions, separate from the history log | Ops, support, issue tracking | Low-volume products |

## Input and data entry

| Dated pattern | Modern alternative | Better when… |
|---|---|---|
| Long forms asking for data the system could know | Prefill from context (domain → company info, previous entries, connected integrations) with an editable review step | Onboarding, repeated records |
| Manual data entry from documents | Upload/paste → extract → user reviews highlighted fields | Invoices, receipts, IDs, contracts |
| Date pickers only | Typed natural dates ("next Fri", "in 2 weeks") + picker | Scheduling-heavy products |
| Choose-a-template galleries with 40 equal options | Recommended start + "describe what you need" generation + small curated set | Creation tools |
| Password-only sign in | Passkeys, magic links, SSO (with password fallback) | Most products |
| Formatting toolbars and insert menus in editors | Slash commands ("/" to insert blocks, mentions, AI actions) + markdown shortcuts, toolbar kept for discoverability | Docs, notes, comments, rich editors |
| Typing the same values repeatedly | Recent values, favourites and "same as last time" suggestions in selects and fields | Data entry, logging, expenses |
| Multi-page wizards for simple setup | Progressive setup checklist users can complete in any order, embedded in the product | Onboarding where steps are independent |

## Feedback and collaboration

| Dated pattern | Modern alternative | Better when… |
|---|---|---|
| Full-page reload after actions | Optimistic UI (update instantly, reconcile in background, show if it fails) | Frequent low-risk actions |
| Email-only notifications | In-app inbox with actionable items + digest emails + user-controlled channels | Collaborative products |
| "Refresh to see changes" | Live presence and real-time updates (who's viewing/editing) | Shared objects |
| Comment threads detached from content | Inline comments anchored to the exact element/text | Docs, designs, specs |
| Spinners | Skeletons, streaming/progressive rendering, background jobs with notification | Any wait > 1s |

## Personalisation and defaults

| Dated pattern | Modern alternative | Better when… |
|---|---|---|
| Same home screen for every role | Role-aware home (an approver sees approvals, an admin sees setup gaps) | Multi-role SaaS |
| Settings users must hunt for | Contextual settings where the behaviour happens ("Don't show this again", "Change default") | Frequently adjusted behaviour |
| One-size empty states | Empty states with templates, sample data or import that match the user's stated goal | Activation |

## Websites and marketing pages

| Dated pattern | Modern alternative | Better when… | Keep when… |
|---|---|---|---|
| Static screenshots of the product | Interactive, clickable demos or short real-product loops | Visitors need to "feel" the product before signup | Simple products a screenshot explains fully |
| "Contact us for pricing" on every plan | Transparent pricing + calculator, with sales only for enterprise | Self-serve buyers | Truly custom enterprise deals |
| Long "Book a demo" forms | Instant scheduling (pick a slot right after a few fields) + an on-demand video demo | B2B sales sites | Highly qualified sales processes that must screen first |
| Generic site search | Search over docs and help that answers in plain language, citing source pages | Large docs and support sites | Small sites (a good nav is enough) |
| Newsletter pop-up on arrival | Inline, contextual signup after the visitor gets value (end of an article) | Content sites | – |
| Image carousels in the hero | One clear message + visual; secondary messages as sections | Almost always | – |

## Mobile apps

| Dated pattern | Modern alternative | Better when… | Keep when… |
|---|---|---|---|
| Full-screen modal for quick choices or details | Bottom sheets (resizable, dismissible by swipe) that keep context visible | Filters, quick actions, previews | Long multi-step tasks (use a full screen) |
| Hamburger drawer for main sections | Bottom tab bar with 3–5 labelled destinations | Most apps with several primary areas | Apps with one main screen plus rare settings |
| Typing codes from SMS/email | One-time-code autofill, passkeys, platform sign-in | Any sign-in or verification | – |
| Opening the app to check one number or status | Home-screen widgets, live updates on the lock screen | Delivery, finance, health, progress tracking | Low-frequency apps |
| Separate "Edit" screens for list items | Swipe actions with undo + context menus (long-press) with previews | Email-like lists, tasks, transactions | Destructive actions without undo |
| Manual data entry | Camera scan (receipts, cards, documents, barcodes) + review step | Expenses, logging, onboarding KYC | Data that's faster to type than to scan |

## Anti-patterns of "modernisation" (flag these too)

- **Hover-only actions** with no keyboard or touch route
- **Icon-only toolbars** made "clean" by removing labels users needed
- **Gesture-only features** with no visible hint
- **Chat as the only interface** for structured tasks better done with direct manipulation
- **Over-animation** that slows expert workflows
- **Hiding navigation** for minimalism, hurting findability
- **AI buttons bolted onto every field** (see `ai-ux.md`)

## How to write a modern-UX finding

> **F14 · Approvers open a menu for the action they take on most rows — Minor (2) · Next**
> **Where:** S05 Expense approvals list, row actions (three-dot menu)
> **Evidence:** Approve and Reject, the main actions on this screen, are inside the kebab menu along with "View receipt" and "Export".
> **Impact:** Approvers handling 30+ expenses do 3 clicks per row instead of 1; slower approval cycles.
> **Recommendation:** Show Approve / Reject inline on each row (icon + label on hover, always visible on focus), add a floating bulk bar for multi-select approval, keep rare actions in the menu.
> **Why better here:** High-frequency, low-risk, reversible action; users are repeat experts.
