# Navigation and information architecture

## Questions every audit answers

1. **Where am I?** Page title, active nav item, breadcrumb or back path, workspace/account context (critical in multi-tenant SaaS: "which org am I acting in?").
2. **Where can I go?** Nav labels describe destinations in users' words, grouped by user goals rather than by internal team or data model.
3. **How do I get back / undo?** Predictable back behaviour, deep links that survive refresh, filters preserved in the URL.
4. **What's here?** The page's purpose is clear within ~5 seconds.

## Look for

- **Org-chart navigation:** sections mirror company departments or database tables ("Entities", "Objects", "Records") instead of tasks.
- **Label ambiguity:** "Manage", "Tools", "Resources", "More" hide what's inside; two labels that could mean the same thing ("Reports" vs. "Analytics").
- **Too many top-level items** (Hick's law) or too-deep nesting (more than 3 levels without search).
- **Hidden primary features** behind menus, settings, or hover-only reveals.
- **Inconsistent nav models:** sidebar on some screens, top nav on others; nav items reorder.
- **Settings sprawl:** user settings, workspace settings, billing and integrations mixed; no search inside settings.
- **Dead ends:** pages with no next action, related links or way back.
- **Search:** missing in content-heavy products; no scoping; no recent/suggested items; results don't show *where* the item lives.
- **Cross-linking:** related objects not linked (an invoice not linking to its customer).
- **Context switching:** users must leave the page (new tab, other module) to finish a task that could happen inline.

- **Sidebar behaviour:** collapsed state remembered; collapsed icons have tooltips; active item visible even when collapsed; nested sections don't scroll the active item out of view.
- **Tab overflow:** more tabs than fit get a "More" menu or scroll affordance, not silently clipped tabs.
- **Breadcrumbs in deep hierarchies** truncate in the middle (keep root and current), and every crumb is a link.
- **Page titles / browser tab titles** name the object ("INV-1042 · Northwind — Ledgerly"), so users with many tabs can find their place.

## SaaS-specific IA patterns

- Workspace/org switcher visible, with current org obvious, when users belong to several orgs.
- Global create ("+ New") available where users expect it.
- Command palette (⌘K) for power users in complex apps — see `modern-ux-patterns.md`.
- Clear separation of *doing* (work areas) vs. *configuring* (settings, admin).
- Notifications/inbox centralise items needing action.

## Methods you can suggest (as next steps, not as audit claims)

- Card sorting to validate groupings; tree testing to validate findability; analytics on search queries and nav clicks.

## False-positive guards

- Long sidebars can be fine if grouped and collapsible, and if users are experts.
- Hamburger menus on desktop are a finding; on mobile with few items, bottom tabs are usually better, but a hamburger isn't automatically wrong.
