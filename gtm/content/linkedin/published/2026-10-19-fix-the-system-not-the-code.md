---
date: 2026-10-19
date_note: approximate (LinkedIn showed "1mo" on 2026-11-12). Exact date not needed.
platform: linkedin
pillar: contrarian-reframe
angle: fix-the-system-not-the-code
research_source: founder thesis; BuildWright internal measurement (after learning a resolution, relevant material found on the next similar case roughly tripled; 4 unrelated control cases showed no spillover)
status: published
impressions: 1853
members_reached: 1107
in_network: 50%
out_of_network: 50%
profile_viewers: 9
followers_gained: 1
reactions: 28
comments: 1
reposts: 1
saves: 0
sends: 0
engagements: 30
engagement_rate: 1.62%
icp_engagers:
performance_tier: average
metrics_as_of: 2026-11-12
---

Engineers are not paid to write code anymore.

The job is now making AI write the code, reviewing what comes back, and fixing anything that went wrong. That last part carries all the value.

When the model produces a wrong function, an engineer has 2 ways to respond. The quick one is to fix the function and move on. The other is to ask what made the model produce that output such as:

Was it missing context?
Was this instruction ever written down?
Were the examples conflicting?

If you correct this, the next 100 outputs come back better. Fixing the code is linear work while fixing the system that produced the code compounds.

Think about how you would handle it with a person. When a new hire ships a broken function in week 2, you tell them what they missed and where to look next time. You do not rewrite their work everyday for a year and wonder why they never improved.

We measured this at BuildWright. After the system learned the resolution to a case, the amount of relevant material it could find on the next similar case roughly tripled, and 4 unrelated control cases confirmed it did not start dragging that knowledge into every ticket.

Doing this properly requires 2 things first:

1. Corrections must be recorded as changes across the system and not to individual tickets.

2. The output must be reviewed by senior people on a fixed schedule.

It is too early for this to be a named skill or for training around this to emerge. Chances are, there are already people in your organization doing this and once you find them, your productivity story for the next 5 years starts to change.
