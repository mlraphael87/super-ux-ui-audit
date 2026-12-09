# Changelog

All notable changes to Super UX UI Audit. Version 0.1.0 was built in three phases of improvement rounds. Each round made one concrete change (a few tightly related micro-changes are grouped in one round).

## Unreleased

- Added an AI-slop signal to `references/ai-slop-signals.md`: overlapping avatar stack of stock faces next to a round, unsourced user count, with a false-positive guard for real, named customers.

## 0.1.0 — 2026-12-09

### Phase 1 — SaaS and web apps (128 rounds)

**Research**
1. Studied 7 popular open-source UX-audit skills (jezweb, mastepanoski, wondelai, RoleModel, Owl-Listener, riox432, Laith0003) and listed what they cover and miss
2. Researched public writing on AI-generated "slop" UI patterns
3. Researched AI-UX guidance (Microsoft HAX 18 guidelines, PAIR, Shape of AI, Atlassian AI patterns)
4. Researched practitioner SaaS audit write-ups (Eleken, ProductLed, SaaSHero, Netguru, UX Planet)
5. Pulled public copy from Ramp and SIGNLD/Inzata for text-only test audits

**Workflow (SKILL.md)**
6. Five-stage workflow: intake → inventory → lenses → scoring → draft
7. Designer review gate: no client files before the reviewer confirms
8. Quality bar checklist before any draft is shown
9. Lens table: what to load, and when
10. Provisional users when the real users are unknown
11. Stable screen IDs (with state suffixes like S03a)
12. Large input sets: inventory first, then audit flow by flow
13. Lens coverage note in every draft (stops "pet topic" bias)
14. Audit modes: Quick, Standard, Deep
15. Re-audit mode (fixed / partly fixed / still open / regressed)
16. Compare mode (two products or versions)
17. Outreach mini-audit mode for freelancers and agencies
18. Single-screen mode, and writing in the user's language
19. Stage 5 rebuilt around one findings JSON feeding every deliverable
20. Fallback when scripts can't run
21. Description tuned for triggering (teardowns, design QA, re-audits) with a near-miss exclusion (designing new screens)

**Inputs**
22. Input-type table: what screenshots, URLs, PDFs, Figma and descriptions can and can't prove
23. Lens-by-input applicability matrix (from the text-only test)
24. Mock-UI contamination guard for URL text (found in the SIGNLD test)
25. Redirect / rebrand note
26. Evidence boosters: analytics, support tickets, recordings, public reviews
27. Gated products: test accounts, never real credentials
28. Description-only inputs: Medium confidence for stated facts

**Scoring**
29. Severity 0–4 from frequency × impact × persistence
30. Boosters (activation, money, accessibility, trust) and dampers
31. B2B reach: judge by accounts affected, not only users
32. Effort and confidence scales
33. Priority buckets and quick-win rule
34. Lens health scores (1–5) with evidence rules
35. Severity calibration table with SaaS examples
36. Lens → scorecard area mapping
37. "Consider" ideas never lower a score
38. Severity-inflation sanity check

**Finding format**
39. Shared field set for draft, report and sheet
40. Writing rules: user-problem titles, checkable evidence, one recommendation
41. "Locate like a map" rule for exact positions
42. Problem → insight → recommendation chain
43. Systemic findings grouped with all affected screens
44. Strength detection cues and format

**Usability lenses**
45. 12 master heuristics merged from Nielsen, Shneiderman, Norman, Tognazzini, Gerhardt-Powals, Krug and ISO 9241-110
46. "Look for" cues and false-positive guards for each heuristic
47. Cross-screen checks (task steps, terminology map, primary action placement)
48. Duplicate entry points with different labels (from a Notion critique)
49. "Does it earn its attention?" guard for density
50. Keyboard-first guard: right for shortcut-native audiences only

**Laws of UX and cognition**
51. Motor and perception (Fitts, Gestalt, Von Restorff)
52. Memory and cognitive load
53. Decision-making (Hick, defaults, Doherty, peak–end)
54. Simplicity and expectations (Jakob, Tesler, Postel)
55. Motivation, used carefully
56. Change blindness, uniform connectedness, Prägnanz
57. Decoy effect and status-quo bias
58. Auditor biases, including not-the-user bias

**UI / visual**
59. Hierarchy, layout, grid and spacing checks
60. Typography and numeric formatting
61. Colour, semantic colour and dark mode
62. Data-visualisation checks (chart choice, zero baselines, decorative charts)
63. Components (buttons, inputs, tables, cards, modals)
64. Toasts, modals, popovers, elevation, radius logic, optical alignment
65. Iconography and imagery
66. Interactive states and motion
67. Interface inventory method for precise consistency findings
68. Design-system health (strongest with Figma)
69. Brand and distinctiveness

