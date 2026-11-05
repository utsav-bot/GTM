# Skill: Draft Sales Deck

**Description:** Creates presentation outlines and slide-by-slide content for sales conversations, grounded in BuildWright's positioning and competitive differentiation.

**Source Docs:**
- `docs/product/product_strategy_deck.md` — positioning, strategic recommendations, risk framing
- `docs/product/product_hypothesis.md` — core thesis, evidence, confidence levels
- `docs/competitive/competitor_landscape.md` — category positioning and differentiation
- `docs/customer/` — proof points and customer validation

**Template:** `templates/sales-deck-template.md`
**Output Directory:** `gtm/sales_enablement/`

---

## Intake Questions

Before generating, ask the user:

1. **Audience:** Who's in the room? (VP Engineering, Head of Support, CTO, CPO, mixed)
2. **Deal stage:** Discovery, evaluation, proposal, or negotiation?
3. **Company:** Specific prospect (for customization) or generic deck?
4. **Known pain:** Any intel on their specific challenges? (team size, SLA pressure, tool stack)
5. **Competitor context:** Are they evaluating alternatives? Which ones?
6. **Meeting goal:** What's the desired next step from this meeting?

---

## Document Structure

Follow the template at `templates/sales-deck-template.md`. Mandatory slides:

1. **Title** — outcome-driven headline, not product name
2. **The Uncomfortable Truth** — provocative insight with data
3. **The Cost of the Status Quo** — quantified pain
4. **Why Existing Tools Don't Solve This** — category gaps
5. **Introducing BuildWright** — core workflow and differentiators
6. **How It Works** — four memory layers, trust progression
7. **Proof Points** — customer evidence and metrics
8. **Your World** (customized) — prospect-specific observations
9. **Getting Started** — phased approach and clear ask
10. **Appendix** (optional) — technical detail, security, team

---

## Writing Standards

### Voice & Tone
- **Confident but not arrogant.** State the thesis clearly; acknowledge what's unproven.
- **Story-driven.** Headlines carry the narrative even without bullet points.
- **Customized.** The "Your World" slide must reference prospect-specific research.

### Slide-by-Slide Guidance

#### Slide 2: The Uncomfortable Truth
- Lead with the **70/30 split** — "Your best engineers spend 70% of their time searching, not fixing"
- Source: `docs/product/product_hypothesis.md` H1
- Make the audience feel the weight of the problem before offering solutions

#### Slide 3: The Cost of the Status Quo
- Use TAM data from `docs/product/product_strategy_deck.md` — $3-6B (conservative) or $7-10B (total)
- Break down where time goes: tool switching, context gathering, escalation overhead, repeat investigations
- Reference tool fragmentation evidence from `docs/product/product_hypothesis.md` H2

#### Slide 4: Why Existing Tools Don't Solve This
- Category comparison (not competitor comparison): ticketing, monitoring, code search, copilots
- Each category does one thing; none do end-to-end investigation
- Source: `docs/market/market_reviews.md` for category-level positioning

#### Slide 5: Introducing BuildWright
- Core workflow: **Ticket → Context Assembly → Root Cause Hypothesis → Fix PR**
- Three differentiators: enterprise context, compounding intelligence, support-native workflow
- Position as **category creation**: "investigation intelligence", not another copilot

#### Slide 6: How It Works
- **Four memory layers:** Episodic, knowledge graph, procedural, code intelligence
- **Trust progression:** L0 → L1 → L2 → L3 with clear descriptions
- Source: `docs/product/product_hypothesis.md` H3 and H4

#### Slide 7: Proof Points
- Pull from `docs/customer/` — HighRadius pain validation, iCertis discovery insights
- Use practitioner quotes from `docs/forums/reddit_forum_threads.md` if customer data is limited
- Be honest about stage: "design partnership validation" not "production results"

#### Slide 8: Your World (Customized)
- Research the prospect and map their pain to BuildWright capabilities
- If no specific prospect: use ICP template ($100M-$500M ARR, support team of 15+, 4+ hour SLAs)

### What to Avoid
- More than 10 core slides (excluding appendix)
- More than 5 bullets per slide
- Feature lists without connecting to outcomes
- Claiming production results from pilot/design-partnership data
- Competitor names on non-appendix slides unless the prospect raised them

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_strategy_deck.md` | Positioning statement, TAM, strategic recommendations, risk framing |
| `docs/product/product_hypothesis.md` | 70/30 split, sub-hypotheses, confidence levels |
| `docs/product/01_unspoken_insights.md` | "Uncomfortable truths" for Slide 2 angles |
| `docs/competitive/competitor_landscape.md` | Category positioning for Slide 4; competitor detail for appendix only |
| `docs/market/market_reviews.md` | Category gaps for Slide 4 |
| `docs/customer/` | Proof points for Slide 7, customization data for Slide 8 |
| `docs/product/04_weakest_links.md` | Honest constraints — keep claims within validated range |

---

## Output Conventions

- **Filename:** `sales-deck-[audience-or-company].md` (e.g., `sales-deck-highradius.md` or `sales-deck-generic-vpe.md`)
- **Directory:** `gtm/sales_enablement/`
- **Format:** Markdown (slide-per-section with `## Slide N:` headers)
- **Export:** Use `integrations/google/slides.py` for Google Slides export if requested

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read `docs/product/product_strategy_deck.md` and `docs/product/product_hypothesis.md`
3. Read `docs/competitive/competitor_landscape.md` for positioning context
4. If prospect-specific: read relevant `docs/customer/` materials
5. Read the template at `templates/sales-deck-template.md`
6. Generate slide-by-slide content following template structure
7. Customize Slide 8 for the target prospect
8. Verify all data points trace to source docs
9. Run the deck conventions checklist from the template
10. Save to `gtm/sales_enablement/sales-deck-[slug].md`
