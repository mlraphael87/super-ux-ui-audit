# Super UX UI Audit

**A Claude skill that audits SaaS products, web apps, websites and mobile apps for UX and UI quality. It produces evidence-based findings, a designer review step, and client-ready deliverables: a Markdown report and an Excel issue sheet.**

Created by **[Shahriar Sultan](https://shahriarsultan.com)**, Senior Product Designer · MIT licensed · contributions welcome · v0.1.0 (224 improvement rounds, see CHANGELOG)

---

## What makes it different

| | Typical "UX audit" prompts | Super UX UI Audit |
|---|---|---|
| Frameworks | One list (usually Nielsen's 10) | 12 merged master heuristics (Nielsen, Shneiderman, Norman, Tognazzini, Gerhardt-Powals, Krug, ISO 9241-110) + laws of UX + WCAG 2.2 + platform packs |
| UX vs. UI | Mixed together | Separate **UX** and **UI** findings, plus a full visual and design-system audit |
| Modern UX | — | **Dated pattern → modern pattern** lens (kebab menus → inline actions, deep menus → command palette, confirm dialogs → undo…) with "is it actually better here?" guards |
| AI era | — | **AI opportunity scan** + **AI feature quality audit** (sources, control, undo, agent checkpoints), grounded in Microsoft HAX and PAIR |
| AI slop | — | **AI-slop likelihood** (Low / Medium / High) with the exact signals found and false-positive guards. It never claims authorship |
| Evidence | Generic advice | Every finding has a screen ID, exact location, evidence, impact, severity, effort, confidence |
| Human in the loop | AI output goes straight out | **Designer review gate**: draft + tailored checklist → designer confirms → final files |
| Deliverables | Chat text | **Markdown report** (PDF-ready) + **Excel issue sheet** (Findings, By Screen, Quick Wins, Strengths) |

## How it works

```
Inputs ─► Intake ─► Screen inventory ─► Lenses ─► Score & prioritise ─► DRAFT + designer checklist
(screenshots,                                                                        │
 URLs, PDFs,                                                         designer reviews & replies "confirmed"
 Figma)                                                                               ▼
                                                              Final report (.md) + Excel issue sheet (.xlsx)
```

**Inputs:** screenshots, live URLs, PDFs, and public Figma links through a Figma connector. The skill states what each input type can and can't prove, and puts what it couldn't verify on the designer checklist instead of guessing.

## Install

**Claude apps (claude.ai / desktop):** download `super-ux-ui-audit.skill` from Releases and upload it where you manage skills in Claude, if your plan and organisation allow uploading skills.

**Claude Code:**
```bash
git clone https://github.com/shahriar-sultan/super-ux-ui-audit ~/.claude/skills/super-ux-ui-audit
```

The Excel step needs Python with `openpyxl` (available in Claude's built-in environment). Without it, the skill writes a CSV with the same columns.

## Use it

> Audit these 8 screenshots of our invoicing SaaS. Users are finance managers; the goal is better trial activation.

> Run a UX UI audit of https://example.com. Focus on the signup and pricing pages.

> Do a quick audit of this Figma flow: [link]. Just the top 10 issues.

Then review the draft and reply, for example: `drop F03 · F07 severity 2 · confirmed`.

## Repository structure

```
SKILL.md                    workflow Claude follows
references/                 the lenses (loaded only when relevant)
  ux-heuristics.md          12 master heuristics with detection cues
  laws-of-ux-and-cognition.md
  ui-visual-audit.md        hierarchy, type, colour, components, design-system health
  accessibility.md          WCAG 2.2 AA: visual checks vs. needs-verification
  states-and-edge-cases.md  empty/loading/error/permission + real-data stress test
  navigation-and-ia.md  forms-and-inputs.md  content-and-microcopy.md
  dark-patterns.md          deceptive design + legal-risk hotspots
  modern-ux-patterns.md     dated → modern, with "better here?" guards
  ai-ux.md                  AI opportunities + auditing AI features + agents
  ai-slop-signals.md        signal catalogue, scoring, false-positive guards
  localization-rtl.md  domains.md (fintech, health, …)
  platforms/                saas-web-apps.md · websites.md · mobile-apps.md
  severity-and-scoring.md  finding-format.md  designer-review-checklist.md  report-writing.md
assets/                     report template + findings JSON schema
scripts/                    build_excel.py · validate_findings.py
examples/                   fictional sample findings, draft and outreach mini-audit
templates/                  templates for contributors
```

## Contributing

This skill is meant to grow with the design community. The best contributions are **detection cues from real audits**: something you've seen go wrong in a real product, written so Claude can spot it. New domain packs, platform checks, AI-slop signals (with false-positive guards), translations and example audits are all welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Credits

Built on decades of public UX research. See [SOURCES.md](SOURCES.md) for the frameworks, practitioners and other open-source Claude skills that inspired it. All text is original.

## License

MIT © 2026 Shahriar Sultan
