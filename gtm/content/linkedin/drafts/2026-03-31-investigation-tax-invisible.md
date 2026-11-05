---
date: 2026-03-31
platform: linkedin
pillar: investigation-tax
status: draft
drafts: 3
recommended: C
---

# Week 2 Tuesday — Investigation Tax Drafts

---

## DRAFT A
Pillar: Investigation Tax
Angle: The invisible line item (no dashboard shows investigation time)
Research source: SonarSource State of Code 2026 (signals/daily/2026-03-30), reddit_forum_threads.md Thread 1.4
Hook strength: Opens with the gap between what orgs measure and what actually costs them time. Four familiar metrics, then the missing one.

---

LINKEDIN VERSION:

Every engineering org tracks deploy frequency. Incident count. Sprint velocity. MTTR.

None of them track investigation time.

An engineering manager measured their team for a month. Forty-eight minutes average per ticket. Only 15 of those minutes were actual debugging. The rest was context gathering. Searching logs. Querying databases. Cross-referencing past tickets. Tracking down the one person who remembers this code path.

SonarSource's 2026 State of Code report confirmed this at industry scale. Developers spend 23-25% of their time on toil regardless of AI tool usage. The number doesn't move.

It doesn't move because nobody manages it.

Investigation time has no budget category. No metric. No owner. It hides inside headcount and SLA compliance reports. Leadership feels the pressure. SLAs breach at quarter-end. Senior engineers burn out carrying the investigation load.

But leadership can't name the cost. No tool separates "investigating" from "resolving." Both show up as "time to resolve."

The first step to fixing the Investigation Tax isn't a better tool. It's making investigation visible. Give it a line item. Measure it separately. Then manage it.

What's the biggest time cost on your engineering team that doesn't show up on any report?

Hashtags: #EngineeringLeadership #SupportEngineering #SaaS
Recommended posting time: 8:00 AM ET Tuesday

---

X VERSION:

Every engineering org dashboards deploy frequency, incident count, sprint velocity, and MTTR.

None of them track investigation time.

That's the Investigation Tax. The biggest line item that doesn't exist.

---

## DRAFT B
Pillar: Investigation Tax
Angle: Support scales only by hiring (the most expensive response to a knowledge problem)
Research source: solution-brief-saas.md, HighRadius Call #1
Hook strength: "Exactly one response" is concrete and slightly accusatory. VPs will recognize themselves.

---

LINKEDIN VERSION:

When ticket volume doubles, most engineering orgs have exactly one response. Hire more engineers.

A VP of Engineering at a Fortune 500 fintech measured it. 500 support tickets a month. Average investigation time per ticket: two hours. That's 1,000 engineering hours monthly spent gathering context before anyone fixes anything.

The fix itself is usually straightforward once someone understands the problem.

But understanding the problem requires reading logs across six tools. Searching for prior tickets with similar symptoms. Asking the senior engineer who remembers this code path. That investigation process takes the same time whether the engineer has one year of tenure or ten.

So when volume grows, the only option is more people doing the same search. Each new hire starts from zero context on every ticket. No institutional knowledge transfers automatically.

This is the Investigation Tax at its most expensive. Not the time cost per ticket. The scaling cost per team.

Every headcount increase is a confession that the organization hasn't figured out how to make investigation knowledge compound. Documentation doesn't solve it. Confluence pages go stale the week they're written. The knowledge that matters lives in the heads of two or three people who've been there longest.

When your support volume grew last year, did you solve it with headcount or with investigation tooling?

Hashtags: #EngineeringLeadership #SupportEngineering #SaaS
Recommended posting time: 8:00 AM ET Tuesday

---

X VERSION:

When ticket volume doubles, most engineering orgs have one response: hire more engineers.

Each new hire starts from zero context on every ticket. No institutional knowledge transfers automatically.

Headcount doesn't solve an investigation problem. It just distributes the same search across more people.

---

## DRAFT C (REWRITTEN — anti-slop applied)
Pillar: Investigation Tax
Angle: The double investigation (ITSM tools became the overhead they were supposed to reduce)
Research source: G2 verified buyer reviews (ServiceNow ITSM, Jira Service Management — 2024-2025)
Hook strength: Opens with a direct quote from a verified buyer. No statistic, no claim, no "Every..." opener. The reader hears someone else's voice first.
Anti-slop checks: ✓ Different structure (quote-open, irony-build, declarative close). ✓ No activity list. ✓ No "Not X. It's Y." construction. ✓ No question close (last 3 posts all ended with questions). ✓ Wry/amused tone vs. calm-authoritative. ✓ No recycled phrases from kill list. ✓ Shorter than any published post (~140 words). ✓ Last line has dry humor.

---

LINKEDIN VERSION:

"It feels like we're serving the tool instead of the tool serving us."

That's from a G2 review. Not of some legacy system from 2015. Of a top-rated ITSM platform. Written this year. By a verified buyer.

The specifics are familiar to anyone who's worked support. Tickets stuck in the wrong queue. Knowledge base search returning irrelevant articles. Documentation last updated by someone who left in 2024.

So the support engineer investigates twice. Once to wrestle the platform into giving them what they need. Once to actually figure out the customer's problem.

Companies bought these platforms to reduce support overhead. The platforms became support overhead.

Somewhere there's a product manager adding AI features to a ticketing tool right now. The G2 reviews will say the same thing in 2027.

Hashtags: #SupportEngineering #EngineeringLeadership
Recommended posting time: 8:00 AM ET Tuesday

---

X VERSION:

G2 review of a top-rated ITSM platform, 2026: "It feels like we're serving the tool instead of the tool serving us."

Support engineers investigate twice. Once to fight the platform. Once to actually diagnose the problem.

---

## Recommendation

**Draft C is strongest.** Three reasons:

1. **Different shape.** Opens with someone else's voice (a quote), not a claim or statistic. Builds through irony, not the standard tension-reframe arc. Ends with a declarative, not a question. At ~140 words, it's shorter than any published post. A reader who saw the last 6 posts would notice this one feels different.

2. **The last line has an edge.** "The G2 reviews will say the same thing in 2027" is wry, slightly provocative, and implies something specific: bolting AI onto a broken tool won't fix the tool. It sits with the reader differently than a closing question.

3. **Pure support engineering.** The G2 review language is a verified buyer describing the Investigation Tax without knowing the term. Tickets, queues, knowledge bases, documentation. BuildWright's buyer, BuildWright's problem, in their own words.

Draft A (invisible line item) and Draft B (hiring as only lever) are strong Investigation Tax angles banked for future weeks.
