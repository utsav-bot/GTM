# Skill: Build Case Study

**Description:** Structures customer success stories from call reviews and engagement data into compelling case studies.

**Source Docs:**
- `docs/customer/` — call reviews, discovery summaries, scope documents
- `docs/product/product_hypothesis.md` — for framing the customer's challenge within BuildWright's thesis

**Template:** `templates/case-study-template.md`
**Output Directory:** `gtm/content/`

---

## Intake Questions

Before generating, ask the user:

1. **Which customer?** Name and folder path in `docs/customer/`
2. **Approval status:** Has the customer approved public use of their name/quotes/metrics?
3. **Stage:** Is this from a design partnership, pilot, or production deployment?
4. **Key outcome:** What's the headline result? (metric, transformation, or strategic shift)
5. **Target audience:** Who should read this? (Similar ICP prospects, specific persona, industry vertical)
6. **Anonymization:** Should the customer be named or anonymized?

---

## Document Structure

Follow the template at `templates/case-study-template.md`. Mandatory sections:

1. **Metadata** — customer, industry, size, use case, date, source docs
2. **Executive Summary** — 50-75 words, lead with outcome
3. **The Challenge** — company context, the pain (quantified), what they'd tried
4. **The Approach** — why BuildWright, implementation details
5. **The Results** — quantitative (table), qualitative, direct quote
6. **What's Next** — expansion and compounding value
7. **Key Takeaways** — 3 takeaways that address common buyer concerns

---

## Writing Standards

### Voice & Tone
- **Customer's story first.** This is about them, not BuildWright. Their name appears more than ours.
- **Specific over superlative.** "Reduced investigation time from 4 hours to 35 minutes" beats "dramatically improved efficiency."
- **Honest about stage.** If it's a pilot or design partnership, don't frame it as a production deployment.

### BuildWright-Specific Rules

- Frame the customer's challenge using the **70/30 split** — show that investigation was the bottleneck
- Reference **tool fragmentation** — list the actual tools they used (from call reviews: Salesforce, Jira, Elastic, MySQL, etc.)
- Show **trust progression** — where did the customer start (L0) and where are they heading?
- Highlight **compounding context** — evidence that BuildWright gets better over time with their codebase
- Use **TTRCH** as the key metric if investigation time data is available
- Connect to the **"SLA compliance without headcount growth"** outcome if relevant

### Extracting from Call Reviews

Call reviews in `docs/customer/` contain raw conversation notes. Extract:

| Element | Where to Find It |
|---------|-----------------|
| Customer pain (quantified) | Pain sections, current-state descriptions |
| Tool stack | References to specific systems (Salesforce, Jira, Elastic, Bouncer, MySQL, etc.) |
| Team structure | Mentions of team size, tiers (L1/L2/L3), SWAT teams |
| SLA pressure | SLA targets, compliance rates, escalation patterns |
| Quotes | Direct statements from customer stakeholders (attribute by name/title) |
| What they've tried | Previous approaches, internal tools, vendor evaluations |
| Phase 1 expectations | What the customer agreed to validate first |

### Handling Pre-Revenue / Design Partnership Cases

When the customer is a design partner (not yet generating revenue):

- Frame as "early partnership" or "design partnership"
- Focus on problem validation and approach alignment, not deployed results
- Use forward-looking language: "plans to measure", "initial observations suggest"
- Highlight the customer's decision criteria — why they chose to partner
- Include qualitative feedback from calls in place of hard metrics

### What to Avoid
- Competitive comparisons within a customer's story
- Metrics that haven't been verified with the customer
- Generic praise quotes ("BuildWright is great") — push for specifics
- Overstating outcomes beyond what source docs support

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/customer/[Company]/calls/reviews/*.md` | Pain points, quotes, tool stack, team structure, SLA data |
| `docs/customer/[Company]/*.md` | Scope documents, engagement history, agreed outcomes |
| `docs/product/product_hypothesis.md` | H1 (investigation bottleneck) for framing the challenge |
| `docs/product/product_strategy_deck.md` | GTM context, ICP fit validation |

### Available Customer Data

| Customer | Available Docs | Stage |
|----------|---------------|-------|
| HighRadius | Scope doc (v4), 2 call reviews (Murali VP Eng, Somnath Eng Manager) | Design partnership |
| iCertis | 1 discovery summary | Discovery |

---

## Output Conventions

- **Filename:** `case-study-[company-slug].md` (e.g., `case-study-highradius.md`)
- **Directory:** `gtm/content/`
- **Format:** Markdown
- **Word count:** 700-1,000 words
- **If anonymized:** Use `case-study-[industry]-[descriptor].md` (e.g., `case-study-fintech-treasury.md`)

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read all documents in `docs/customer/[Company]/`
3. Read call reviews for direct quotes and pain evidence
4. Read `docs/product/product_hypothesis.md` for framing context
5. Read the template at `templates/case-study-template.md`
6. Draft the case study following template structure
7. Flag any claims that need customer verification
8. Run the writing checklist from the template
9. Save to `gtm/content/case-study-[company-slug].md`
