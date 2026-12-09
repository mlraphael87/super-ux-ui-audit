# Contributing to Super UX UI Audit

Thank you for helping make this skill better. You don't need to code: most contributions are Markdown.

## What we need most

| Contribution | Where | Good first issue? |
|---|---|---|
| A detection cue you've seen in a real audit | the matching file in `references/` | ✅ |
| A dated → modern pattern (with "keep the old one when…") | `references/modern-ux-patterns.md` | ✅ |
| An AI-slop signal **with a false-positive guard** | `references/ai-slop-signals.md` | ✅ |
| A domain pack (insurance, legal, HR, logistics, gov…) | `references/domains.md` | ✅ |
| Platform checks (websites, mobile) | `references/platforms/` | ✅ |
| An example audit of a fictional product | `examples/` | ✅ |
| Translations of the report template | `assets/` | ✅ |
| Script improvements (Excel layout, validation) | `scripts/` | – |
| Workflow changes | `SKILL.md` | discuss in an issue first |

## Rules that keep the skill sharp

1. **Cues, not theory.** Claude already knows what Fitts's law is. Add *what a violation looks like on screen* and *when it's not a problem*.
2. **Original words only.** Don't paste text from books, articles or other skills. Summarise in your own words and add the source to `SOURCES.md`.
3. **Every new check has a guard.** Say when the pattern is acceptable, so the skill doesn't produce false positives.
4. **Keep files scannable.** Short bullets and tables. If a file grows past ~400 lines, propose a split.
5. **Keep `SKILL.md` lean.** It's loaded on every audit; detail belongs in `references/`.
6. **No real client data** in examples. Use fictional products.
7. **Test your change.** Run an audit with and without your change on the same screenshots and describe the difference in your PR.

## How to add a detection cue

Use `templates/new-check-template.md`:

```markdown
### <Short name of the problem>
**Lens:** Usability / Visual / … · **Platforms:** SaaS, Website, Mobile
**Look for:** what it looks like on screen (1–3 bullets)
**Why it hurts:** user and business impact
**Fix:** what to recommend
**Guard:** when it's NOT a problem
**Typical severity:** 0–4
**Source:** article, research or "own practice"
```

## Pull requests

- One topic per PR.
- Describe the real-world case that inspired the change (anonymised).
- Update `CHANGELOG.md` under "Unreleased".
- By contributing you agree your contribution is licensed under MIT.

## Code of conduct

Be kind, be specific, and critique designs, not people. That's also how this skill writes its findings.
