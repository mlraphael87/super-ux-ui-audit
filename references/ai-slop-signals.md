# AI-slop likelihood

**What this is:** a check for the recurring patterns that make an interface look generic, templated or AI-generated without human refinement. Users increasingly recognise this look and read it as "nobody really designed this", which costs trust and brand distinctiveness.

**What this is not:** proof of authorship. The same patterns come from templates, UI kits, tutorials and rushed humans, and skilled designers using AI produce work with none of them. **Never write that the product "was made by AI".** Write that it *shows patterns commonly associated with AI-generated or template-based design*, list them, and give fixes.

---

## Signal catalogue

Score each signal found: **strong (2)** or **weak (1)**. A signal only counts if it is clearly visible in the inputs.

### Visual
| Signal | Strength |
|---|---|
| Purple/violet-to-blue (or cyan-to-pink) gradient backgrounds, buttons or headline text, unrelated to the brand | Strong |
| Gradient text on headings or metric numbers | Strong |
| Glassmorphism (frosted translucent panels) used everywhere, especially on plain backgrounds | Weak–Strong |
| Emoji used as feature/nav icons | Strong |
| Three (or four) identical feature cards: icon in a rounded square + bold title + two lines of text | Strong |
| Centred hero: big headline + subhead + two buttons + floating product mock on gradient/blobs | Weak (common on human sites too) |
| Cards inside cards; every section wrapped in a card with the same radius and soft shadow | Weak–Strong |
| Uniform large radius (16–24px) on everything regardless of size or role | Weak |
| Default framework palette untouched (e.g. Tailwind indigo-600 primaries, slate greys) | Weak |
| Inter / system-sans everywhere, single weight jumps, default type scale (12/14/16/18/24/30/36/48) | Weak (Inter alone is never enough) |
| Abstract 3D blobs, glowing orbs, sparkles, neon-on-dark "AI" aesthetic with no product imagery | Strong |
| "Hero metric" dashboard: big number + small label + green "+12.5%" pill repeated in identical tiles with decorative sparklines | Weak–Strong |
| Icon set mixing styles, or lucide-style icons on every single heading | Weak |
| Dark mode with neon accent as the only look | Weak |

### In-app / "vibe-coded" product signals (SaaS dashboards and web apps)
| Signal | Strength |
|---|---|
| Component-library defaults left untouched everywhere (same default card, input, badge and button styles, default slate/zinc greys, default icon set on every item) with no brand layer | Weak–Strong (libraries themselves are fine; *untouched everywhere* is the signal) |
| "Welcome back, John! 👋" style greeting header with emoji, above generic KPI tiles | Strong |
| Sidebar nav with an icon on every item, an "Upgrade to Pro" gradient card at the bottom and a prominent light/dark toggle, regardless of the product's needs | Weak–Strong |
| Fake activity feeds ("Sarah completed a task · 2m ago") and charts that all trend up and to the right | Strong |
| Placeholder links/buttons that do nothing; settings pages with toggles not wired to anything | Strong (verify) |
| Identical page layouts for different jobs (every page = header + 4 stat tiles + table) | Weak–Strong |
| Toasts saying only "Success!" / "Something went wrong" | Weak |
| A near-copy of a famous product's look (the dark-sidebar, muted, ultra-minimal "Linear look"; the "Notion look") applied to a product whose users and tasks are different | Weak (a popular style isn't slop; borrowing it without adapting it to the product is) |
| Modal for everything, including multi-step forms | Weak |

### Mobile app signals
| Signal | Strength |
|---|---|
| Onboarding carousel of 3 gradient screens with 3D blobs/illustrations and generic benefit lines ("Track. Grow. Thrive.") | Strong |
| Emoji or generic icons as tab bar icons; identical card feeds on every tab | Strong |
| An "AI chat" tab or floating sparkle button bolted on with no connection to the app's core task | Weak–Strong |
| Web-style UI ported to mobile unchanged (tiny links, hover-dependent hints, desktop dropdowns) | Weak (also a platform-fit finding) |
| Default framework UI (untouched Material or Cupertino samples) with only the logo swapped | Weak |

### Copy
| Signal | Strength |
|---|---|
| Stacked generic claims ("Unlock", "Seamless", "Supercharge", "Elevate", "Empower", "Revolutionize", "all-in-one", "built for modern teams") | Strong |
| Rule-of-three adjective lists ("Fast, secure, and scalable") as headings | Weak |
| Placeholder people and companies ("John Doe", "Jane Smith", "Acme Inc.", "Lorem ipsum") in shipped screens | Strong |
| Suspiciously round or meaningless stats ("10x productivity", "99.9% satisfaction", "+12.5%") with no source | Strong |
| Testimonials with no real names/companies/photos, or stock-photo avatars | Strong |
| Placeholder logo strips ("Logoipsum", generic shapes) presented as customers or "Trusted by" | Strong |
| Overlapping avatar stack of generic stock faces in the hero, next to a round, unsourced count ("Loved by 10,000+ users", "+2k happy teams") | Weak–Strong (Strong when the faces are stock and the number is round and unsourced) |
| Leftover template or builder content: demo copy, a template's name in the page title, sample blog posts, "Your Company" in the footer, a builder badge on a paid brand site | Strong (signals un-customised template rather than AI specifically; report it either way) |
| Same sentence rhythm and tone on every section; em-dash heavy marketing voice | Weak |
| Feature names that describe nothing ("Smart Insights", "AI Magic", "Power Mode") | Weak |

