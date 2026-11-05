---
date: 2026-03-25
platform: linkedin
pillar: build-in-public
angle: earning-trust-in-ai-investigation
research_source: Anthropic QCon London (theregister.com/2026/03/19), 01_unspoken_insights.md (Insight 3)
status: draft
draft_label: A
---

Anthropic's own SRE team presented at QCon last week. Their finding: Claude is "fantastic for observation" but "constantly mistakes correlation for causation."

That sentence changed how we think about what we're building.

My cofounder and I are building an AI platform for support investigation — where engineers spend 70% of their time gathering context across fragmented tools before they can even start fixing.

The temptation is obvious. Promise full autonomy from day one. Ticket in, fix out, no human needed.

But a wrong diagnosis is worse than no diagnosis.

An engineer who follows a bad AI suggestion for 45 minutes hasn't just lost 45 minutes. They've been misdirected. Confidence in the tool drops. Confusion compounds in the ticket history. The next engineer who picks it up is worse off than if the AI had never been involved.

So we made a deliberate design choice. The AI investigates — gathers logs, traces code paths, surfaces prior tickets, maps deployment history. Everything that takes an engineer two hours to assemble, compressed to minutes.

Then it presents a hypothesis. Not a verdict. The engineer validates and decides.

Every resolved ticket makes the next hypothesis sharper. Eventually, confident enough to suggest the fix — with a PR ready for review.

Trust isn't declared. It's earned.

What's the most expensive AI mistake your team has encountered — not in dollars, but in misdirected effort?

---
Hashtags: #AI #EngineeringLeadership #SaaS
