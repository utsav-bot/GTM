# The Investigation Tax

## Why Your Best Engineers Spend Most of Their Time Searching — Not Solving

**Prepared by:** BuildWright Technologies Pvt. Limited
**Date:** March 2026
**Classification:** Confidential

---

## 1. The Problem You Can't See on a Dashboard

Your support engineers spend **70% of every ticket's resolution time on investigation** — not fixing.

That means for every support ticket, your L2/L3 engineers are querying databases, tracing code, searching logs, cross-referencing past tickets, and correlating events across 6 or more tools before they even understand what's wrong. The fix itself is often straightforward once the root cause is identified.

No dashboard shows this. There's no budget line item called "investigation waste." It hides inside engineering headcount, SLA compliance reports, and sprint velocity metrics. But the cost is real.

### The Math at 500 Tickets/Month

| Metric | Value |
|--------|-------|
| Monthly L2/L3 tickets | 500 |
| Average investigation time per ticket | ~45 minutes |
| Monthly engineering hours on investigation | 375 hours |
| Engineer cost (fully loaded) | $75/hour |
| **Monthly cost of investigation** | **$28,125** |
| **Annual cost of investigation** | **$337,500** |

**The formula is simple — plug in your own numbers:**

> Monthly investigation cost = Tickets/month x 45 min x (your engineer hourly rate)

### This Is Not Speculation

The 70/30 investigation-to-fix split has been independently confirmed by:

- **Two enterprise design partners** — a VP of Engineering at a Fortune 500 fintech company and an Engineering Manager at a $300M+ contract lifecycle management company both measured investigation at ~70% of total resolution time across thousands of tickets per month.
- **Stripe's Developer Coefficient** — engineers spend 42% of their time (17.3 hours/week) on maintenance and debugging, the largest single category of engineering effort.
- **Cambridge University / Undo research** — 41% of developers cite bug reproduction as the #1 barrier to faster resolution. Average failure resolution: 13 hours.
- **Practitioner measurement** — an engineering manager tracking their team found only 15 of 48 minutes in mean time to resolution was actual debugging. The rest was context gathering.

### The Costs You Don't Measure

The direct investigation cost is quantifiable. The second-order costs are harder to measure but often larger:

- **Engineering velocity lost** — your best engineers are debugging support tickets instead of shipping features. Every hour on investigation is an hour not spent on product.
- **Knowledge concentration risk** — in most support organizations, 2-3 senior engineers carry the entire codebase in their heads. They are informal single points of failure. What happens when one leaves?
- **Support scales only by hiring** — without investigation automation, every increase in ticket volume requires a proportional increase in headcount. This is the most expensive way to grow.
- **Engineer burnout and attrition** — support investigation is repetitive, fragmented, and often thankless. Support-heavy engineering roles have among the highest turnover rates in the industry.
- **Customer NPS erosion** — slow investigations mean slow resolutions. Customers don't see your engineers working hard; they see an SLA clock ticking.

---

## 2. What BuildWright Delivers

**BuildWright does the investigation. Your engineers do the fixing.**

Every ticket that arrives in your ticketing system is automatically assigned to BuildWright. BuildWright investigates — querying your databases, tracing the relevant code, correlating logs, searching past resolutions — and posts a complete root cause analysis with fix recommendations directly as a comment on the ticket. Your engineering team opens the ticket and the investigation is already done.

If the engineer needs more depth, they reassign the ticket back to BuildWright with additional context. BuildWright iterates — like working with a colleague who happens to have read every line of your codebase.

### What Changes

| Metric | Target (Week 8) | Target (Month 6) |
|--------|-----------------|-------------------|
| Investigation time per ticket | Under 5 minutes (from 45 min) | Under 2 minutes |
| Automated diagnosis rate | 60%+ | 80%+ |
| Diagnosis accuracy (engineer-verified) | 75%+ | 80%+ |
| Engineering hours saved per month | 200+ hours | 267+ hours |
| Monthly savings | **$15,000+** | **$20,000+** |

Quality improves continuously. BuildWright's knowledge base grows from every resolved ticket — patterns, resolutions, and investigation paths accumulate into institutional intelligence that never leaves.

### The Safety Guarantee

BuildWright is **diagnosis-only**. It never executes changes to your databases, code, or configuration. No database writes. No code deployments. No production modifications. All actions remain under your engineers' control.

This is not a matter of roadmap maturity. It is an architectural decision. Investigation and execution are fundamentally different trust domains, and BuildWright stays on the investigation side.

---

## 3. How It Works

### The Workflow

