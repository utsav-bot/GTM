# Skill: Assess ICP

**Trigger:** User provides a company URL, company name, or LinkedIn profile and asks whether it fits BuildWright's ICP.

**Output:** Fit rating (High / Moderate / Low), Priority (1 / 2 / 3), right contact, outreach angle, and a recommendation on whether to add to the outreach tracker.

---

## Research Steps

Run these in parallel:

1. **Fetch the company website** — homepage + /about + /how-it-works or /platform. Do not stop at the tagline. Read how the product actually works.
2. **Fetch the careers page** — /careers or /jobs. Look specifically for customer support, client support, and adjacent roles (see Careers Signal below).
3. **Search for:** `[company name] funding team size engineering product 2024 2025`
4. **Search for:** `[company name] VP Engineering Head of Support CTO leadership`

---

## Careers Page Signal

**Always check the careers page.** Hiring patterns are one of the strongest real-time ICP signals available. They reveal what the company is actively scaling and what problems are acute right now.

### What to look for

| Role | Signal |
|---|---|
| Client Support Manager / Support Engineer (multiple openings) | Actively scaling support headcount — investigation tax problem is acute right now |
| Implementation Specialist (multiple openings) | Onboarding complexity is high — each client requires deep configuration, which means support tickets are client-specific |
| Technical Support Engineer / Support Engineering Lead | Engineering-level support function exists — BuildWright's exact buyer |
| Customer Success Manager at scale | CS team owns CSAT/NPS/churn — investigation speed directly impacts their KPIs |
| Head of Support / VP Customer Success | Leadership hire = support is a strategic priority, budget exists |

### How to read the KPIs in job descriptions

When you find a support role, read the job description for stated KPIs. These tell you exactly what metrics the buyer cares about:

- **CSAT / NPS** → buyer feels the investigation delay as a customer satisfaction problem
- **MTTR / resolution time** → buyer is already measuring what BuildWright improves
- **SLA attainment** → investigation speed is directly tied to contract obligations
- **Ticket backlog / queue volume** → scale of the problem is already visible internally

### What multiple open roles signals

Three Client Support Manager openings in different locations = they are solving the investigation problem by hiring. That is the exact pattern BuildWright replaces. Flag it prominently in the assessment — it means the pain is real and the budget is already allocated (to the wrong solution).

---

## Assessment Framework

Score each dimension and use it to arrive at the fit rating.

### 1. Business Model — Who is the paying customer?

Never confuse product direction with business model.

- "B2C payments" = product pays consumers. The business model could still be B2B (enterprises pay them).
- "Consumer app" = direct-to-consumer. Not a fit.
- Always ask: **who signs the contract and pays the invoice?** If it is an enterprise, the support model is B2B regardless of the end user.

### 2. Integration Surface

How many third-party systems does their platform connect to?

| Signal | Fit |
|---|---|
| 100+ integrations / connectors | Very High |
| 10–100 integrations | High |
| Single-domain, few integrations | Low |

More integrations = more possible root causes per ticket = more investigation time per ticket.

### 3. Managed Service / "On Behalf Of" Model

**This is a fit multiplier, not a neutral signal.**

If the company manages infrastructure or workflows *on behalf of* their clients — meaning clients outsource complexity to them — every client has a unique configuration sitting on the company's own code. Investigation per ticket is client-specific. Knowledge concentration is acute. Senior engineers who know client A's setup cannot be replaced easily.

Flag this immediately and upgrade the fit rating.

Examples: payments orchestration, logistics management, HRMS compliance, revenue cycle management.

### 4. Client Configuration Uniqueness

Does each enterprise client have a unique configuration?

- **Yes** → Investigation is client-specific. Senior engineers accumulate institutional knowledge per client. High fit.
- **No** → Investigations are more repeatable and product-level. Lower but still valid fit.

### 5. Transaction / Ticket Volume Proxy

Use transaction volume, customer count, or API call volume as a proxy for ticket volume.

| Proxy | Estimated monthly tickets | Fit |
|---|---|---|
| 1M+ transactions/month | 1,000+ tickets | Very High |
| 100K–1M transactions | 200–1,000 tickets | High |
| Under 100K | Under 200 tickets | Low–Medium |

BuildWright's unit economics work best at 500+ tickets/month.

### 6. Tech Stack Compatibility

BuildWright integrates natively with: Jira / Linear, GitHub / GitLab / Bitbucket, Datadog / Sentry / HyperDX.

