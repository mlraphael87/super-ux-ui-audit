# Designer review checklist (the gate)

At the end of every draft, generate a checklist **tailored to this audit**. Don't paste this whole file. The reviewer should be able to go through it in 10–20 minutes and reply with decisions.

## How to build it

Pull items from five sources:

1. **Low-confidence findings:** list each with what to verify. ("F09: contrast of grey labels looks ~3:1 — check with a contrast tool.")
2. **Invisible states and behaviour:** the states and interactions the inputs didn't show but findings depend on. ("Empty state for S04 not provided.", "Does S03 autosave?")
3. **Context the audit can't know:** constraints that might invalidate recommendations. ("F12 recommends inline approval. Is there a compliance reason approvals need a detail view?")
4. **Judgement calls on severity:** findings where reasonable designers might rate differently, mostly 2-vs-3 and 3-vs-4 boundaries.
5. **Sensitive framing:** whether to keep the AI-slop section as-is, reframe it as "Distinctiveness", or drop it; any finding that criticises a decision the client is known to be proud of.

Plus the fixed checks below.

## Fixed checks (always include, short)

- [ ] Every finding points at the right screen and element (spot-check 3).
- [ ] No finding misreads the UI (e.g. something called missing that exists elsewhere).
- [ ] Severities feel right relative to each other; quick wins are truly small.
- [ ] Recommendations are feasible for this team's stack and design system.
- [ ] Nothing confidential or personal is quoted from screenshots.
- [ ] Tone suits the client (direct but respectful; strengths included).
- [ ] Decide: AI-slop section → keep / reframe as "Distinctiveness" / drop.
- [ ] Decide: include "Consider" ideas (modern UX and AI opportunities) in the client report, or keep them for a follow-up conversation?

## Template to append to the draft

```markdown
## ✅ Designer review checklist
Reply with decisions, e.g. "F03 drop · F07 → severity 2 · F11 confirmed, note: client can't change nav this quarter · keep slop section as Distinctiveness · confirmed".

**Verify before confirming**
- [ ] F__ — …
**States/behaviour not visible in the inputs**
- [ ] …
**Possible constraints**
- [ ] …
**Severity judgement calls**
- [ ] …
**Framing decisions**
- [ ] AI-slop section: keep / reframe / drop
- [ ] Include "Consider" ideas in client report: yes / no
**Spot checks**
- [ ] Locations correct · no misreads · feasible recommendations · no sensitive data quoted
```

## Handling the reply

- "Confirmed" alone → mark all draft findings confirmed, apply defaults (reframe slop section as Distinctiveness; include Consider ideas in an appendix), then build the deliverables.
- Partial edits → apply them, show a one-line summary of changes, then build.
- New findings from the reviewer → add them with the reviewer as source (`reviewer_note: added by reviewer`), asking only for any required field you can't infer.
- If the reviewer asks to skip the gate entirely for future audits, honour it for this session but still list low-confidence items at the top of the report.
