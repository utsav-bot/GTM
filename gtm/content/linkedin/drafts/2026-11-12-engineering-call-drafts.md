---
date: 2026-11-12
platform: linkedin + x
source: BrassRing engineering call, 2026-11-06 (summary in docs/customer/customer-summaries.md). Anonymised: no company, no names.
hooks: #1 + #2 (Draft A), #3 (Draft B), #4 (Draft C)
rules_applied: story-first, one BuildWright mention max at the end, close on an answerable question with nothing after it, no lists, no links
status: draft
---

DRAFT A v3 (corrected after the AI DevCon context-engineering talk, 2026-11-12)
Pillar: Investigation Tax
Format: story (a scene from the call)
What changed from v2: "every session starts from zero" is no longer accurate. Coding assistants now carry memory between sessions (project files like CLAUDE.md, memory tools). The real gap is what that memory holds (the codebase, not each customer's setup) and that keeping memory right in production is the hard part (staleness, one customer's quirk learned as a rule for everyone). The build-vs-buy line now says that: writing memory is easy, keeping it right isn't.

---

LINKEDIN VERSION:

An engineering leader shared their screen on a call last week and walked us through their escalations.

Every ticket that reached engineering was investigated by an engineer. 100% of them.

Only 20% needed a code change.

The other 80% turned out to be configuration, data or a question. An engineer still had to dig through each one to find that out.

Their product has hundreds of settings, and each one combines with user privileges. So every ticket starts the same way. Someone opens the database and works out who the user is, what they're allowed to do and what's switched on for them.

The team did the sensible thing. They gave their engineers an AI coding assistant and pointed it at the tickets.

It helps with the code. It doesn't help with the 80%.

It has never seen production. It doesn't know how this customer is set up, or that the same symptom had a different cause at the customer next door. Whatever it remembers between sessions is what someone wrote down for it about the codebase. Nobody writes down which setting broke which customer last Tuesday.

A team could build that memory. Writing it is the easy part. Keeping it right is the hard part. Entries go stale when the code changes. One customer's quirk gets learned as a rule for everyone.

That's what BuildWright is built to hold, one customer at a time.

How many of last month's escalations to your engineers needed no code at all?

Recommended posting time: Tuesday 8:30 AM IST

---

X VERSION:

Every escalated ticket gets an engineer. Only 20% need code.

The AI coding assistant remembers the codebase. It doesn't remember which setting broke which customer, and keeping that memory right is the hard part.

---

DRAFT A v2 (superseded: "every session starts from zero" is outdated)
Pillar: Investigation Tax
Format: story (a scene from the call)
Hook strength: a screen-share moment and a split a VP Engineering will check against their own queue. The build-vs-buy point arrives as respect for what the team did, then what it can't do.

---

LINKEDIN VERSION:

An engineering leader shared their screen on a call last week and walked us through their escalations.

Every ticket that reached engineering was investigated by an engineer. 100% of them.

Only 20% needed a code change.

The other 80% turned out to be configuration, data or a question. An engineer still had to dig through each one to find that out.

Their product has hundreds of settings, and each one combines with user privileges. So every ticket starts the same way. Someone opens the database and works out who the user is, what they're allowed to do and what's switched on for them.

The team did the sensible thing. They gave their engineers an AI coding assistant and pointed it at the tickets.

It helps with the code. It doesn't help with the 80%.

It has never seen production. It doesn't know how this customer is set up, or that the same symptom had a different cause at the customer next door. And every session starts from zero. What an engineer worked out on Monday is gone by Tuesday.

That's the part a team can't build in a weekend. Not the AI. The memory of how every customer is configured and which settings caused which failures, kept and growing with every ticket.

That's what BuildWright is built to hold.

How many of last month's escalations to your engineers needed no code at all?

Recommended posting time: Tuesday 8:30 AM IST

---

X VERSION:

Every escalated ticket gets an engineer. Only 20% need code.

The AI coding assistant helps with the 20%. For the other 80% it has no production data, no customer context, and every session starts from zero.

---

DRAFT A v1 (superseded)

LINKEDIN VERSION:

