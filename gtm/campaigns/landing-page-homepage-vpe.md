# BuildWright Homepage — Content Spec

## Page Metadata

- **Page Type:** Homepage
- **Target Persona:** VP Engineering / Head of Support Engineering
- **Traffic Source:** Organic, Paid, Social
- **Primary CTA:** Calculate Your Investigation Tax (links to /calculator)
- **Secondary CTA:** Book a Demo
- **Source Docs:** docs/product/product_hypothesis.md, docs/product/product_strategy_deck.md, docs/product/01_unspoken_insights.md, gtm/sales_enablement/buildwright-solution-brief-saas.md, docs/competitive/competitor_landscape.md, docs/forums/reddit_forum_threads.md

---

## Above the Fold

### Hero Section

- **Headline:** Your best engineers should be building features, not investigating tickets.
- **Subhead:** Support engineers spend 70% of every ticket on investigation — searching logs, tracing code, cross-referencing tools. BuildWright does the investigation. Your team does the fixing.
- **Primary CTA Button:** Calculate Your Investigation Tax → /calculator
- **Secondary CTA:** Book a Demo
- **Supporting Visual:** [Product screenshot: Jira ticket with a BuildWright diagnosis comment — structured root cause analysis with code excerpts, log correlations, and recommended fix actions. Show the ticket view engineers already use, not a new dashboard.]

### Evidence Bar

> Engineers spend 42% of their time on maintenance and debugging — the largest single category of engineering effort. — Stripe Developer Coefficient

Validated by: Stripe Developer Coefficient | Cambridge University Research | Two Enterprise Design Partners

---

## The Problem: The Investigation Tax

### Section Headline

Your support engineers are searching, not solving.

### The Pain

Every support ticket follows the same pattern. An engineer opens the ticket, then spends the next two hours querying databases, tracing code paths, searching logs, cross-referencing past tickets, and correlating events across six or more tools. The fix itself takes minutes once they understand what's wrong.

No dashboard shows this cost. There's no budget line item called "investigation waste." It hides inside engineering headcount, SLA compliance reports, and sprint velocity metrics. But the cost is real — and it compounds.

### Three Pain Points

1. **Your knowledge walks out the door.** In most support organizations, 2-3 senior engineers carry the entire codebase in their heads. They are informal single points of failure. When one leaves, support quality collapses — and that knowledge took years to accumulate.

2. **Support scales only by hiring.** Without investigation automation, every increase in ticket volume requires a proportional increase in headcount. This is the most expensive way to grow.

3. **Your engineers are burning out.** Support investigation is repetitive, fragmented, and often thankless. Engineers cycle through the same six tools for every ticket. The ones who stay become bottlenecks. The ones who leave take institutional knowledge with them.

### Stat Callout

> 70% investigation. 30% fix. This ratio has been independently confirmed by two enterprise design partners, Stripe's Developer Coefficient, and Cambridge University research.

---

## How BuildWright Works

### Section Headline

From ticket to root cause in minutes. No new tools.

### The Workflow (4 steps)

1. **Ticket arrives.** A support ticket lands in Jira or Linear — from a customer, from monitoring, from anywhere. An automation rule assigns it to BuildWright.

2. **BuildWright investigates.** The platform traces relevant code paths, queries database metadata, correlates logs across your observability stack, and searches past resolutions for similar patterns. This takes minutes, not hours.

3. **Diagnosis posted.** A structured root cause analysis appears as a comment on the ticket — with evidence, code excerpts, log correlations, and recommended fix actions. Your engineer opens the ticket and the investigation is already done.

4. **Your engineer fixes.** The engineer reviews the diagnosis and executes the fix. If they need more depth, they reassign to BuildWright with additional context. Multiple rounds for complex cases — like working with a colleague who has read every line of your codebase.

### Key Message

No new tools. No new dashboards. No new processes. The diagnosis appears in the ticketing system your engineers already use, as a comment on the ticket they're already working.

