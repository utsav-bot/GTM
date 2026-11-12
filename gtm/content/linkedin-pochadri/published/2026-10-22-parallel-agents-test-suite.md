---
date: 2026-10-22
date_note: approximate (LinkedIn showed "3w" on 2026-11-12). Exact date not needed.
platform: linkedin
author: Pochadri Ariga (co-founder, BuildWright)
pillar: build-in-public
angle: parallel-agents-test-suite (the bottleneck moved from writing code to running tests)
research_source: BuildWright engineering (test suite: 25,000 backend unit, 4,000 UI unit, 4,200 integration, 700 Playwright; 90+ min full run cut to 7 min at $0.25 with AWS Spot Instances)
status: published
impressions:
reactions: 21
comments: 2
reposts: 0
engagements: 23
engagement_rate:
icp_engagers:
performance_tier: pending (impressions not captured)
metrics_as_of: 2026-11-12
---

One problem we have with parallel development using multiple agents on the laptop is the time it takes to run the full test suite on a sufficiently large project with multiple sessions competing for hardware resources.

To run the full suite of 25000 backend unit tests, 4000 UI unit tests, 4200 integration tests, and 700 Playwright tests took more than 90 minutes. One big feature would trigger atleast 3-4 full runs and no small feature can go in without a full test run however confident we are with PR review.

We solved it by using AWS Spot Instances to run tests in parallel. One full test run now takes 7 minutes and costs us 0.25$.

We explored Claude Cloud sessions but realized the cost would be too high. GitHub Actions was also cost-prohibitive, around 8-10 times costlier compared to AWS Spot Instances.

The bottlenecks are shifting, and the game is to identify those bottlenecks and solve for them.
