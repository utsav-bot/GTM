# Solution Brief Template

## Document Metadata

- **Document Type:** Solution Brief
- **Version:** [1.0]
- **Date:** [YYYY-MM-DD]
- **Prepared by:** BuildWright Technologies Pvt. Limited
- **Classification:** Confidential
- **Target Persona:** [VP Engineering | CTO | Head of Support Engineering]
- **Ticket Volume Scenario:** [500 | 1,000 | 2,000 tickets/month]
- **Source Docs:** [List docs/ paths used]

---

## 1. The Investigation Tax

### Opening Statement

[1-2 sentences that name the pain. Lead with "Your support engineers spend 70% of every ticket investigating — not fixing." Make the reader see their own organization.]

### The Cost Math

[Present the formula first, then the table. Let the reader plug in their own numbers.]

**The formula:**
> Monthly investigation cost = Tickets × 70% investigation time × Avg hours per ticket × Engineer hourly rate

| Metric | Value |
|--------|-------|
| Monthly L2/L3 tickets | [volume] |
| Average investigation time per ticket | [X hours — 70% of resolution time] |
| Monthly engineering hours on investigation | [calculated] |
| Engineer cost (fully loaded) | [$X/hour] |
| **Monthly cost of investigation** | **$[calculated]** |
| **Annual cost of investigation** | **$[calculated]** |

### Evidence

[2-3 bullet points citing the 70/30 split evidence. Use anonymized customer quotes and third-party research. Every claim should have a source.]

### Second-Order Costs

[4-6 bullet points on hidden costs: engineering velocity lost, knowledge concentration risk, engineer attrition, customer NPS decline, support scaling only by headcount. Estimate range if possible.]

---

## 2. What BuildWright Delivers

### One-Line Positioning

[Single sentence: "BuildWright does the investigation. Your engineers do the fixing."]

### How It Changes the Workflow

[2-3 sentences describing the before/after: tickets arrive, BuildWright investigates automatically, posts diagnosis, engineer reviews and acts. Emphasize: no new tools, no new process — diagnosis appears in the ticketing system they already use.]

### Outcome Metrics

| Metric | Target (Week 8) | Target (Month 6) |
|--------|-----------------|-------------------|
| Investigation time per ticket | [target] | [target] |
| Automated diagnosis rate | [X%] | [X%] |
| Diagnosis accuracy | [X%] | [X%] |
| Engineering hours saved per month | [calculated] | [calculated] |
| Monthly savings | **$[calculated]** | **$[calculated]** |

### The Safety Guarantee

[1-2 sentences: BuildWright diagnoses only. It never executes changes — no database writes, no code deployments, no production modifications. All actions remain under your engineers' control.]

---

## 3. How It Works

### Workflow Diagram

```
1. Ticket arrives in your ticketing system
   ↓
2. Auto-assigned to BuildWright (via automation rule)
   ↓
3. BuildWright investigates (automatic)
   - Queries your databases (read-only)
   - Traces the relevant code
   - Correlates logs and events
   - Searches past resolutions
   ↓
4. Diagnosis posted as a comment in the ticket
   - Root cause analysis
   - Evidence (query results, code, logs)
   - Recommended fix
   - Confidence level
   ↓
5. Your engineer reviews and acts
   - Reads the diagnosis
   - Executes the fix
   - If more context needed: re-assigns to BuildWright with a comment
```

### What the AI Actually Does

[Brief description of the agent pipeline — 6 stages, each with guardrails. Emphasize: read-only access, timeouts, rate limits, output validation. Keep it high-level — this is not an architecture doc.]

### The Re-Investigation Loop

[2-3 sentences: if the engineer needs more depth, they add context and re-assign. BuildWright iterates with the new information. Works like asking a colleague to dig deeper.]

### When Confidence Is Low

[2 sentences: when BuildWright can't reach sufficient confidence, it flags the ticket for manual review. Posts its partial findings with an explicit "manual review recommended" tag. Prevents bad diagnoses from reaching the team.]

---

## 4. The Economics

### Side-by-Side Comparison

| | 500/month | 1,000/month | 2,000/month |
|--|-----------|-------------|-------------|
| Current investigation cost | $[X]/mo | $[X]/mo | $[X]/mo |
| BuildWright infrastructure + LLM | $[X]/mo | $[X]/mo | $[X]/mo |
| Monthly savings (80% automation) | $[X] | $[X] | $[X] |
| **Net monthly savings** | **$[X]** | **$[X]** | **$[X]** |
| **Annual net savings** | **$[X]** | **$[X]** | **$[X]** |
| Infrastructure as % of savings | [X%] | [X%] | [X%] |

### Key Takeaways

- [Infrastructure cost scales sub-linearly — economics improve with volume]
- [Payback period: under 1 month at every volume tier]
- [Infrastructure is X% of savings — the platform pays for itself many times over]

---

## 5. What Your Team Provides

### Deployment Model

[1-2 sentences: BuildWright deploys as a single-tenant instance within your cloud account (AWS). No data leaves your environment except outbound LLM API calls. Your infrastructure, your security perimeter.]

### Prerequisites

| Item | Owner | What's Needed |
|------|-------|---------------|
| Cloud infrastructure | Your DevOps | VPC, subnets, compute, database, storage |
| Ticketing system access | Your Admin | Automation rule to auto-assign tickets to BuildWright |
| Database access | Your DBA | Read-only user with query timeout and row limits |
| Code repository access | Your Engineering | Read-only clone access to relevant repositories |
| Observability access | Your Platform | API access for log and trace queries |
| LLM provider decision | Joint | Claude (recommended), Azure OpenAI, or self-hosted |

### Timeline

[1-2 sentences: 8-week implementation from kickoff to full operation. Week 1 is deploy + integrate. Weeks 2-8 are live processing with iterative accuracy improvement.]

### Data Security Summary

[3-4 bullet points: single-tenant, encrypted at rest and in transit, credentials in secrets manager, diagnosis-only (no write access), audit logging on all data access.]

---

## 6. Next Steps

### Call to Action

[2-3 sentences: frame as a "30-minute investigation cost assessment" — BuildWright will calculate the prospect's specific investigation cost, map their integration landscape, and show what diagnosis automation looks like for their stack.]

### What the Assessment Covers

- [ ] Your current ticket volume and investigation time baseline
- [ ] Your integration landscape (ticketing, code, database, observability)
- [ ] Infrastructure cost estimate for your specific scale
- [ ] Projected savings and payback timeline

### Contact

[BuildWright contact information]

---

## Writing Checklist

- [ ] Page 1 is entirely about the prospect's problem — BuildWright doesn't appear until page 2
- [ ] Every claim has a source (customer evidence, third-party research, or product data)
- [ ] No competitor names mentioned
- [ ] No pricing (license fees) included — "separate commercial proposal"
- [ ] No internal implementation details (Quarkus, Hibernate, etc.)
- [ ] BuildWright spelled correctly throughout (one word, capital B and W)
- [ ] "Confidential" classification noted
- [ ] Diagnosis-only guarantee stated explicitly
- [ ] All customer references anonymized
- [ ] Total length: 4-6 pages when rendered
