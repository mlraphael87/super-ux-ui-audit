# AI-era UX

Two jobs:
- **Part A, AI opportunities:** where could AI remove steps, decisions or blank-page effort for *these* users? (`lens: AI UX`, usually severity 0, priority **Consider**, unless the missing capability is now a baseline expectation in the category)
- **Part B, AI feature quality:** when the product already has AI features, are they understandable, controllable, trustworthy and recoverable? (`lens: AI UX`, scored with normal severity)

Grounded in Microsoft's 18 Guidelines for Human-AI Interaction (Amershi et al., CHI 2019), Google's People + AI Guidebook, and public AI pattern libraries (e.g. Shape of AI by Emily Campbell). Their ideas are summarised here in our own words, extended with lessons from shipped AI products.

---

## Part A — AI opportunity scan

Look for these **friction signatures**, then ask whether AI is the simplest fix. It often isn't: better defaults or simpler UI can beat AI.

| Friction signature | AI pattern | Guardrail |
|---|---|---|
| Blank page / blank state | Generate a first draft from a short description or existing data; "Start from…" suggestions | User edits before anything is published/sent |
| Long manual data entry from documents | Extract → prefill → highlighted review | Show which fields were extracted; easy correction |
| Complex filters/queries | Natural-language query → visible, editable filters | Always show the interpreted query; never hide the structured version |
| Reading long content to find what matters | Summaries, key changes since last visit, "what needs my attention" | Link every summary point to its source |
| Repetitive categorisation / tagging / routing | Suggested categories with confidence; auto-apply only above a threshold the user controls | Bulk review; easy undo; learn from corrections |
| Users asking support "how do I…" | In-context assistant that can *do* the action or deep-link to it | Scoped to the product; says when it doesn't know |
| Writing repetitive messages (follow-ups, descriptions) | Contextual drafts in the user's tone | User sends, never auto-send by default |
| Anomaly spotting in data | Proactive alerts with explanation ("Spend on X up 40% vs. last month") | Explain why; allow dismiss/tune |
| Multi-step admin chores | Agentic flows with a plan preview, step-by-step progress and checkpoints before risky steps | Approval before irreversible actions; full activity log |

**Don't recommend AI when:** the task is rare and simple; errors are costly and can't be checked by the user; deterministic UI would be clearer (a date picker beats asking a chatbot for a date); or the AI would need data the user wouldn't expect it to access.

**Baseline expectations (2026):** in many SaaS categories (docs, support, CRM, analytics, finance ops), users now expect some combination of AI search/ask, summarisation, drafting and document extraction. A missing capability can be a competitive finding (severity 1–2, "Consider"/"Later"), never a usability blocker.

## Part B — Auditing existing AI features

Check each AI touchpoint across the lifecycle.

### Before use — set expectations
- Is it clear **what the AI can do and how well**? (capability and limits stated, examples/suggested prompts) — HAX G1–G2
- Is it clear **when AI is involved**? (labelling of AI-generated content and actions)
- Is it clear **what data it uses** and whether customer data trains models?
- Is the entry point where the need arises (contextual), rather than one generic chat button?

### During use — keep users oriented and in control
- **Input help:** prompt suggestions, templates, scoping controls (source, length, tone) as chips/options rather than requiring prompt-writing skill
- **Progress:** streaming, step indicators for agents, ability to stop/cancel
- **Context awareness:** uses the current object/selection; shows what context it used
- **Time and place:** doesn't interrupt; proactive suggestions are dismissible and well-timed — HAX G3–G6

### Output — make it checkable
- **Sources/citations** for factual or data claims; links to the underlying records
- **Confidence or uncertainty** communicated in plain language where it matters (not fake precision percentages)
- **Editable output** in place (not copy-paste out of a chat bubble)
- **Partial acceptance:** accept/reject per suggestion, per field, per change (diff view for edits)
- **Regenerate / refine** with targeted adjustments ("shorter", "more formal") instead of rewriting the prompt

### When it's wrong — recover gracefully
- Easy **undo/revert** of AI actions; version history
- Easy to **correct**, and corrections are remembered where appropriate — HAX G9, G13
- **Feedback** controls that are lightweight and explain what happens with feedback
- **Fallback** to manual path always available; AI failure doesn't block the task
- Honest refusals/limits ("I can't access invoices before 2024") rather than confident wrong answers

