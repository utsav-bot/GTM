---
date: 2026-11-05
date_note: approximate (LinkedIn showed "1w" on 2026-11-12). Exact date not needed.
platform: linkedin
author: Pochadri Ariga (co-founder, BuildWright)
pillar: build-in-public
angle: agent-loop-reliability (8 engineering lessons from running agents live on customer tickets)
research_source: question in a CTO group; BuildWright production learnings
status: published
impressions:
reactions: 8
comments: 3
reposts: 1
engagements: 12
engagement_rate:
icp_engagers:
performance_tier: pending (impressions not captured)
metrics_as_of: 2026-11-12
---

Someone in a CTO group asked: if your AI agent takes sensitive actions, what does reliability mean inside the agent loop - the cycle where the model thinks, calls a tool, reads the result, and repeats?

We build BuildWright, a platform where agents pick up production issues, investigate across code, logs, and databases, and open fixes. Currently running live on customer tickets. Here is what we learned along the way.

1. Know every way a turn can end. A turn doesn't only end with a good answer. It can also end with an error, a timeout, a hit limit, a cancel, or a wait for approval. Name each of these and handle them intentionally, so nothing slips through as a normal reply.

2. Undoing the conversation does not undo the action. If a failed turn is retried, any action it already took happens again. Key each action on its intent, so a repeat is recognised and skipped.

3. Pin each run to the state it is acting on. Decide up front which data, config, and policy apply, record them, and keep every step on that snapshot, so the world can't shift underneath a run halfway through. For us, that means the code version the customer is actually running. An answer that is right for the latest code can be wrong for them

4. Limits written in the prompt do not hold. We said at most 3 code searches and saw more than 60. Enforce limits in code, so the tool itself refuses once the limit is reached.

5. Sort actions by whether they can be undone. Undoable actions run on their own. The rest wait for human approval that survives a restart.

6. Make the agent earn autonomy. It goes from draft-only to human-approved to running on its own, and automatically drops back after a failure.

7. Treat everything the model reads as untrusted. Any ticket can say "ignore your instructions". The model passes IDs, and the tools look up the real data.

8. Decide in advance what each safety check does when it breaks. For us, quality checks let the reply through, and safety checks hold it back. We found places where nobody had made that choice on purpose.

What else have you run into? I'd especially like to hear about failures that only showed up in production.