```
1. Ticket arrives in your ticketing system (Jira, ServiceNow, etc.)
   ↓
2. Automation rule assigns the ticket to BuildWright
   ↓
3. BuildWright investigates (automatic, 2-5 minutes)
   - Routes to correct codebase version and customer context
   - Queries your databases (read-only, with timeouts and row limits)
   - Traces the relevant code paths
   - Correlates logs and events across your observability stack
   - Searches past resolutions for similar patterns
   ↓
4. Diagnosis posted as a structured comment on the ticket
   - Root cause analysis with evidence
   - Query results, code excerpts, log correlations
   - Recommended fix actions
   - Confidence level (0-100%)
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
| **Database Query** | Formulates and executes read-only queries against your databases | Read-only user, 30-sec timeout, 1000-row limit |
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
| **Current investigation cost** | $28,125/mo | $56,250/mo | $112,500/mo |
| **BuildWright infrastructure + LLM** | $1,410/mo | $2,279/mo | $3,620/mo |
| **Monthly savings (80% automation)** | $20,000 | $40,000 | $80,000 |
| **Net monthly savings** | **$18,590** | **$37,721** | **$76,380** |
| **Annual net savings** | **$223,080** | **$452,652** | **$916,560** |
| Infrastructure as % of savings | 7% | 6% | 5% |

**Assumptions:** $75/hour fully loaded engineer cost, 45-minute average investigation time per ticket, 80% automated diagnosis rate at Month 6 steady state, 40 minutes saved per diagnosed ticket.

### What the Numbers Mean

- **Infrastructure cost scales sub-linearly with volume.** The economics improve as your ticket volume grows — the fixed cost base (database, compute, networking) is amortized across more tickets.
- **Payback period: under 1 month** at every volume tier. BuildWright's monthly infrastructure cost is 5-7% of the savings it generates.
- **LLM cost per ticket: ~$0.09.** At 500 tickets/month, the entire LLM API cost is $45/month.
- **BuildWright license pricing** is provided in a separate commercial proposal tailored to your deployment.

---

## 5. What Your Team Provides

### Deployment Model

BuildWright deploys as a **single-tenant instance within your AWS account**. No data leaves your environment except outbound LLM API calls through your NAT gateway. Your infrastructure, your security perimeter, your compliance boundary.

### Prerequisites

| Item | Your Team | What's Needed |
|------|-----------|---------------|
| **Cloud infrastructure** | DevOps | VPC, subnets, compute (ECS or K8s), database (PostgreSQL), storage (S3) |
| **Ticketing system** | Admin | Automation rule: when ticket created → assign to @buildwright service account |
| **Database access** | DBA | Read-only service account per schema, 30-second query timeout, 1000-row limit |
| **Code repository** | Engineering | Read-only clone access to relevant repositories (GitHub, GitLab, Bitbucket) |
| **Observability stack** | Platform | API token for log and trace queries (Datadog, HyperDX, CloudWatch, etc.) |
| **LLM provider** | Security + Eng | Claude API (recommended), Azure OpenAI, or self-hosted — decision needed before deployment |
| **VPN/bastion access** | IT Security | Remote access for BuildWright Technologies support team during implementation |

### Timeline

**8 weeks from kickoff to full operation:**

- **Week 1:** Deploy infrastructure, integrate all systems, seed knowledge base, process first test tickets
- **Weeks 2-4:** Live ticket processing, L3 team reviews diagnoses, iterative prompt tuning, knowledge base growth
- **Weeks 5-6:** Scale to full volume, expand coverage, incident response drills
- **Weeks 7-8:** Results validation, steady-state operations handoff, baseline KPIs confirmed

Your engineers' workflow doesn't change. Diagnoses appear as comments on tickets they're already working. No new tools to learn. No new processes to adopt.

### Data Security

- **Single-tenant:** Dedicated compute, storage, and database — no shared infrastructure
- **Encrypted:** At rest (AES-256) and in transit (TLS 1.2+)
- **Credentials:** Stored in your secrets manager, rotated quarterly, never logged or exposed
- **Diagnosis-only:** Read-only access to all systems — no write capability, no production modifications
- **Audit trail:** Every data access, query, and diagnosis logged with timestamp and scope

---

## 6. Next Steps

### Calculate Your Investigation Cost

We offer a **30-minute investigation cost assessment** — no commitment, no procurement. We'll work through:

- [ ] Your current ticket volume and average investigation time
- [ ] Your integration landscape (ticketing, code, database, observability)
- [ ] Infrastructure cost estimate for your specific scale
- [ ] Projected savings and payback timeline
- [ ] What a pilot deployment looks like for your team

The assessment is straightforward: if the math works, we'll discuss a pilot. If it doesn't, you'll have a useful model for understanding where your support engineering time goes.

### Contact

**BuildWright Technologies Pvt. Limited**
Email: contact@buildwright.com

---

*BuildWright Technologies Pvt. Limited — Confidential*
