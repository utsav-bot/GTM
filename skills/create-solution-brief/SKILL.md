# Skill: Create Solution Brief

**Description:** Generates a concise (4-6 page) prospect-facing document that frames the investigation waste problem, shows BuildWright's value, presents the economics, and drives a next-step conversation. Designed to attach to prospecting emails. This skill targets BuildWright's SaaS offering — enterprise (single-tenant) scoping is handled case by case via the proposal skill.

**Source Docs:**
- `docs/product/product_hypothesis.md` — 70/30 investigation split, evidence chain, sub-hypotheses
- `docs/product/product_strategy_deck.md` — positioning, strategic recommendations, TAM, competitive framing
- `docs/product/01_unspoken_insights.md` — unspoken truths for sharpening the problem narrative
- `docs/competitive/competitor_landscape.md` — category gap positioning (not competitor naming)
- `docs/customer/` — anonymized evidence from design partner conversations
- `docs/market/market_reviews.md` — third-party data points (Stripe, Cambridge, practitioner surveys)

**Template:** `templates/solution-brief-template.md`
**Output Directory:** `gtm/sales_enablement/`
**Reference Brief:** `gtm/sales_enablement/buildwright-solution-brief-saas.md`

---

## Intake Questions

Before generating, ask the user:

1. **Prospect industry/vertical:** What does the prospect's company do? (SaaS, fintech, enterprise software, etc.)
2. **Ticket volume:** Approximate monthly support ticket volume (default: 500)
3. **Engineer cost:** Fully loaded hourly cost of support engineers (default: $25/hour — assumes India-based support teams, which is the primary target market)
4. **Integrations:** Which tools does the prospect use? (Jira, Linear, GitHub, GitLab, Datadog, HyperDX, Slack, etc.)
5. **Tone:** Executive-level (VP Eng, CTO) or technical evaluator (Staff Eng, Platform Lead)?
6. **Customization:** Any prospect-specific pain points or context to emphasize?

If the brief is generic (no specific prospect), use defaults and keep all references industry-neutral.

---

## Document Structure

Follow the template at `templates/solution-brief-template.md`. Mandatory sections:

1. **The Problem You Can't See on a Dashboard** — the 70/30 problem with cost math
2. **What BuildWright Delivers** — outcomes, not features
3. **How It Works** — simple workflow + safety guarantees
4. **The Economics** — multi-volume cost comparison
5. **Getting Started** — SaaS hosting model, integrations, timeline
6. **Next Steps** — clear call to action

---

## Writing Standards

### Voice & Tone
- **Executive, not technical.** The reader is a VP Engineering or CTO deciding whether to take a meeting — not evaluating architecture.
- **Numbers, not adjectives.** Replace every "significantly reduces" with the actual percentage or dollar figure.
- **Problem-first, product-second.** The first page should be entirely about the prospect's pain. BuildWright doesn't appear until page 2.
- **Confident but honest.** Use validated evidence (HIGH confidence from product_hypothesis.md). Flag anything at MEDIUM confidence with softer language.

### BuildWright-Specific Rules
- BuildWright is one word, capital B and W.
- **Open with practitioner authority before the problem statement.** First section should establish in 2-3 sentences why BuildWright has standing: Srikanth and Pochadri built engineering orgs inside enterprise SaaS, saw this pattern firsthand, and spent 18 months studying it across multiple enterprise teams before building anything. This shifts the reader's frame from "vendor pitch" to "practitioner insight."
- Lead with **"Your engineers spend 70% of every ticket investigating — not fixing."**
- Position against **the senior engineer who "just knows"** — "What happens when they leave?"
- Emphasize **diagnosis-only** — BuildWright never executes changes. This is the #1 trust-builder.
- Outcome framing: **"SLA compliance without headcount growth."**
- Reference the **compounding intelligence** thesis — the platform gets smarter with every ticket.
- **Include the design partner proof point.** Default reference: "We're validating this with a Fortune 500 fintech company — 3,600 tickets/month, 280-person support org — that has completed infosec review and is now in active pilot." Use this in the evidence section. Adjust anonymization if customer has approved more specificity.

### SaaS-Specific Rules
- BuildWright is a **fully managed, multi-tenant SaaS platform** — no infrastructure for the customer to provision.
- Integrations use **standard OAuth or API tokens** — no agents to install, no network changes.
- Timeline is **days, not weeks** — Day 1 connect, Day 2 first diagnoses, Week 2 baseline KPIs.
- The "30 day trial, zero commitment" offer applies.
- No infrastructure cost tables — the customer has zero infrastructure cost.

