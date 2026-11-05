# The Investigation Tax

## Your Best Engineers Spend Most of Their Time Searching Not Solving

**Prepared by:** BuildWright Technologies Pvt. Limited
**Date:** March 2026
**Classification:** Confidential

---

## 1. The Problem You Can't See on a Dashboard

Your support engineers spend **70% of every ticket's resolution time on investigation** and not fixing.

That means for every support ticket, your L1/L2/L3 engineers are querying databases, tracing code, searching logs, cross-referencing past tickets, and correlating events across 6 or more tools before they even understand what's wrong. The fix itself is often straightforward once the root cause is identified.

No dashboard shows this. There's no budget line item called "investigation waste." It hides inside engineering headcount, SLA compliance reports, and sprint velocity metrics. But the cost is real.

### The Math at 500 Tickets/Month

| Metric | Value |
|--------|-------|
| Monthly L1/L2/L3 tickets | 500 |
| Average investigation time per ticket | 2 hours |
| Monthly engineering hours on investigation | 1000 hours |
| Engineer cost (fully loaded) | $25/hour |
| **Monthly cost of investigation** | **$25,000** |
| **Annual cost of investigation** | **$300,000** |

**The formula is simple — plug in your own numbers:**

> Monthly investigation cost = Tickets/month x 2 hours x (your engineer hourly rate)

### This Is Not Speculation

The 70/30 investigation-to-fix split has been independently confirmed by:

- **Two enterprise design partners** — a VP of Engineering at a Fortune 500 fintech company and a Customer Success Sr. Director at a $300M+ contract lifecycle management company both measured investigation at ~70% of total resolution time across thousands of tickets per month.
- **Stripe's Developer Coefficient** — engineers spend 42% of their time (17.3 hours/week) on maintenance and debugging, the largest single category of engineering effort.
- **Cambridge University / Undo research** — 41% of developers cite bug reproduction as the #1 barrier to faster resolution. Average failure resolution: 13 hours.
- **Practitioner measurement** — an engineering manager tracking their team found only 15 of 48 minutes in mean time to resolution was actual debugging. The rest was context gathering.

### The Costs You Don't Measure

The direct investigation cost is quantifiable. The second-order costs are harder to measure but often larger:

- **Engineering velocity lost** — your best engineers are debugging support tickets instead of shipping features. Every hour of investigation is an hour not spent on the product.
- **Knowledge concentration risk** — in most support organizations, 2-3 senior engineers carry the entire codebase in their heads. They are informal single points of failure. What happens when one leaves?
- **Support scales only by hiring** — without investigation automation, every increase in ticket volume requires a proportional increase in headcount. This is the most expensive way to grow.
- **Engineer burnout and attrition** — support investigation is repetitive, fragmented, and often thankless. Support-heavy engineering roles have among the highest turnover rates in the industry.
- **Customer NPS erosion** — slow investigations mean slow resolutions. Customers don't see your engineers working hard; they see an SLA clock ticking.

---

## 2. What BuildWright Delivers

**BuildWright does the investigation. Your engineers do the fixing.**

Every ticket that arrives in your ticketing system is automatically assigned to BuildWright. BuildWright investigates — tracing the relevant code, correlating logs, searching past resolutions — and posts a complete root cause analysis with fix recommendations directly as a comment on the ticket. Your engineering team opens the ticket and the investigation is already done.

If the engineer needs more depth, they reassign the ticket back to BuildWright with additional context. BuildWright iterates — like working with a colleague who happens to have read every line of your codebase.

### What Changes (Outcomes at 500 tickets/month)

| Metric | Target (Week 4) | Target (Month 3) |
|--------|-----------------|-------------------|
| Investigation time per ticket | Under 5 minutes (from 2 hours min) | Under 2 minutes |
| Automated diagnosis rate | 60%+ | 80%+ |
| Engineering hours saved per month | 600 hrs | 800 hours |
| Monthly savings (Direct) | **$15,000+** | **$20,000+** |

Quality improves continuously. Every ticket BuildWright investigates produces an investigation trace: what evidence was gathered, what hypotheses were tested, what was ruled out, what led to the root cause. These traces compound into a context graph — a living record of how your organization's software actually breaks and how investigations resolve. Month 6 is measurably faster than Month 1 because the platform has searchable precedent from thousands of prior investigations.