- **Uses this stack** → zero integration friction, fast time-to-value
- **Unknown stack** → flag as a discovery question for outreach
- **Legacy / proprietary stack** → friction risk, lower priority

### 7. Investigation Type

What kind of knowledge does their support investigation require?

| Investigation type | BuildWright fit |
|---|---|
| Code path tracing (which function, which service) | Very High |
| Log correlation across services | Very High |
| Database state / data investigation | High |
| API integration debugging (which side failed) | High |
| Regulatory / compliance domain knowledge | Low — this is domain expertise, not code investigation |
| External vendor black boxes (payment networks, carrier APIs) | Mixed — partial fit |

Note: Most complex B2B SaaS tickets involve a mix. The presence of regulatory complexity does not disqualify — it just means BuildWright covers part of the investigation, not all of it.

### 8. Company Stage and Timing

| Signal | Impact |
|---|---|
| Series A–C, growing fast | Best timing — support scaling pain is acute |
| Pre-revenue / very early | Too early — no ticket volume |
| Post-acquisition (last 12 months) | Timing risk — tooling decisions on hold |
| PE-backed, cost-cutting mode | ROI framing works, decision cycles slower |
| Public company | Procurement heavy, longer cycle |

### 9. Warm Path

| Signal | Action |
|---|---|
| India-based | Check SaaSBOOMi, Indian SaaS community, Srikanth's network |
| Peak XV / Sequoia / Accel portfolio | Check investor warm path |
| HighRadius alumni in leadership | Immediate warm outreach |
| Mutual 1st degree LinkedIn connection | Ask for intro |
| Fully cold, US-based | Lower priority unless very strong fit |

---

## Fit Rating

| Rating | Criteria |
|---|---|
| **High** | 3+ of: managed service model, 100+ integrations, high ticket volume, modern stack, code investigation type |
| **Moderate** | 2 of the above, or strong fit on 1–2 dimensions with no major blockers |
| **Low** | Investigation is primarily domain/regulatory, legacy stack, post-acquisition, or consumer business model |

## Priority

| Priority | When to assign |
|---|---|
| 1 | High fit + warm path or India-based |
| 2 | High fit + cold, OR Moderate fit + warm path |
| 3 | Moderate fit + cold, OR Low fit with specific signal worth monitoring |

---

## Output Format

```
## [Company Name] ICP Assessment

**Verdict:** [High / Moderate / Low] fit. Priority [1 / 2 / 3].

### What they are
[2–3 sentences: product, customers, size, funding]

### Why they fit
[Bullet each positive signal with a one-line explanation]

### Concerns
[Bullet each risk or fit gap]

### Right contact
| Name | Title | Path |
| --- | --- | --- |

### Outreach angle
[One specific hook sentence based on their pain]

### Recommendation
[Add to tracker / skip / revisit when / find warm path first]
```

---

## Common Mistakes to Avoid

- **"B2C product" ≠ "B2C business model."** Always check who the paying customer is.
- **"On behalf of" model = higher fit, not neutral.** Flag it and upgrade the rating.
- **Don't stop at the homepage tagline.** Read the /about, /platform, /how-it-works pages.
- **Post-acquisition ≠ disqualified.** It is a timing concern, not a fit concern.
- **Regulatory complexity does not disqualify.** Most complex SaaS tickets have a mix of code investigation and domain knowledge. BuildWright covers the code layer.
- **Integration count is a leading indicator.** More integrations = more investigation surface per ticket = stronger fit signal.

---

---

## Reference Companies

Use these as pattern anchors. When a new company looks like one of these, apply the same fit logic. When a new company looks like a competitor of one of these, it is likely the same fit tier.

### Tier: High Fit — Priority 1

**HighRadius** (Design Partner) — Enterprise fintech SaaS. Treasury/R2R/AR/AP modules. 3,000 tickets/month, 300+ engineers, 6+ fragmented tools per investigation (Salesforce, Jira, Elastic logs, MySQL/Aurora, IMS). Pattern: complex multi-module enterprise platform where every ticket crosses multiple systems before root cause. *If a company looks like HighRadius — multi-module enterprise SaaS, Fortune 500 buyers, high ticket volume — it is Priority 1.*

**Darwinbox** — Cloud HRMS. 1,000+ enterprises, 4M+ users, 130 countries. Payroll + attendance + benefits + compliance modules. Pattern: HR platform where payroll ticket investigation requires crossing statutory compliance rules, database state, and integration configs simultaneously. *All Indian HR SaaS (Keka, greytHR, PeopleStrong, Darwinbox) follows this pattern.*