### What to Avoid
- Naming specific competitors (Resolve AI, Sourcegraph, etc.) — this is a prospecting doc, not a battle card
- Internal implementation details (Quarkus, Hibernate, CDI, Panache)
- Over-promising on accuracy — use "80%+ diagnosis accuracy at Month 3" not "perfect diagnoses"
- Generic AI hype ("revolutionary", "game-changing", "leverage AI")
- Feature lists — keep it to outcomes and workflows
- Enterprise/single-tenant language — this skill produces SaaS briefs only

---

## Source Document Instructions

Read the following docs and extract as indicated:

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_hypothesis.md` | H1 (70/30 split evidence), H2 (fragmentation evidence), H3 (AI owns investigation thesis). Use confirmed evidence only. |
| `docs/product/product_strategy_deck.md` | Positioning recommendations (#1 lead with outcome, #3 position against senior engineer), TAM data, competitive gap summary |
| `docs/product/01_unspoken_insights.md` | Insight #1 (investigation has no line item), Insight #4 (real competition is the senior engineer) |
| `docs/market/market_reviews.md` | Stripe Developer Coefficient (42% maintenance), DuploCloud (52% context switching), tool fragmentation stats (6-21 tools) |
| `docs/customer/HighRadius/highradius-treasury-scope-v4.md` | Cost math structure (Section 1), outcome metrics (Section 2), workflow (Section 5) — adapt for SaaS model |
| `docs/competitive/competitor_landscape.md` | Category gap summary — BuildWright's niche is unoccupied (for "no existing tool solves this" framing) |

### Anonymization Rules

When using customer evidence:
- Replace all customer names with anonymized descriptions ("a Fortune 500 fintech company", "enterprise design partner")
- Replace specific product names with generic terms ("treasury platform", "contract management system")
- Replace person names with role titles ("VP Engineering", "Customer Success Sr. Director")
- Keep quotes but anonymize attribution: "VP Engineering at a $500M ARR SaaS company"

---

## Output Conventions

- **Filename:** `buildwright-solution-brief-saas.md` (generic) or `buildwright-solution-brief-[prospect].md` (customized)
- **Directory:** `gtm/sales_enablement/`
- **Format:** Markdown (styled for export to Google Docs via `integrations/google/markdown_to_doc.py`)
- **Length:** 4-6 pages when rendered (approximately 2,500-3,500 words)
- **Apply style:** Reference `buildwright-doc-style.mdc` for typography and colors

---

## Email Hook

Every solution brief should be accompanied by an email hook. The hook:
- Opens with the problem in hours, not percentages — make the reader feel the wasted time
- Connects to a customer-visible impact ("while your customer is blocked")
- Shows the annual cost at the prospect's engineer rate
- Ends with a zero-friction offer (trial, assessment), not a sales pitch

**Template:**
> 70% of issue resolution time is investigation. On an 8-hour SLA, that's 5+ hours per ticket spent tracing code, reading logs, and figuring out what happened while your customer is blocked.
>
> At [VOLUME] tickets/month, that's $[COST]/year (at $[RATE] per hour) in investigation alone. We built a platform that does the investigation in under 5 minutes. The attached brief shows the math at your scale.
>
> We offer a 30-minute investigation cost assessment and a 30 day trial, zero commitment.

**Hook math:** Use SLA-window investigation time (70% of SLA hours) for the hook — this is the number the reader feels. The brief itself uses the conservative average (2 hours) for the ROI tables. The gap between hook and brief is honest: the hook shows worst-case SLA tickets, the brief shows the blended average.

---

## Generation Workflow

1. Ask intake questions (or use provided answers / defaults for generic brief)
2. Read source documents per the extraction table above
3. Read the reference brief at `gtm/sales_enablement/buildwright-solution-brief-saas.md` for structure and tone
4. Calculate cost math using prospect's ticket volume and engineer cost:
   - Monthly investigation hours = tickets × 2 hours (average investigation time per ticket)
   - Monthly investigation cost = hours × engineer_hourly_rate
   - Annual investigation cost = monthly × 12
5. Draft each section following the reference brief's structure
6. Anonymize all customer references per anonymization rules
7. Cross-check all claims against source documents (only use HIGH/MEDIUM confidence evidence)
8. Verify BuildWright terminology and positioning rules
9. Generate the email hook with prospect-specific numbers
10. Save to `gtm/sales_enablement/buildwright-solution-brief-[prospect].md`
11. Optionally publish to Google Docs via `integrations/google/markdown_to_doc.py`