**Accessibility**
70. WCAG 2.2 AA checks visible in screenshots
71. Needs-verification list (keyboard, screen reader, zoom)
72. Single-key shortcuts (2.1.4) and status messages (4.1.3)
73. Inclusive design beyond compliance
74. Accessibility severity guidance

**States, navigation, forms, content**
75. State matrix (first-use empty, no results, loading, partial, error, offline, permission, limits)
76. Real-data stress test (long names, volume, time zones, roles)
77. Undo windows and optimistic-update failures
78. Navigation and IA checks
79. Sidebar, tab overflow, breadcrumbs and browser tab titles
80. Forms: structure, labels, controls, validation, actions
81. Content: clarity, terminology, errors, tone, readability
82. False precision and competing CTAs (found in the Ramp test)
83. Copy formulas (error, empty, confirm, success, disabled)
84. Copy mechanics (capitalisation, formats, link text)

**Trust and ethics**
85. Deceptive-pattern catalogue with severities
86. SaaS dark-pattern hotspots and healthy alternatives
87. AI-era dark patterns (training opt-in, credit burn, hidden AI)

**Modern UX lens (signature)**
88. Dated → modern table: actions and menus
89. Navigation and finding
90. Input and data entry
91. Feedback and collaboration
92. Personalisation and defaults
93. Peek previews, split views and triage queues
94. Slash commands and recent values
95. Over-modernisation anti-patterns
96. "Better here?" requirement for every modern recommendation

**AI-era UX lens (signature)**
97. AI opportunity scan driven by friction signatures
98. When NOT to recommend AI
99. AI feature audit across the lifecycle (before, during, output, errors, over time)
100. Agentic features: intent preview, scope, autonomy matched to risk
101. Rationale, escalation, audit log, agentic sludge
102. Agent readiness (is the product usable by AI agents?)
103. AI product details (credits, model pickers, streaming, memory, authorship)
104. AI red flags and AI states