**Keka HR** — Cloud HR and payroll. 6,500+ orgs, 2.5M+ employees processed monthly. Pattern: same as Darwinbox. Payroll failures are zero-tolerance SLA tickets with multi-system investigation.

**greytHR** — Cloud HRMS. 23,000+ businesses, India/GCC statutory compliance. Pattern: statutory compliance variation across states/countries makes every payroll ticket inherently complex to investigate.

**Zenoti** — Beauty/wellness SaaS. 30K+ businesses. POS + payments + scheduling + inventory. Pattern: any vertical SaaS where a single customer action (booking, payment) touches 3+ modules. Investigation traces the action across all of them.

**Mindbody** — Wellness SaaS. 68K customers. Scheduling + payments + memberships + ClassPass integration. Pattern: same as Zenoti.

**Fivetran** — Data pipeline. 500+ connectors. Pattern: integration surface is the investigation surface. 500+ connectors = 500 possible root causes before investigation starts. *Any platform with 100+ integrations/connectors follows this pattern.*

**Ozonetel** — Cloud contact center & telephony. Pattern: telephony tickets span dial plan config + CRM integration + call routing rules simultaneously. Multi-system by architecture.

---

### Tier: High Fit — Priority 2

**Shipsy** — AI-native logistics SaaS. 240+ carrier integrations, 5B+ shipments/year. Pattern: managed logistics orchestration — each enterprise client has unique program config on top of Shipsy's carrier integration layer. Knowledge concentration is client-specific. *Any logistics platform with carrier integrations follows this pattern.*

**Onbe** — Managed payments platform ("on behalf of" model). B2B enterprises outsource payment orchestration to Onbe. Pattern: managed service / "on behalf of" model — every client has unique payment program config sitting on Onbe's orchestration code. Investigation is client-specific across payment rails + fraud rules + program config. *Key lesson: "B2C payouts" describes the product direction, not the business model. Always check who the paying customer is.*

---

### Patterns by Category

Use these to quickly bucket a new company:

| Category | Typical Fit | Pattern signal |
|---|---|---|
| HR / Payroll SaaS | High | Multi-module (payroll + compliance + attendance). Statutory rules vary by state/country. Every payroll ticket is multi-system. |
| Logistics SaaS | High | Carrier integrations (100+). Each shipment exception traces across carrier API + platform logic + client config. |
| Fintech / Payments (managed service) | High | "On behalf of" model. Client-specific program config on top of payment rails. Regulatory layer adds complexity but doesn't disqualify. |
| Beauty / Wellness / Field Service Vertical SaaS | High | POS + payments + scheduling cross-system. Single customer action (booking, payment) touches 3+ modules. |
| DevTools / Developer Infrastructure | High | Integration connectors (100+). API failures require multi-layer investigation. |
| Data Pipeline / ETL | High | Connector surface (100+). Source + pipeline + destination — 3 layers to investigate per ticket. |
| Pure SRE / Incident Management | Low | Investigation is infrastructure telemetry, not support ticket investigation. Wrong buyer. |
| Regulatory / Compliance SaaS (pure) | Low-Medium | Investigation is domain knowledge (legal rules, tax codes), not code tracing. BuildWright covers the code layer but not the regulatory layer. |
| Consumer SaaS (B2C business model) | Low | No enterprise buyer. Support tickets are consumer-facing, not engineering-level. |
| Post-acquisition (last 12 months) | Timing risk | Tooling decisions on hold. Note in tracker, revisit in 6 months. |

---

### How to Use These References

1. When a new company arrives, scan the category table first.
2. If the category matches a High fit pattern, immediately look for the specific pattern signal (integration count, managed service model, multi-module architecture).
3. Check if the new company is a **competitor** of a reference company — if yes, the fit is almost certainly identical. Add directly.
4. If the category is borderline, check: **who is the paying customer** (B2B or B2C business model) and **is this a managed service / "on behalf of" model** (if yes, upgrade the fit rating).

---

## After Assessment

If fit is High or Moderate Priority 1–2:
1. Append to the Google Sheet (ID: `<OUTREACH_SHEET_ID>`, tab: `outreach-tracker`) — the single source of truth. Use `integrations/google/append_row.py`; see the GSheet Update Protocol in `skills/outreach-agent/SKILL.md`. There is no local CSV; the old one was deleted 2026-09-09.
2. Use the LinkedIn connect message template in `memory/feedback_linkedin_connect_template.md`