This is not just accumulated data. It is institutional investigation intelligence that persists when engineers leave, transfers when teams change, and gets smarter with every ticket. Enterprise software has always captured what changed. BuildWright captures why.

### The Safety Guarantee

BuildWright is **diagnosis-only**. It never executes changes to your databases, code, or configuration. No database writes. No code deployments. No production modifications. All actions remain under your engineers' control.

This is not a matter of roadmap maturity. It is an architectural decision. Investigation and execution are fundamentally different trust domains, and BuildWright stays on the investigation side.

---

## 3. How It Works

### The Workflow

```
1. The ticket arrives in your ticketing system (Jira, Linear, etc.)
   ↓
2. Automation rule assigns the ticket to BuildWright
   ↓
3. BuildWright investigates (automatic, 2-5 minutes)
   - Routes to correct codebase version and customer context
   - Queries your databases (constructs the queries to be executed. Need DB metadata)
   - Traces the relevant code paths
   - Correlates logs and events across your observability stack
   - Searches past resolutions for similar patterns
   ↓
4. Diagnosis posted as a structured comment on the ticket
   - Root cause analysis with evidence
   - Query results, code excerpts, log correlations
   - Recommended fix actions
   ↓
5. Your engineer reviews and acts
   - Reads the diagnosis in their normal workflow
   - Executes the fix
   - If more investigation needed: adds context, reassigns to BuildWright
```

No new tools. No new dashboards. No new processes. The diagnosis appears in the ticketing system your engineers already use, as a comment on the ticket they're already working.

### The Agent Pipeline

BuildWright operates a 6-stage agent pipeline, each with safety guardrails:

| Stage | What It Does | Guardrails |
|-------|-------------|------------|
| **Ticket Router** | Identifies customer, product, priority; loads correct credentials and knowledge base | 10-second timeout |
| **Context Gatherer** | Extracts key entities from ticket (error messages, IDs, timestamps) | Structured extraction only |
| **Database Query** | Constructs the queries to be executed based on the database metadata | Query construction only |
| **Code Trace** | Searches repositories, identifies relevant code paths, summarizes logic | Read-only clone access |
| **Log Correlator** | Queries observability stack, correlates events across services | Time-windowed queries, API rate limits |
| **Diagnosis Synthesizer** | Combines findings into root cause analysis with fix recommendations | Confidence scoring, evidence linking |

### The Re-Investigation Loop

Your engineers can ask BuildWright to dig deeper at any point:

> *"We found additional logs in the gateway service. Can you re-correlate with your earlier findings?"*

BuildWright loads its previous analysis, incorporates the new context, re-runs the relevant agents, and posts an updated diagnosis. Multiple rounds for complex cases — just like working with a colleague.

### When Confidence Is Low

When BuildWright cannot reach sufficient confidence, it doesn't guess. It:

- Posts its partial findings with an explicit **"Manual Review Recommended"** flag
- Shows detailed reasoning for why confidence is low
- Requests the engineer to provide additional context or take over

This prevents bad diagnoses from reaching the team. An investigation tool that sends engineers down the wrong path during a 4-hour SLA window is worse than no tool at all. BuildWright is built with this constraint at its core.

---

## 4. The Economics

### Side-by-Side at Three Volumes

| | 500/month | 1,000/month | 2,000/month |
|--|-----------|-------------|-------------|
| **Current investigation cost** | $25,000/mo | $50,000/mo | $100,000/mo |
| **Monthly savings (80% automation)** | $20,000 | $40,000 | $80,000 |

**Assumptions:** $25/hour fully loaded engineer cost, 2 hours average investigation time per ticket, 80% automated diagnosis rate at Month 3 steady state.

### What the Numbers Mean

- **Pricing is covered in a separate proposal.**
- **No infrastructure costs.** BuildWright is fully hosted — there is no hardware to provision, no clusters to manage, no LLM API bills to worry about.

---

## 5. Getting Started

### How BuildWright Is Hosted

BuildWright is a **fully managed, multi-tenant SaaS platform**. There is no infrastructure to provision. Your data is logically isolated and never shared or accessible across tenants.

### Integration Requirements

Connect four systems and BuildWright is operational. Each integration uses standard OAuth or API tokens — no agents to install, no network changes required.

