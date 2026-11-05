# Skill: Create Launch Plan

**Description:** Structures product and feature launch plans with positioning, channel strategy, timeline, and cross-functional coordination.

**Source Docs:**
- `docs/product/product_strategy_deck.md` — strategic context, positioning, go-to-market recommendations
- `docs/product/product_hypothesis.md` — thesis context for framing launches within the broader narrative

**Template:** `templates/launch-plan-template.md`
**Output Directory:** `gtm/product_marketing/`

---

## Intake Questions

Before generating, ask the user:

1. **What's launching?** Feature name and one-line description
2. **Launch tier:** Tier 1 (major — new capability), Tier 2 (significant — major enhancement), or Tier 3 (incremental — improvement)?
3. **Target date:** When does this need to ship?
4. **Primary persona:** Who benefits most from this launch?
5. **Key message:** If the audience remembers one thing, what is it?
6. **Dependencies:** Any prerequisites — design partnership feedback, integrations, content approvals?

---

## Document Structure

Follow the template at `templates/launch-plan-template.md`. Mandatory sections:

1. **Launch Metadata** — name, tier, date, owner, source docs
2. **Launch Overview** — what's launching, strategic context, success metrics
3. **Positioning & Messaging** — one-line positioning, key messages, what it's NOT
4. **Audience & Channels** — primary audience, channel plan with owners and dates
5. **Content & Assets Needed** — must-have vs nice-to-have, cross-references to other skills
6. **Timeline** — T-14, T-7, T-0, T+7 milestones
7. **Risk & Contingency** — risk table with mitigations
8. **Launch Checklist** — go/no-go items

---

## Writing Standards

### Voice & Tone
- **Operational and clear.** This is an execution document — no marketing fluff.
- **Cross-functional.** Written for product, marketing, sales, and CS to all use.
- **Actionable.** Every item has an owner and a date.

### Tier-Based Scoping

| Element | Tier 1 (Major) | Tier 2 (Significant) | Tier 3 (Incremental) |
|---------|---------------|---------------------|---------------------|
| Blog post | Required | Required | Optional (changelog) |
| Sales deck update | Required | Recommended | Not needed |
| Email to customers | Required | Required | In-app only |
| Landing page | Required | Optional | Not needed |
| Case study | If available | Not needed | Not needed |
| Sales enablement session | Required | Recommended | Not needed |
| Social media | Multi-post | Single post | Not needed |
| Timeline | 4 weeks | 2 weeks | 1 week |

### BuildWright-Specific Launch Context

- Frame every launch within the **investigation acceleration** narrative — how does this feature reduce TTRCH or expand context?
- Connect to the **trust progression model** — does this feature enable a new trust level (L0→L1→L2→L3)?
- Reference the **design partnership** if the feature was built with partner feedback (HighRadius, iCertis)
- For Tier 1 launches, include positioning against the **category gap** from `docs/market/market_reviews.md`
- Use the **"SLA compliance without headcount growth"** umbrella outcome where applicable

### Cross-Referencing Other Skills

The launch plan should reference other skills for content creation:

| Asset | Skill to Use |
|-------|-------------|
| Blog post | `skills/write-blog-post/SKILL.md` |
| Case study | `skills/build-case-study/SKILL.md` |
| Sales deck update | `skills/draft-sales-deck/SKILL.md` |
| Landing page | `skills/write-landing-page/SKILL.md` |
| Email announcement | `skills/generate-email-sequence/SKILL.md` |
| Battle card update | `skills/create-battle-card/SKILL.md` |

### What to Avoid
- Launch plans without success metrics — every launch needs measurable outcomes
- Skipping the "What it's NOT" section — prevents over-promise and misinterpretation
- Assigning all items to one person — distribute ownership
- Tier 3 launches with Tier 1 plans — scope the plan to the launch size

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_strategy_deck.md` | Strategic context, positioning recommendations, risk framing |
| `docs/product/product_hypothesis.md` | Which hypothesis this feature validates or advances |
| `docs/product/02_market_assumptions.md` | Assumption fragility — is this launch testing a key assumption? |
| `docs/customer/` | Design partner feedback that motivated this feature |
| `docs/competitive/competitor_landscape.md` | Competitive context — does this close a gap or extend a lead? |

---

## Output Conventions

- **Filename:** `launch-plan-[feature-slug].md` (e.g., `launch-plan-context-assembly-v2.md`)
- **Directory:** `gtm/product_marketing/`
- **Format:** Markdown with tables and checklists

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read `docs/product/product_strategy_deck.md` for strategic context
3. Read `docs/product/product_hypothesis.md` to identify which hypothesis this launch serves
4. If partner-driven: read relevant `docs/customer/` materials
5. Read the template at `templates/launch-plan-template.md`
6. Determine tier-appropriate scope using the scoping table
7. Generate the launch plan following template structure
8. Assign placeholder owners and dates for all action items
9. Cross-reference skills needed for content creation
10. Run the launch checklist from the template
11. Save to `gtm/product_marketing/launch-plan-[feature-slug].md`