### Over time
- Learns from user behaviour transparently; users can view/reset what it learned — HAX G12–G17
- Notifies users of meaningful changes to AI behaviour/capabilities — HAX G18
- Global controls: turn AI features on/off, per workspace and per user, for privacy-sensitive orgs

### Agentic features (AI that takes actions)
- **Intent preview:** the plan is shown before execution for multi-step or high-impact tasks, in plain steps the user can edit
- **Scope and permissions** explicit ("will email 120 customers", "can read invoices, can't send payments")
- **Autonomy matched to risk:** check that the level of oversight fits the action's reversibility × consequence:

  | Action type | Expected oversight |
  |---|---|
  | Reversible, internal, low impact (tagging, drafting, sorting) | Agent acts; user reviews after (log + undo) |
  | Reversible but visible to others (comments, task assignment) | Agent acts with notification; easy revert |
  | Irreversible or external (send, pay, delete, publish, sign) | Explicit approval each time, unless the user granted a standing, scoped permission they can see and revoke |

- **Rationale and confidence while working:** why it chose this step, how sure it is, what it's waiting on
- **Escalation path:** when unsure or blocked, it asks the user instead of guessing, and hands off to a human cleanly
- **Action audit and undo:** activity log of what the agent did, with undo where possible
- **Budget/limits** (time, cost, number of actions) visible; a clear stop button
- **Agentic sludge** (red flag): the agent creates more review work than it saves, e.g. dozens of low-value approval requests, or verbose logs nobody can scan. Batch approvals and summarise.

## Part C — Agent readiness (is the product usable *by* AI agents?)

More and more, users reach products through their own AI agents: browser agents, assistants connected through MCP or APIs. This is a newer, optional lens, usually logged as **Consider**:
- Stable, descriptive labels on buttons and fields (agents and screen readers both depend on accessible names, so this overlaps with accessibility)
- Predictable URLs and deep links for key objects and filtered views
- Public API / MCP server / integrations for core tasks, with docs
- Machine-readable pricing and docs pages (clean headings, no text locked in images)
- Clear permission scopes when users connect an agent to their account
- Auth flows that support delegated access without sharing passwords

### AI-specific product details that often go wrong
- **Usage and cost clarity:** credit- or usage-based AI pricing shows what an action will cost *before* running it, remaining balance, and what happens at zero (hard stop vs. overage)
- **Model pickers:** raw model names ("v4-turbo-preview") shown to non-technical users; offer outcome-based choices ("Fast" / "Thorough") with the model name as detail
- **Streaming layout:** streamed text pushes content around or auto-scrolls the user away from what they were reading; the stop button moves while text streams
- **Long outputs:** wall-of-text answers with no structure, summary first, or copy/insert actions
- **Chat memory:** unclear what the assistant remembers between sessions and how to clear it
- **Context indicators:** which document/record/selection the AI is using, visible and changeable
- **Mixed authorship:** after edits, it's unclear which parts were AI-written (matters for compliance and review)

### AI on mobile
- **Voice and camera as input:** speaking or snapping a photo is often faster than typing a prompt (scan a receipt, photograph a meal, dictate a note). Check that results are shown for review and are easy to correct
- **On-device vs. cloud:** for sensitive data (health, finance, photos), say whether AI processing stays on the device
- **Small-screen output:** AI answers summarised first, with expandable detail; actions as buttons, not instructions to copy
- **Assistant integration:** frequent tasks exposed to the platform's assistant/shortcuts so users (and their AI agents) can trigger them without opening the app

## AI UX red flags (common findings)

| Red flag | Typical severity |
|---|---|
| AI acts on money, health, legal or external communication without review | 4 |
| No way to undo/revert AI changes | 3–4 |
| Answers presented as fact with no sources on data-critical tasks | 3 |
| Customer data use for AI unclear in B2B product | 3 |
| Chat bubble is the only way to use AI for a structured task | 2 |
| "✨ AI" buttons on every field with unclear differences | 2 |
| No stop/cancel during long generation | 2 |
| Generic assistant that ignores the page/object context | 2 |
| Sparkle icon as the only label for AI actions | 1–2 |
| Anthropomorphic persona that overstates abilities ("I understand you completely") | 2 |

## AI states checklist
Generating · streaming · partial · done · edited by user · low confidence · no answer / refusal · error/timeout · rate/usage limit reached · AI disabled by admin · offline.