| Integration | What to Connect | What BuildWright Does With It |
|-------------|----------------|-------------------------------|
| **Source code** | GitHub, GitLab, or Bitbucket | Traces relevant code paths, identifies root cause in your codebase (read-only OAuth) |
| **Ticketing** | Jira or Linear | Receives tickets, posts diagnosis as comments, handles re-investigation loops |
| **Observability** | HyperDX or compatible platform | Correlates logs, traces, and events across services during investigation |
| **Communication** | Slack or similar | Notifies engineers of completed diagnoses, supports conversational follow-ups |

### Timeline

**Up and running in days, not weeks.**

- **Day 1:** Connect your integrations (source code, ticketing, observability, Slack). BuildWright indexes your codebase and seeds the knowledge base.
- **Day 2:** First automated diagnoses on live tickets. Your engineers review and provide feedback.
- **Week 1:** BuildWright is processing your full ticket volume. Knowledge base growing with every resolved ticket.
- **Week 2:** Diagnosis accuracy stabilizing. Baseline KPIs confirmed.

Your engineers' workflow doesn't change. Diagnoses appear as comments on tickets they're already working on. No new tools to learn. No new processes to adopt.

### Data Security

- **Tenant isolation:** Your data is logically separated — never shared, never accessible to other tenants
- **Encrypted:** At rest (AES-256) and in transit (TLS 1.2+)
- **OAuth-based access:** BuildWright connects to your systems via standard OAuth grants — no passwords stored
- **Diagnosis-only:** Read-only access to all connected systems — no write capability, no production modifications
- **Audit trail:** Every data access, API call, and diagnosis logged with timestamp and scope

---

## 6. Why Not Just Use an AI Coding Tool?

Your engineers already use Cursor, GitHub Copilot, or another AI-assisted IDE. A reasonable question: *"Why can't they just investigate tickets with the tools they already have?"*

They can — for one ticket, in one session. An engineer can point their AI IDE at a bug, connect it to your database and log system via MCP, and get a reasonable investigation. For a single issue, it works.

Here's what it can't do:

| Capability | AI IDE (Cursor, Kiro, Copilot) | BuildWright |
|---|---|---|
| Investigate one ticket | Yes | Yes |
| Remember what it learned from the last 500 tickets | No — every session starts from zero | Yes — episodic memory compounds |
| Know which engineer fixed the same issue last quarter | No | Yes — resolution patterns are encoded |
| Automatically map your service dependencies | No | Yes — knowledge graph builds from investigations |
| Process 3,000 tickets/month without manual triggering | No — requires an engineer to initiate each one | Yes — automation rule assigns every ticket |
| Prioritize by SLA, route by service area, run in parallel | No — one engineer, one task, one session | Yes — queue-level orchestration |
| Get faster at investigation over time | No — the IDE doesn't learn across sessions | Yes — Month 6 is measurably faster than Month 1 |
| Retain institutional knowledge when an engineer leaves | No — the knowledge is in the engineer's head | Yes — the knowledge is in the platform |

The difference is between a tool and a platform. A tool helps one person investigate one problem. A platform makes investigation compound across thousands of tickets — and the intelligence persists when people leave.

Your AI IDE helps engineers write code faster. BuildWright helps your support organization investigate faster. They solve different problems in different workflows.

### Why Can't ServiceNow or PagerDuty Add This?

Incumbents store current state. ServiceNow knows what the ticket looks like now. PagerDuty knows what alert fired. Neither captures the investigation reasoning that connected the alert to the root cause — which logs were checked, which hypotheses were ruled out, which code paths mattered. By the time a decision lands as "resolved" in a system of record, the why is gone.

BuildWright sits in the investigation path. It sees the full context at decision time — what inputs were gathered, what was evaluated, what was ruled out — because it is executing the investigation. That's the difference between a system that records outcomes and a system that captures reasoning. Incumbents can make their data more accessible, but they cannot insert themselves into an investigation workflow they were never part of.

---

## 7. Next Steps

### Calculate Your Investigation Cost

We offer a **30-minute investigation cost assessment** — no commitment, no procurement. We'll work through:

- [ ] Your current ticket volume and average investigation time
- [ ] Your integration landscape (ticketing, code, observability, communication)
- [ ] Projected savings and payback timeline
- [ ] How to start a pilot

The assessment is straightforward: if the math works, we'll discuss a pilot. If it doesn't, you'll have a useful model for understanding where your support engineering time goes.

### Contact

**BuildWright Technologies Pvt. Limited**
Email: srikanth@buildwright.ai

---

*BuildWright Technologies Pvt. Limited — Confidential*