- **Supporting Visual:** [Product screenshot or animation: the 4-step flow. Show a real Jira ticket comment with BuildWright's diagnosis — root cause analysis with code path, log excerpt, and fix recommendation. Not a separate UI.]

---

## Use Cases

### Section Headline

One platform. Every support stakeholder sees the value.

### Engineering Leadership

**Hit SLAs without growing headcount.**

Your team handles 500+ tickets a month. SLAs are tightening. Hiring is slow. BuildWright compresses investigation time so your existing team covers more ground — without burning out or cutting corners.

### Support Engineering

**Stop cycling through six tools for every ticket.**

Your engineers open a ticket and spend two hours switching between logs, databases, code, past tickets, and Slack threads before they understand the problem. BuildWright assembles that context automatically and posts the investigation before the engineer starts.

### Customer Success

**Faster resolution. Better retention.**

Slow investigations mean slow resolutions. Customers don't see your engineers working hard — they see an SLA clock ticking. BuildWright compresses the investigation phase so customers get answers faster, without requiring more engineering headcount.

---

## Enterprise

### Section Headline

Diagnosis only. By design.

### Key Points

- **Investigation and execution are different trust domains.** BuildWright stays on the investigation side. It never executes changes to your databases, code, or configuration. No database writes. No code deployments. No production modifications.

- **Tenant isolation.** Your data is logically separated — never shared, never accessible to other tenants.

- **Encrypted everywhere.** At rest (AES-256) and in transit (TLS 1.2+).

- **Standard access controls.** BuildWright connects to your systems via OAuth grants — no passwords stored. Read-only access to all connected systems.

- **Full audit trail.** Every data access, API call, and diagnosis is logged with timestamp and scope.

### Integrations

Connect four systems and BuildWright is operational:

| Integration | Connect | What BuildWright Does |
|---|---|---|
| **Source Code** | GitHub, GitLab, Bitbucket | Traces relevant code paths, identifies root cause in your codebase (read-only) |
| **Ticketing** | Jira, Linear | Receives tickets, posts diagnosis as comments, handles re-investigation loops |
| **Observability** | Datadog, Sentry, HyperDX | Correlates logs, traces, and events across services during investigation |
| **Communication** | Slack | Notifies engineers of completed diagnoses, supports conversational follow-ups |

---

## Differentiation

### Section Headline

Not another dashboard. Not another copilot.

### Narrative

Version control industrialized code management. CI/CD industrialized deployment. Observability industrialized monitoring. Diagnosis — going from "something is wrong" to "here is why" — is the last major artisanal process in software engineering. It's done differently by every engineer, using different tools in different orders, relying on institutional memory that's never been systematized.

BuildWright industrializes diagnosis.

### Comparison Grid

| Capability | Ticketing Systems | Monitoring / AIOps | Code Copilots | BuildWright |
|---|---|---|---|---|
| Manages support tickets | Yes | No | No | Yes |
| Investigates root cause across code, logs, and data | No | Infra-level only | No | Yes — application-level |
| Assembles context from 6+ fragmented tools | No | Partial (alerts only) | No | Yes |
| Learns from every resolved ticket | No | No | No | Yes |
| Generates fix recommendations with evidence | No | No | Suggestions in editor | Yes — on the ticket, with code + logs + evidence |
| Works in your existing ticketing workflow | Yes (it is the workflow) | No (separate dashboard) | No (separate editor) | Yes (comments on your tickets) |

---

## Introducing TTRCH

### Section Headline

The metric your team should be tracking.

### Copy

Every engineering organization measures MTTR — Mean Time to Resolution. But MTTR hides the real problem. Most of that time isn't resolution. It's investigation.

**TTRCH — Time to Root Cause Hypothesis** — measures how long it takes to go from "ticket opened" to "we know what's wrong." It's the metric that separates investigation from fixing.

Most enterprise support teams have a TTRCH of 1-4 hours. BuildWright compresses it to minutes.

**[Link: Calculate your TTRCH → /calculator]**

---

## FAQ

### Who is BuildWright for?

BuildWright is for B2B SaaS companies with complex production codebases and meaningful support ticket volume. The primary buyer is the VP of Engineering or Head of Support Engineering at companies where support investigation consumes significant engineering time. If your team handles hundreds of tickets a month and your best engineers spend more time investigating than building, BuildWright is built for you.

### How is this different from AIOps tools like PagerDuty or Resolve AI?

AIOps tools start from infrastructure alerts — "the server is down" or "CPU is spiking." They investigate at the infrastructure level: which service is degraded, which deployment caused it. BuildWright starts from customer support tickets — "the balance is wrong" or "the export is failing" — and investigates at the application level: which code path, which data state, which business logic caused the customer's problem. Different entry point, different buyer, different depth.

### Does our code leave our infrastructure?

BuildWright is a fully managed SaaS platform with tenant isolation. Your code and data are logically separated and never shared across tenants. All access is via standard OAuth grants with read-only permissions. Every access is logged with full audit trail.

### How does BuildWright learn our codebase?

On Day 1, BuildWright indexes your codebase and seeds a knowledge base. From there, every resolved ticket teaches the platform more — investigation patterns, resolution paths, service dependencies, failure modes. The knowledge base grows continuously as your team works. After six months, the platform has institutional knowledge that no single engineer carries.

### What happens when BuildWright isn't confident?

When BuildWright cannot reach sufficient confidence in a root cause hypothesis, it doesn't guess. It posts its partial findings with an explicit "Manual Review Recommended" flag, shows detailed reasoning for why confidence is low, and requests the engineer to provide additional context. An investigation tool that sends engineers down the wrong path during a 4-hour SLA window is worse than no tool at all.

### How do we get started?

Connect four systems — source code, ticketing, observability, communication — and BuildWright is processing your tickets within days. We typically start with a 30-minute investigation cost assessment to establish your baseline and projected impact. No procurement required. Start with one team, one workflow.

---

## Final CTA

### Headline

Your engineers are investigating. They should be fixing.

### Primary CTA

Calculate Your Investigation Tax → /calculator

### Secondary CTA

Book a Demo

### Objection Buster

You only pay when we save you money. No procurement required. Start with one team, one workflow.

---

## Writing Notes (for developer agent)

- Total page copy: ~1,100 words (within 800-1200 target)
- One primary CTA repeated: "Calculate Your Investigation Tax" (links to /calculator)
- One secondary CTA: "Book a Demo" (Calendly or contact form)
- No stock photos — all visuals should be product screenshots or workflow diagrams
- BuildWright spelled as one word, capital B and W throughout
- Mobile-responsive layout assumed
- Every section has one job: problem, mechanism, proof, differentiation, or action
- Color scheme, typography, and styling decisions are left to the developer agent
- The /calculator page is a separate spec (see calculator-investigation-tax.md)
