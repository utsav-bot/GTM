---
date: 2026-11-12
source: AI DevCon talk on context engineering and memory, Lamis Mukta (Member of Technical Staff, Applied AI, Anthropic)
type: third-party talk, transcript shared by Srikanth
note: Quotes below are verbatim from the speech-to-text transcript (~2,770 words). This file holds key quotes and a summary. Full transcript: docs/market/2026-11-12-ai-devcon-context-engineering-lamis-mukta-transcript.md. The talk's agenda promises a final section on continual learning and "a paradigm called dreaming", but the transcript ends after the production-results section ("this works very symbiotically") without covering it. Whether the talk skipped it or the transcript was cut is unknown.
---

# Context engineering and memory in production — Lamis Mukta, Anthropic (AI DevCon)

## Why it matters for BuildWright

Anthropic's applied AI team, in public, making BuildWright's core argument: a smarter model does not know how your organisation works, and context is what makes intelligence compound. The production lessons (versioning, provenance, concurrency, permission tiers, staleness, injection) map directly onto how BuildWright stores customer, application and domain learnings.

## Key verbatim quotes

> "When it comes to actually deploying these models in your agents, in your environments, in your organization, the intelligence alone is not going to compound because they need this context that helps them perform the specific tasks that you need them to."

> "The newest model... isn't gonna out of the box know exactly what it takes to succeed in your organization and with the tasks that you want them to."

> "It's a really great investment to work on the context engineering part because this, uh, over time has the effect of multiplying the intelligence even as models get smarter."

> "You don't have the effect where agents are better at the task the next time they perform it, so they, they might not learn from their mistakes."

> "We see you get better accuracy. So you have this effect where the second time the agent does the task, it actually does it better with higher results because it's noted all of those memories about what went wrong."

> "Speed and cost of your agents running because they're then spending fewer tokens. They can more easily one-shot these tasks because they actually know what they're doing."

> "Memories can go stale, of course. Something that was relevant in the past, uh, might not be relevant today, or maybe it was written incorrectly, or even maliciously injected."

> "You wouldn't want one agent to just decide that it should update the organization wide context."

## The path so far (as described)

1. **CLAUDE.md files.** A short Markdown file injected at the start of a session was "unreasonably effective" at steering the agent. Problem: it bloats as it grows.
2. **Memory tools.** Let agents decide when to read, write and update memory within a session. Autonomy works well.
3. **Skills.** Progressive disclosure: the agent reads a few lines of front matter and loads the full body only when relevant. Good for procedural workflows. Still human-curated.
4. **State of the art: memory as a file system.** Markdown files, searched with ordinary tools (Bash, grep), indexed so agents find what's relevant. Let memory grow large; give agents autonomy to write.

## What breaks in production, and the fixes

| Problem | Fix |
|---|---|
| Bad update, no way back | **Versioning**: keep versions, roll back, record which session or transcript produced each update and who (agent or human) made it |
| Many agents writing at once | **Concurrency**: hash before drafting an edit, hash again before writing; if they differ, re-read and redraft |
| One agent corrupts org-wide memory every agent reads | **Permissioning**: org-wide knowledge read-only; agent scratchpad writable; tiers in between |
| Memory locked to one product | **Portability**: a clean API so curated memory works across surfaces |
| Stale, wrong or injected memories | Guardrails on all of the above |

Reported results: better accuracy the second time, lower cost and latency (fewer tokens), and freed product capacity.

## Questions for BuildWright's product (for Pochadri)

- Does each learning record the ticket that produced it, and can a bad one be rolled back?
- Can a learning from one customer's ticket write to application-level knowledge, or only to that customer's? (The "one agent corrupts everyone" risk.)
- Do learnings expire or get re-checked when the code version they were based on changes?
- How are concurrent writes from parallel investigations handled?

These also answer prospect security questions (e.g. BrassRing, 2026-11-06: PII, production access, hallucination).
