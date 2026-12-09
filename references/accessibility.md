# Accessibility

Target: **WCAG 2.2 Level AA**, the level most laws and procurement rules point to (e.g. the European Accessibility Act, the ADA in US case law, Section 508). A visual audit cannot certify conformance. Say so in the draft, and recommend an automated scan (axe, Lighthouse, WAVE) plus a manual keyboard and screen-reader pass.

Split findings into what you **observed** and what you **need verified**.

## Checkable from screenshots (with care)

| Check | WCAG | Cue |
|---|---|---|
| Text contrast ≥ 4.5:1 (≥ 3:1 for ≥ 24px regular / ≥ 18.66px bold) | 1.4.3 | Light grey body/secondary text, white text on mid-tone brand colours, text over images |
| Non-text contrast ≥ 3:1 for input borders, icons that convey meaning, focus rings, chart elements | 1.4.11 | Hairline grey input borders on white; pale icon-only buttons |
| Colour not the only way to convey info | 1.4.1 | Red/green status dots without text; links distinguished only by colour in body text; required fields shown only in red |
| Text in images | 1.4.5 | Headlines or data baked into images |
| Target size ≥ 24×24 CSS px (or enough spacing) | 2.5.8 | Tiny icon buttons, close "×", dense row actions |
| Visible labels; label text included in accessible name | 3.3.2, 2.5.3 | Placeholder-only inputs; icon buttons with no label |
| Headings and structure visually clear | 1.3.1 | Bold text used as headings with no hierarchy (verify markup) |
| Error identification in text, near the field | 3.3.1, 3.3.3 | Red border only; generic top-of-form error |
| Consistent navigation and identification | 3.2.3, 3.2.4 | Nav order or icon meaning changes between screens |
| Reflow / zoom (if narrow-width screenshots given) | 1.4.10 | Horizontal scrolling of page content at 320px wide |
| Focus visible (if a focus state is shown) | 2.4.7, 2.4.11 | No focus ring; focus hidden by sticky header/footer |
| Authentication without cognitive tests | 3.3.8 | CAPTCHA puzzles or "type the code from memory" without paste/password manager support |
| Redundant entry | 3.3.7 | Asking for the same info twice in a flow |
| Help in a consistent place | 3.2.6 | Support/help link moves around |
| Dragging alternatives | 2.5.7 | Drag-only reordering, sliders, kanban with no click alternative |
| Motion / flashing | 2.3.x, 2.2.2 | Auto-playing carousels without pause |

## Checkable from a URL's HTML (when you can fetch it)

- `lang` attribute on the page (3.1.1); page `<title>` describes the page (2.4.2)
- Image alt text present and meaningful; decorative images with empty alt (1.1.1)
- Heading order without skipped levels used for styling (1.3.1); one H1
- Form inputs with associated labels (1.3.1, 4.1.2); buttons with accessible names
- Links with descriptive text, not "click here" repeated (2.4.4)
- Skip link to main content (2.4.1)

**Accessibility overlays:** third-party widgets claiming to make a site "compliant" with one script don't fix underlying markup and are widely criticised by disabled users and accessibility experts. If you see one, don't count it as accessibility work; note that the underlying issues still need fixing.

## Needs verification (put on the designer checklist)

- Keyboard: can every action be done without a mouse; logical tab order; no keyboard traps; skip link; modals trap focus correctly and return focus on close.
- Single-key shortcuts (common in power-user SaaS: "A" to approve, "C" to create) can be turned off or remapped, or only work when the relevant element has focus (2.1.4). Otherwise they fire accidentally for speech-input users and clash with screen-reader keys.
- Status messages (toasts, "Saved", inline results counts) are announced to screen readers without moving focus (4.1.3).
- Data tables use real table markup with header cells; complex grids follow a known keyboard pattern.
- Charts have a text alternative or data table for the key insight.
- Screen reader: accessible names for icon buttons, form labels linked, live regions for toasts/errors, table headers, landmark regions, alt text quality.
- Zoom to 200% / text spacing overrides.
- Reduced-motion support.
- Timeouts warn and allow extension (2.2.1).
- Captions/transcripts for video and audio.

For native mobile apps, WCAG principles still apply, but the platform features to check are VoiceOver/TalkBack labels, Dynamic Type / font scaling, Reduce Motion / Reduce Transparency, and 44pt/48dp targets. See `platforms/mobile-apps.md` §14.

## Beyond compliance (inclusive design)

- Plain language for complex or high-stakes content; avoid idioms for global audiences.
- Low-literacy and non-native readers: icons + text, short sentences, examples.
- Cognitive accessibility: one task per screen in complex flows, predictable steps, no time pressure.
- Older users and low-vision users: comfortable default sizes, not just "zoom works".
- Situational impairments: one-handed mobile use, glare, noisy environments.

## Legal context (state facts, never legal advice)

- **EU:** the European Accessibility Act applies to many consumer-facing products and services (including e-commerce, banking and e-books) placed on the EU market since 28 June 2025, generally measured against EN 301 549, which aligns with WCAG AA.
- **US:** web accessibility lawsuits under the ADA are common, especially against e-commerce sites.
- **Elsewhere:** many public sectors require WCAG AA.

So accessibility blockers on purchase, signup or account flows for products sold in these markets get the trust/legal severity boost. Recommend the client confirms obligations with counsel.

## Severity guidance

- Blocks a task for a group of disabled users (keyboard trap, unlabelled primary control, contrast far below on key text) → **4**
- Significant barrier with workaround → **3**
- Minor/partial issue → **2**

Always pair a WCAG reference with the human impact ("screen-reader users hear 'button' with no name for all row actions") — the criterion number alone doesn't motivate anyone.
