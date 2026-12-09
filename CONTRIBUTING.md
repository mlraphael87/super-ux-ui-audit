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

## How we assign issues

We want as many people as possible to get a chance to contribute, so:

1. **Pick one issue at a time.** Comment on the issue you'd like to take, and say briefly how you plan to approach it.
2. **Assignment comes with work, not before it.** Open a pull request (a draft is fine) within 7 days and the issue is assigned to you. Comments asking to be assigned without a pull request aren't assigned.
3. **Claims expire.** If there's no pull request after 7 days, the issue is open for anyone again.
4. **One open pull request per person** until it's reviewed. After that, pick your next issue.
5. **Quality over quantity.** Pull requests are merged on their merit: original wording, real-world detection cues, and a "when it's NOT a problem" guard. Bulk, templated or AI-generated filler is closed politely.

Not sure where to start? Look for the `good first issue` label, or open an issue describing something the skill got wrong in a real audit. That's one of the most valuable contributions there is.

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