An engineering leader shared their screen on a call last week and read out two numbers.

About 100 tickets had reached their engineering team.
About 20 of them needed a code change.

The other 80 turned out to be configuration, data or a question. An engineer still had to investigate every one of them to find that out.

Their product has around 250 settings, and each one combines with user privileges. So every ticket starts the same way. Someone opens the database and works out who the user is, what they're allowed to do and what's switched on for them.

The team already uses AI on tickets. It reads the code and the schema.

It has never seen production.

That's where most of those 80 answers were. Not in the code, but in one customer's setup. A coding assistant can't find what it was never allowed to see.

That gap is what BuildWright is built for.

How many of last month's escalations to your engineers turned out to need no code at all?

Recommended posting time: Tuesday 8:30 AM IST

---

X VERSION:

100 tickets reached engineering. 20 needed code.

The AI the team uses reads code. It has never seen production, which is where the other 80 answers were.

---

DRAFT B
Pillar: Practitioner Pain
Format: story (one fix's journey)
Hook strength: a time gap anyone who has shipped enterprise software has felt.

---

LINKEDIN VERSION:

A fix that takes an afternoon can reach the customer nine weeks later.

An engineering team walked my co-founder and me through their release path last week. A four-week sprint. Four weeks soaking in QA. One week in staging. Then production, in two regions.

None of that is careless. Their product runs inside large enterprises, with hundreds of settings per customer. A change for one customer can quietly break another. The soak is there because regressions are real.

But it changes what a wrong diagnosis costs.

If the first guess is wrong, the team doesn't lose an hour. They lose a release. The customer waits another cycle, and the next fix starts from scratch.

So the investigation before the fix is the most expensive part of that ticket. Not because it's slow. Because a mistake there rides the release train for nine weeks.

What's the longest a fix of yours has sat waiting for a release?

Recommended posting time: Thursday 8:30 AM IST

---

X VERSION:

A fix that takes an afternoon can reach the customer nine weeks later.

When the release train is that long, a wrong diagnosis doesn't cost an hour. It costs a cycle.

---

DRAFT C
Pillar: Build-in-Public
Format: story (a question we didn't answer well)
Hook strength: honest, slightly unflattering, and it puts the reader in the buyer's seat.

---

LINKEDIN VERSION:

An engineer on a prospect call asked the question every AI support vendor should answer first.

Who checks the AI's answer?

We had just shown a full diagnosis. The root cause, the database queries behind it, the code path and the evidence.

The engineer's point was simple. Their frontline support team can't verify any of that. So engineering would still have to read every diagnosis before it went anywhere.

Our first answer on that call wasn't good enough.

Here's the answer now. Start where the reader can judge the work. That's the tickets already escalated to engineering. An engineer can tell a good diagnosis from a bad one in minutes.

Support and customer success teams come next, once the system has learned the product and each customer's setup well enough to earn their trust.

When your team rolled out a new tool, who did you trust to check it first?

Recommended posting time: Wednesday 8:30 AM IST

---

X VERSION:

"Who checks the AI's answer?"

Start where the reader can judge it: tickets already escalated to engineering. Frontline teams come once the system has earned it.

---

STRONGEST: Draft A. It's a scene with numbers a VP Engineering will immediately test against their own queue, it lands the one point that separates BuildWright from the coding assistants every team already has, and the closing question is one they can answer from last month's data.

ACCURACY CHECK
- Numbers are from the prospect's screen-share, rounded (~100 escalated, ~20 code fixes, ~250 settings). Period not stated on the call, so the draft says "about" and doesn't name one.
- "Nine weeks": four-week sprint + four weeks QA + one week staging, as described on the call. "Can reach" signals the upper end, not every fix.
- "An afternoon" is illustrative, framed as "can".
- No company or person named. No verbatim quotes.
- The AI tool is described, not named (the team uses Claude Code).

CAUTION
- The prospect's VP Product Engineering will recognise their own numbers (Draft A) and release process (Draft B). A one-line heads-up before posting keeps the relationship clean.
- Draft C admits a weak moment from the call. It's written as "our first answer", not about Pochadri.
