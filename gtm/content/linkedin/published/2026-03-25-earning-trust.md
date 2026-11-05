---
date: 2026-03-25
platform: linkedin
pillar: build-in-public
angle: earning-trust-in-ai-investigation
research_source: Anthropic QCon London (theregister.com/2026/03/19), 01_unspoken_insights.md (Insight 3)
status: published
linkedin_analytics_export: SinglePostAnalytics_7442431337896087552.xlsx
impressions: 2194
reactions: 23
comments: 2
reposts: 0
saves: 0
sends: 0
engagements: 25
engagement_rate: 1.14
members_reached: 1250
profile_viewers: 23
followers_gained: 2
icp_engagers: 0
performance_tier: top
metrics_updated: 2026-03-30
metrics_note: |
  Single-post export (LinkedIn), ~1 week snapshot. Week's highest impressions and reach; strong profile views (23).
  Top companies: HighRadius (4%), Google (3%), Zaggle (3%), Prefr (2%), AWS (2%), Microsoft (2%), Amazon (2%), Oracle (1%), Atlassian (1%).
  ICP-adjacent titles: Software Engineer 24%, Engineering Manager 4%, Co-Founder 3%, Director of Engineering 2%, Software Engineering Manager 2%, Product Manager 2%.
  Seniority: Senior 39%, Entry 18%, Manager 10%, Director 10%, VP 6%, CXO 5%.
  Enterprise (10,001+): 33%. Mid-market (1,001-5,000): 16%.
  Geo: Bengaluru 26%, Hyderabad 22%, SF Bay Area 11%, Mumbai 5%, Seattle 3%, Delhi 3%, Chennai 2%, NYC 2%, Pune 2%.
  Industry: Software Development 38%, IT Services 24%, Technology/Internet 10%, Financial Services 9%.
  2 comments; 2 followers; 25 engagements.
first_comment: "Source: The Register's coverage of Anthropic's SRE team presenting at QCon London — https://www.theregister.com/2026/03/19/anthropic_claude_sre/"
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