**AI-slop lens (signature)**
105. Visual, copy and structure signal catalogue with weights
106. In-app / vibe-coded product signals
107. Look-alike signal (copying a famous product's look without adapting it)
108. Likelihood scale with "looks like" wording, never claiming authorship
109. False-positive guards (sourced stats, AI companies, specific copy, conventions)
110. Separate scores per area (marketing site vs. product UI)
111. Client reframing as "Distinctiveness & brand expression"

**SaaS platform pack**
112. Lifecycle pack: signup → onboarding → home → lists → detail → search → creation → collaboration → notifications → settings → billing → help → power users → trust → multi-tenant
113. Onboarding question guard, tailored starters, tour red flags
114. Competitor migration and import
115. Table density at scale, frozen columns, inline edits, totals
116. Reports, exports and indirect seat charges
117. Time zones, session timeouts, on-the-go tasks
118. 15-question SaaS audit question bank
119. Localisation/RTL, and domain packs (fintech, health, HR, legal, edtech, dev tools)

**Deliverables and tooling**
120. Report template and report-writing guide (exec summary examples, hard findings, test plan, backlog)
121. Designer review checklist, tailored per audit, with reply handling
122. Findings JSON schema (boxes, progress, compare and framing fields)
123. validate_findings.py with errors and quality warnings
124. build_excel.py: Summary, By Area, Findings, By Screen, Quick Wins, Strengths, Screens; severity colours, fix-status dropdown, print setup; CSV fallback; reviewer framing respected
125. build_report.py: Markdown report and checklist from the same JSON
126. annotate_screens.py: numbered, severity-coloured markers on screenshots
127. Fictional example (Ledgerly) findings and draft; all scripts tested end to end
128. Community kit: README, CONTRIBUTING, check template, issue/PR templates, starter issues, SOURCES, MIT license, 3 eval cases

### Phase 2 — Websites (64 rounds)

**Research**
129. Checkout usability research (guest checkout, fields matter more than steps)
130. Landing-page and above-the-fold conversion practice
131. SaaS pricing-page research (plan matrix, industry pages, showing the UI)
132. Core Web Vitals 2026 thresholds (unchanged: LCP 2.5s, INP 200ms, CLS 0.1)
133. Designer-portfolio hiring research
134. Website audit and redesign case studies (returning users, SEO loss, trust)
135. Product page, listing and mobile e-commerce research
136. Mobile web and thumb-zone research

**Websites platform pack (new file)**
137. The first 5 seconds: what / for whom / why / next / trust
138. Hero failure cues (clever headlines, decorative visuals, competing CTAs, carousels)
139. Conversion lens: relevance, clarity, value, trust, friction, anxiety, distraction
140. Answer worries next to the action
141. Navigation, mega menus, header and footer
142. Home page, including returning customers
143. Campaign landing pages
144. Product, feature and industry pages
145. Pricing pages in depth
146. Free plan vs. trial, and local currency
147. About, contact and demo request pages
148. Blog, content and documentation (typography, ToC, docs paths)
149. Comparison pages
150. Careers pages
151. Local service businesses
152. Portfolios and personal sites
153. E-commerce listing pages and swatch variants
154. Site search
155. Product pages (thumbnails, vertical sections, specs, size buttons, shipping info)
156. Cart
157. Checkout (guest first, fewer fields, card formatting, wallets, no surprise costs)
158. Post-purchase and order tracking
159. Lead-capture forms, with a guard for B2B qualifying fields
160. Trust and credibility (verifiable proof, freshness, consistency)
161. Interruptions: pop-ups, chat widgets, cookie banners, autoplay, banner stacking
162. Scroll-jacking and heavy motion
163. International sites and helpful 404 pages
164. Responsive and mobile web checks
165. Thumb zone, sticky CTAs, no hidden price or delivery info
166. Judge mobile first when both exist
167. Performance as UX with a Core Web Vitals table and visual cues
168. Findability: headings, titles, real text, AI-assistant readability
169. "Ask AI about us" links and llms.txt treated as a convenience
170. SEO guard on redesign recommendations
171. 15-question website audit question bank

**Cross-file improvements from website tests**
172. Ramp test: live-counter guard for false precision
173. SIGNLD test: audience-vocabulary drift check
174. Website scorecard areas: Conversion and Trust
175. New "Conversion" lens across schema, validator, report builder and docs
176. Traffic sources added to intake
177. Website severity calibration examples
178. Website rows in the modern-UX table (interactive demos, transparent pricing, instant scheduling, docs answers)
179. AI-slop: placeholder logo strips
180. AI-slop: bento-grid template sections (weak)
181. AI-slop: leftover template or builder content
182. Accessibility checks from a URL's HTML
183. Accessibility overlays aren't accessibility work
184. Legal context (EAA since June 2025, ADA litigation) with a severity boost
185. International form fields (addresses, full name, phones, scripts)
186. Domain additions: apparel, electronics/robotics, groceries, cash-on-delivery markets
187. Cookie preferences link in the footer
188. Report writing: open website reports with the 5-second test
189. build_report.py renders a "First impression" table from meta.first_impression
190. Outreach mini-audit example (fictional dental clinic)
191. Website findings file tested end to end (validator, report, Excel)
192. SKILL.md: 5-second block added to the draft snapshot for websites

### Phase 3 — Mobile apps (32 rounds)

**Research**
193. iOS 26 "Liquid Glass" design changes (floating glass bars, shrinking tab bars)
194. Android 15–16 changes (mandatory edge-to-edge, predictive back, Material 3 Expressive)
195. Permission and push-notification opt-in practice

**Mobile platform pack (new file)**
196. iOS audit cues: legibility on glass, dated chrome, content under floating bars, swipe-back
197. Android audit cues: insets, predictive back, mixed component systems
198. Navigation: 3–5 labelled tabs, per-tab stacks, deep links with a back path
199. Touch targets (44pt / 48dp), thumb zone, gestures with visible alternatives
200. Safe areas, smallest phones, keyboard overlap, tablets and foldables
201. Dynamic Type, dark mode, tall-glyph scripts
202. Onboarding and sign-in (value first, passkeys, OTP autofill)
203. Permissions: timing, priming, purpose strings, least privilege, recovery
204. Notifications: opt-in after value, categories, deep links, live updates
205. Mobile forms: keyboards, autofill, scanning, saved drafts
206. Feedback, offline and poor networks, cold start, forced updates
207. Paywalls and subscriptions (price clarity, visible close, restore purchases)
208. Account deletion, privacy controls, app-switcher privacy, biometrics
209. System integration: widgets, live updates, shortcuts, share, haptics
210. Mobile accessibility (VoiceOver/TalkBack, scaling, reduce motion/transparency)
211. Store presence, native rating prompts, reviews as evidence
212. 15-question mobile audit question bank

**Cross-file improvements**
213. Mobile severity calibration and a "Platform fit" scorecard area
214. Modern-UX rows for mobile (bottom sheets, tab bars, OTP autofill, widgets, swipe + undo, camera scan)
215. AI-slop mobile signals (gradient carousels, emoji tabs, bolted-on AI tab)
216. AI on mobile (voice and camera input, on-device privacy, assistant integration)
217. Mobile inputs in intake (device/OS/mode, recordings, one-platform caveat)
218. Mobile lifecycle states (background, interruption, relaunch)
219. Mobile dark patterns (delayed paywall close, disguised prompts, rating gating)
220. Mobile RTL (mirrored back-swipe and swipe actions)
221. Health domain: reminders, adherence and wearable data
222. Accessibility cross-reference for native platforms
223. "Platform fit" in the report builder and scoring map
224. Mobile eval case, pipeline test, validator small-set fix, and a reference-integrity check across all files