### Structure and product thinking
| Signal | Strength |
|---|---|
| Only happy-path screens; no empty, error, loading, permission states exist anywhere | Strong |
| Data in mock content fits perfectly (all names same length, all charts trending up) | Weak–Strong |
| Components look finished but don't fit the actual task (a pricing table in an internal tool, a "testimonials" section on a dashboard) | Strong |
| Navigation items that lead nowhere / duplicated screens with different labels | Strong |
| Inconsistent spacing and sizes despite a polished look (generated screen by screen, never systematised) | Weak–Strong |
| Bento-grid feature sections of identical tiles with icons and two-line blurbs, unrelated to how the product works | Weak |
| Generic landing structure in exact order: hero → logos → 3 features → testimonial → pricing (3 tiers, middle highlighted) → FAQ → CTA | Weak (common pattern; strong only combined with others) |
| Icons and illustrations unrelated to the actual features | Weak |

## False-positive guards (check before scoring)

- **AI products talking about AI isn't slop.** An AI company saying "AI" is describing its product. The signal is *vague* claims, not the topic.
- **Sourced stats aren't fake stats.** Before flagging a number as meaningless, look for a footnote, a methodology link or a named customer. Specific, attributable numbers ("85,000 teams") are evidence of the opposite of slop. Flag only numbers that are unsourced *and* generic (10x, 99.9%, +12.5%).
- **Clever, specific copy isn't generic copy.** A brand-specific line ("Decide faster. Burn fewer tokens.") is the cure for slop, even if it's short and punchy.
- **Popular conventions aren't slop on their own.** Centred heroes, three-tier pricing and FAQ accordions are conventions. They count only as weak signals, and only add up when they come with default styling and generic copy.
- **Real named testimonials with roles and companies** are a strong *negative* signal (evidence of human curation). Note them as positives.
- **Real users shown as real people aren't slop.** An avatar stack of actual, identifiable customers (named, with roles, companies or links) next to a specific, sourced count ("4,312 teams, March 2026") is evidence of a real user base. Flag the stack only when the faces are generic stock photos and the count is round and unsourced.

## Scoring → likelihood

Add up the points from distinct signals; count a repeated signal once.

| Score | Likelihood | Wording to use |
|---|---|---|
| 0–3 | **Low** | "Few generic patterns; the interface reads as intentionally designed." |
| 4–8 | **Medium** | "Several patterns commonly associated with AI-generated or template-based design. Parts of this look AI-made or un-customised." |
| 9+ (or ≥ 3 strong signals across visual *and* copy *and* structure) | **High** | "Strong AI-slop signals across visuals, copy and structure. This looks largely AI-generated or template-based with little human refinement." |

Always show the list of signals found with their screen IDs, so the reader can judge.

**Score areas separately when they differ.** Marketing sites, product UI and generated content (emails, docs) are often made by different people and tools. "Marketing site: High · Product UI: Low" is more useful, and fairer, than one blended score.

## Recommendations (the point of the check)

For each signal, recommend the intentional alternative:
- Replace default gradients with brand-derived colour used purposefully; one accent, solid surfaces.
- Choose type deliberately (a typeface pairing that matches the brand); build a scale with a ratio.
- Replace emoji/generic icons with a consistent set tied to real features; label them.
- Replace stock claims with specific, provable copy; real customer names, logos and numbers, or remove them.
- Show the real product in use (screenshots, short loops) instead of abstract art.
- Design the unhappy paths: empty, loading, error, permission, edge-case data.
- Break the template rhythm: vary layouts by content need, not by habit.
- Systematise: tokens for colour/spacing/radius so screens stop drifting.

## Severity

AI-slop signals are usually severity 1–2 (brand and trust). Exceptions:
- Fake testimonials/stats → also log under `dark-patterns.md` (severity 3).
- Missing states → log under States (often severity 3).
- Placeholder content in production → severity 3 (credibility).

## In the client report

The reviewer decides whether to keep this section. By default, the final client report reframes it as **"Distinctiveness & brand expression"** and lists the same signals and fixes, without the AI-slop label. Clients rarely like being told their product "looks AI-made", even when it's true. Keep the label only if the reviewer explicitly chooses to.
