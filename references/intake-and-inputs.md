# Intake and inputs

What each kind of input lets you see, what it hides, and how confident findings from it can be.

## Input types

| Input | What you can assess | What you can't (send to designer checklist) | Default confidence |
|---|---|---|---|
| **Screenshots** (PNG/JPG) | Layout, hierarchy, typography, colour, spacing, copy, visible states, information density, approximate contrast | Hover/focus/pressed states, motion, keyboard use, screen-reader output, real performance, what happens after a click, responsive behaviour (unless several widths are given) | High for visual/content findings; Medium for interaction findings inferred from the static image |
| **Screen recording / GIF frames** | Flow, transitions, feedback timing, loading behaviour | Anything off-camera | High for flow findings |
| **Live URL** (fetched as text/HTML) | Real copy, heading structure, link and button labels, form fields and labels, alt text, meta/title, page structure, some ARIA | Visual design (you get text, not pixels), logged-in areas, dynamic states | High for content/structure, Low for visual |
| **Live URL via browser tool** (if the session has one) | Everything a user sees, plus interactions you actually perform | Logged-in areas without credentials; destructive actions (never perform) | High |
| **PDF** (exported designs, decks, specs) | Same as screenshots, often many screens with flow order | Interactivity; exported PDFs may lose real colours/fonts | Medium–High |
| **Figma link** (via a Figma connector, if available) | Frames, components, variants, tokens/variables, text styles, auto-layout, prototype links, sometimes states that never shipped | Real content and real data; whether the build matches the file | High for system/UI findings |
| **Verbal description only** | Flow logic, IA, copy if quoted; visual facts *as described* ("emoji icons on the tiles") | Anything the description doesn't state; exact visuals | Medium for facts the user states explicitly, Low for anything inferred. Say the audit rests on their description |

## Rules

1. **State the input set at the top of the draft** ("8 screenshots at 1440px, logged-in admin view; no mobile, no error states").
2. **Never invent what's off-screen.** If the empty state isn't shown, don't claim it's missing — add "Empty state for S04 not provided — verify it exists and guides the first action" to the checklist.
3. **Mixed inputs are best.** Screenshots for visuals + URL text for copy and structure + Figma for the system. When they disagree (Figma ≠ live), report the gap: design-to-build drift is a finding in itself.
4. **Contrast from screenshots is approximate.** Compression and scaling shift colours. Report suspected failures as "likely below 4.5:1 — verify with a contrast checker", Medium confidence, unless sampled values are clearly far off.
5. **Respect privacy.** If screenshots contain personal or customer data, don't copy it into findings; refer to it generically ("a customer name field").
6. **Logged-in products:** if only marketing pages are reachable, say the product itself wasn't audited.
7. **Never take destructive or financial actions** on a live product while auditing (submitting payments, deleting data, sending messages).

## Which lenses apply to which inputs

Run only the lenses the input can support, and say which ones you skipped.

| Lens | Screenshots / PDF | URL text only | Figma | Description only |
|---|---|---|---|---|
| Usability (task flow) | ✓ | partial (links, forms, steps) | ✓ (with prototype) | partial |
| Visual / UI | ✓ | ✗ | ✓ | ✗ |
| Accessibility | partial (visual checks) | partial (labels, alt, headings) | partial | ✗ |
| Content & microcopy | ✓ | ✓ (best source) | ✓ | if quoted |
| Navigation & IA | ✓ | ✓ | ✓ | ✓ |
| States & edge cases | only states shown | ✗ | ✓ (if variants exist) | ✗ |
| Modern UX | ✓ | partial | ✓ | partial |
| AI-slop — visual signals | ✓ | ✗ | ✓ | ✗ |
| AI-slop — copy & structure signals | ✓ | ✓ | ✓ | partial |

## Fetching live URLs

- With a text fetch tool: request the page and extract headings (H1–H3 order), nav labels, CTA labels, form labels/placeholders, image alt text, error/empty copy if present, and page title. Treat it as a content + structure audit.
- With a browser tool: walk the key task, capture what you see at each step, and record the step number with the finding.
- If a site refuses automated access, ask the user for screenshots instead of working around it.
- **Mock-UI contamination:** marketing pages often embed product mockups whose labels ("New question", "Recent questions") get extracted as if they were the site's own navigation. Before reporting a nav or CTA finding from extracted text, check that the label belongs to the real page chrome, not to an illustration of the product.
- **Redirects:** if the URL redirects to another domain or brand, note it in the inputs line. A rebrand or acquisition changes what users expect to see.

## Figma

- Use the connector's design-context / metadata / screenshot tools for the frames in scope.
- Extra things Figma lets you audit: detached instances, one-off colours and text styles not tied to tokens, inconsistent spacing values, missing variants (disabled, error, loading), components without states, naming chaos. These go under the UI lens → *design-system health*.
- Don't audit every frame in a big file. Ask which pages/flows are in scope, or pick the frames that match the key tasks.

## Evidence boosters (optional inputs that make severity real)

An expert review guesses at *frequency*. If the user can share any of these, ask for them; they turn opinions into priorities:
- **Analytics:** funnel drop-off per step, feature adoption, time on task, rage clicks
- **Support tickets / sales call notes:** recurring complaints by topic
- **Session recordings or usability test notes**
- **App store / G2 / Capterra reviews** (public, so you can fetch them when relevant): recurring praise and complaints are strong evidence for both findings and strengths
- **Previous audits:** what was fixed, what's still open (recurring issues = UX debt)

When a finding is backed by such data, say so in its evidence ("matches 14% drop-off at this step in the funnel shared") and set confidence to High.

## Gated products

For logged-in products, ask for a demo/test account or screenshots of the logged-in areas. Never ask for someone's real credentials in chat. Audit only what you were given access to.

## Mobile app inputs

- Note the **device, OS and version** in each screenshot (iPhone 15 / iOS 26, Pixel / Android 16…), plus light or dark mode and text size. Platform conventions and layout checks depend on them.
- Ask for **screen recordings** when gestures, transitions, onboarding or permission flows matter; static screenshots can't show them.
- If only one platform is provided for a cross-platform app, say the other platform wasn't audited.
- Store listing (screenshots, description, reviews) can be fetched as extra evidence.

## Minimum viable input

For a meaningful audit: the main screen(s) of each key task, at the primary breakpoint. Ideal extras: one empty state, one error state, one loading state, and one secondary breakpoint (mobile for web products).
