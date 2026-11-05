---
date: 2026-04-03
platform: linkedin
pillar: contrarian-reframe
status: draft
drafts: 3
recommended: B
---

# Week 2 Thursday — Contrarian Reframe Drafts

---

DRAFT A
Pillar: Contrarian Reframe
Research source: Runframe State of Incident Management 2026 (signals/daily/2026-03-27 ITEM 1), SonarSource State of Code 2026 (signals/daily/2026-03-30), METR RCT Feb 2026 (signals/daily/2026-03-31 ITEM 4)
Hook strength: Opens with a stat that contradicts the dominant AI narrative. "Toil went up" stops the scroll because every VP Eng assumed AI would reduce it.
Anti-slop checks: No em dashes. No "we" without referent. No self-referential processing. Declarative sentences. No emoji. Thesis-driven, not story-driven.

---

LINKEDIN VERSION:

AI was supposed to reduce engineering toil. Toil went up.

Runframe's 2026 State of Incident Management report found toil rose from 25% to 30%. The first increase in five years. SonarSource found developers spend 23-25% of their time on toil regardless of which AI tools they use.

AI coding tools made the fix faster. They didn't touch the investigation.

Support engineers still spend most of their time figuring out what went wrong. Searching logs. Tracing code paths. Rebuilding context someone else already had.

AI optimized the 30% of the ticket that was already the easy part.

The 70% that's hard? Still manual. Still invisible. Still growing.

What percentage of your support engineering time is spent investigating vs. fixing?

Hashtags: #EngineeringLeadership #SupportEngineering #SaaS
Recommended posting time: 8:00 AM ET Thursday

FIRST COMMENT (source link):
Sources: Runframe State of Incident Management 2026 (https://runframe.io/blog/state-of-incident-management-2025), SonarSource State of Code 2026

---

DRAFT B (REWRITTEN — strengthened with context graph insight)
Pillar: Contrarian Reframe
Research source: Glue tribal knowledge study (signals/daily/2026-04-03 Signal 2), 01_unspoken_insights.md (Insight 2)
Hook strength: "No engineering team solves it" is a universal truth that creates instant recognition. The reframe hits harder: the problem isn't missing content, it's that investigation reasoning was never treated as data.
Anti-slop checks: No em dashes. No ambiguous "we." No self-referential processing. Period-separated thoughts. Declarative close (variety from recent question closes).

---

LINKEDIN VERSION:

Every engineering team says "we need better documentation." No engineering team solves it.

The standard play: Confluence pages, runbooks, knowledge bases. They go stale within months. Engineers stop trusting them. Tribal knowledge wins by default.

The problem isn't that engineers won't write things down. The problem is that the knowledge worth capturing was never treated as data.

A resolved ticket says "closed." It doesn't say which logs the engineer checked, which hypotheses they ruled out, which code path turned out irrelevant. That reasoning disappears the moment the ticket closes. The next engineer who hits the same issue starts from scratch.

Documentation captures conclusions. The actual knowledge is the investigation path that led there.

That's why the wiki is always stale. It's storing the wrong thing.

Hashtags: #EngineeringLeadership #SupportEngineering #SaaS
Recommended posting time: 8:00 AM ET Thursday

FIRST COMMENT (source link):
Tribal knowledge costs engineering teams 23 hours per developer per month in knowledge-seeking time (Glue, 2026).

---

DRAFT C
Pillar: Contrarian Reframe
Research source: Anthropic RCT via InfoQ (signals/daily/2026-03-27 ITEM 5), DEV Community Junior Developer Crisis (signals/daily/2026-04-03 Signal 1)
Hook strength: "Anthropic published data showing AI erodes debugging skills" is a named-source hook that creates immediate tension. The company selling AI admitting the downside.
Anti-slop checks: No em dashes. No "we" without referent. No self-referential processing. No emoji. Short declarative sentences.

---

LINKEDIN VERSION:

Anthropic, the company building Claude, published a study. AI-assisted engineers scored 17% lower on comprehension tests than engineers who coded by hand.

The steepest decline was in debugging.

Debugging is investigation. It's the skill that separates "I can write code" from "I can figure out why this broke at 2 AM."

AI coding tools are training a generation of engineers who ship faster and investigate slower. The fix gets easier. The diagnosis gets harder.

Support teams already spend 70% of every ticket on investigation. Now the engineers handling those tickets are losing the skill that investigation requires.

Faster code. Slower understanding. That's not a productivity gain.

When did your team last resolve a hard ticket without the senior engineer who "just knows"?

Hashtags: #EngineeringLeadership #SupportEngineering #AI
Recommended posting time: 8:00 AM ET Thursday

FIRST COMMENT (source link):
Source: Anthropic research on AI coding assistance and skill formation, covered by InfoQ (https://www.infoq.com/news/2026/02/ai-coding-skill-formation/)

---

## Recommendation

**Draft B is strongest.** The rewrite sharpens the reframe from "documentation treats knowledge as content" (abstract) to "a resolved ticket says closed but doesn't capture the reasoning path" (concrete, visual, immediately recognizable). Every VP Eng has seen this happen. The declarative close ("It's storing the wrong thing") lands as a verdict and differentiates from recent question closes. At ~130 words it's slightly over Contrarian Reframe range but earns the space. It also sets up the compounding context thesis without naming it. After Wednesday's agent-future post, this is the natural next beat: the investigation reasoning that current systems throw away.

Draft A is strong on data (three sources converge) but the "AI made toil worse" angle risks drifting into SRE/DevOps territory rather than support engineering.

Draft C has accuracy concerns. The Anthropic study measured 17 percentage points lower (not 17%), on mostly junior engineers learning a new library, with no statistical significance on speed. The generalization to support investigation is a stretch.
