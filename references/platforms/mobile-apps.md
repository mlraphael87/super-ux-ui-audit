# Platform pack: mobile apps

Use this for native and cross-platform apps on iOS and Android, phones first and tablets and foldables where relevant. Mobile audits differ from web in four ways: **touch and thumbs, platform conventions, interruptions (permissions, notifications, connectivity), and the store around the app**.

## Contents
1. Platform conventions (iOS / Android, 2025–2026 design systems)
2. Navigation and structure
3. Touch, gestures and reach
4. Layout: safe areas, edge-to-edge, small screens, large screens
5. Typography, Dynamic Type and dark mode
6. Onboarding and sign-in
7. Permissions
8. Notifications
9. Forms and input on mobile
10. Feedback, loading, offline and performance
11. Subscriptions, paywalls and in-app purchases
12. Account, privacy and data controls
13. System integration (widgets, live updates, shortcuts, share, haptics)
14. Mobile accessibility
15. Store presence and ratings
16. Mobile audit question bank

---

## 1. Platform conventions

Users carry expectations from the operating system (Jakob's law applies doubly on mobile). Cross-platform apps that look identical on both platforms often feel "off" on one of them. Check that platform-specific conventions are respected where it matters: back navigation, system sheets, date pickers, share sheets, typography, switches.

**iOS (iOS 26, "Liquid Glass" design, 2025):** navigation bars, toolbars and tab bars float as translucent glass above content, and tab bars can shrink while scrolling. Audit cues:
- Legibility of text and icons on glass controls over busy or colourful content (contrast can drop; check worst-case backgrounds and the system's reduced-transparency setting)
- Custom bars that fight the system look, or apps still showing pre-2025 chrome next to updated system screens (feels dated)
- Content and important actions not hidden under floating bars when scrolled to the end
- Standard swipe-back from the left edge works and isn't hijacked by custom gestures

**Android (Android 15–16, Material 3 / Material 3 Expressive, 2025):** apps targeting recent Android versions are drawn **edge-to-edge** behind the status and navigation bars, and **predictive back** shows a preview of where Back goes. Audit cues:
- Content, buttons or FABs colliding with system bars or the gesture area (insets not handled)
- Back behaving unexpectedly (closing the app from a sub-screen, losing form input without warning)
- Material components used inconsistently with custom ones; dynamic colour clashing with brand colours

**Guard:** a strong, consistent brand system can depart from platform styling. The finding is only where it breaks expected *behaviour* (back, gestures, system controls) or legibility.

## 2. Navigation and structure
- Bottom tab bar (iOS) / navigation bar (Android) with **3–5** top-level destinations, labelled with icons *and* text; the current tab clearly indicated
- Hamburger/drawer only for secondary destinations; primary areas shouldn't hide in it
- Each tab keeps its own navigation stack and scroll position when switching
- Back/up always predictable; no dead ends; modals closable with a clear "Cancel/Close"
- Deep links (from notifications, emails, web) open the right screen *with* a sensible back path, not a lone screen with no way home
- Search where content is large; recent searches
- Settings findable but not occupying a main tab unless the app is a utility

## 3. Touch, gestures and reach
- Touch targets ≥ **44×44 pt (iOS)** / **48×48 dp (Android)**, with spacing between adjacent targets
- Primary actions in the **thumb zone** (lower-middle of the screen); destructive actions away from frequent ones
- Gestures (swipe to delete/archive, long-press, pull-to-refresh) always have a visible alternative; destructive swipes offer undo
- No conflicts with system gestures (edge swipes, home indicator area)
- Drag-and-drop has a non-drag alternative (also WCAG 2.5.7)
- Forgiving interactions: accidental taps on ads or adjacent links are a classic mobile complaint

## 4. Layout: safe areas, edge-to-edge, small and large screens
- Content respects safe areas (notch, Dynamic Island, rounded corners, home indicator, Android system bars)
- Works on the **smallest supported phone** (e.g. iPhone SE size) and with large text; buttons don't fall off-screen; keyboard doesn't cover the active field or the submit button
- Landscape: supported where it helps (video, charts) or deliberately locked; no broken layouts
- **Tablets and foldables:** adaptive layouts (list-detail, navigation rail) rather than stretched phone UI; Android increasingly expects apps to resize and rotate properly on large screens
- One-handed use on large phones: important controls not only at the top

## 5. Typography, Dynamic Type and dark mode
- Respects the system text size (Dynamic Type / font scale); layouts reflow instead of truncating or overlapping at large sizes. Test the largest accessibility sizes for key screens
- Body text comfortable (~17pt iOS default body; ~16sp Android)
- Dark mode supported and designed (not inverted); brand colours adjusted for dark backgrounds; images and illustrations work in both
- Scripts with tall glyphs (Arabic, Thai, Indic scripts) have enough line height

## 6. Onboarding and sign-in
- Value first: users see what the app does (or can try it) before account creation where possible
- Onboarding carousels short (≤ 3 screens), skippable, and not repeating store screenshots; better: interactive first task
- Sign-in options suited to the audience: platform sign-in (Apple, Google), passkeys, email magic links/OTP; avoid password-only. Check current platform rules on login options
- One-time codes autofill from SMS/email; no forced app switching to copy codes
- Account creation asks for the minimum; profile completion later
- Returning users land where they left off

## 7. Permissions
The OS prompt can often be shown only once (iOS especially), so a declined prompt is expensive to recover. Check:
- **Timing:** ask in context, when the user starts the feature that needs it (camera when scanning, location when finding nearby), not in a burst on first launch
- **Priming:** a pre-permission screen in the app's own UI explaining the benefit in one sentence, with "Not now" as an option, before the system dialog
- **Purpose strings:** the system dialog's explanation text is specific ("to scan receipts" not "to improve your experience")
- **Least privilege:** approximate location if precise isn't needed; "only while using"; limited photo access respected
- **Recovery:** if denied, the feature explains what's missing and links to Settings, and the rest of the app still works
- **No forced permissions** unrelated to core use (contacts, tracking) as a gate to continue

## 8. Notifications
- Opt-in requested after the user has seen value, with a primer explaining what they'll get and how often
- Notification types are useful, timely and personal; marketing pushes separable from transactional ones
- In-app preferences per category; respects quiet hours and the OS's notification summaries/channels
- Every notification deep-links to the right content and state
- Badges meaningful and clearable
- Frequency: no daily "we miss you" nagging (a fast path to uninstalls and disabled notifications)
- Live progress (delivery, rides, timers) uses the platform's live-update surfaces where available

## 9. Forms and input on mobile
- Right keyboard per field (email, numeric, phone, URL), correct autocapitalisation/autocorrect settings
- Autofill: passwords, addresses, one-time codes, payment
- Inputs large enough; labels visible; errors next to fields; keyboard "Next/Done" moves logically
- Pickers appropriate (native date/time pickers; segmented controls for few options)
- Long forms split into steps with progress; drafts saved if the app is backgrounded
- Camera/scan options where typing is painful (cards, documents, QR)

## 10. Feedback, loading, offline and performance
- Immediate touch feedback (pressed states, ripple, haptics where meaningful)
- Skeletons for content loading; pull-to-refresh where users expect fresh data; no full-screen blocking spinners
- **Offline and poor network:** clear offline indicator, cached content readable, actions queued and synced, conflicts handled, no silent data loss. Test mentally: lift, metro, rural 3G
- Cold start fast; splash screen brief (not a branding animation that delays use)
- Battery, data and storage: large downloads warned on mobile data; offline downloads manageable
- App updates: forced-update screens explain why and link straight to the store

## 11. Subscriptions, paywalls and in-app purchases
- Paywall shows plan options, price per period, trial length and **when and how much** the user will be charged; close/skip button visible (not hidden or delayed)
- Trial reminders before charging; cancellation explained (and where it happens: the store's subscription settings)
- **Restore purchases** available; family sharing/promo codes where relevant
- Paywall timing: after value is demonstrated, not before the user has seen anything (unless the model is explicitly paid-upfront)
- Free vs. paid features clear in the UI (locks/badges) without nagging on every screen
- Store rules on subscription disclosures are strict; misleading paywalls are both a dark pattern and a rejection/legal risk (see `dark-patterns.md`)

## 12. Account, privacy and data controls
- **In-app account deletion** available when the app offers account creation (both major app stores require it), findable in settings and clearly explained
- Privacy choices (tracking, analytics, personalisation, AI training) understandable and changeable
- Sensitive content hidden in app-switcher previews and lock-screen notifications where appropriate (finance, health)
- Biometric lock option for sensitive apps; session handling sensible
- Data export where users would expect it

## 13. System integration (modern mobile UX)
- **Widgets** for glanceable info or quick actions (balance, next appointment, progress)
- **Live updates / live activities** for time-sensitive progress
- **Shortcuts and assistant actions** (App Intents / app actions), so frequent tasks can run from search, voice or AI assistants: an "agent readiness" cue for mobile
- Share sheet in and out; open-in for files; universal/app links
- **Haptics** used to confirm meaningful moments (success, error, threshold), not on every tap
- Home-screen quick actions (long-press icon) for top tasks

These are usually "Consider" opportunities unless competitors in the category all offer them.

## 14. Mobile accessibility
- VoiceOver/TalkBack: every control has a meaningful label (icon buttons especially); logical focus order; custom components expose roles and states
- Dynamic Type/font scaling supported (see §5); no text in images
- Colour contrast as on web (4.5:1 text, 3:1 UI); don't rely on colour alone
- Reduce Motion and Reduce Transparency respected (important with glass-style UIs)
- Touch target sizes (see §3); support for switch control/keyboard on tablets
- Captions for video; haptic/visual alternatives for sound cues
- Time limits adjustable; no gestures requiring precise multi-finger movements without alternatives

Mark screen-reader behaviour as **needs verification** unless the user provides recordings or test notes.

## 15. Store presence and ratings
- Store screenshots show the real app and lead with the core value (they're the app's landing page — apply `websites.md` §1 thinking)
- Ratings prompt uses the system's native review prompt, shown after a success moment and not after errors or on first launch; no "rate 5 stars to unlock" (against store rules)
- Recurring complaints in public reviews are strong evidence for findings (fetch them when relevant; cite patterns, not individual users)
- Release notes informative, not "bug fixes and improvements" forever

## 16. Mobile audit question bank

1. Can a new user experience the app's core value within the first minute, before creating an account where possible?
2. Are top-level destinations 3–5, labelled, and in a bottom bar?
3. Is every primary action reachable with one thumb, and every touch target big enough?
4. Does Back (gesture and button) always go where users expect, without losing input?
5. Is every gesture paired with a visible alternative, and every destructive gesture undoable?
6. Are permissions asked in context, primed, specific, and recoverable when denied?
7. Are notifications opted into after value, controllable by category, and deep-linked?
8. Does the app work, or fail gracefully, offline and on poor networks?
9. Does layout survive the smallest phone, the largest text size, dark mode and RTL?
10. Is content clear of notches, system bars and floating glass bars?
11. Is the paywall honest about price, trial and cancellation, with a visible close and restore?
12. Can users delete their account and control privacy and AI-data settings in the app?
13. Do VoiceOver/TalkBack users hear meaningful labels for every control (verify)?
14. Would a widget, live update or shortcut save users from opening the app for a frequent task?
15. Do store screenshots and reviews match what the app actually delivers?
