# Skill: Write Landing Page

**Description:** Generates landing page copy structured for conversion, grounded in BuildWright's positioning and market evidence.

**Source Docs:**
- `docs/product/product_hypothesis.md` — core thesis, pain evidence, differentiation
- `docs/product/product_strategy_deck.md` — positioning language, outcome framing
- `docs/market/market_reviews.md` — category gaps for differentiation section
- `docs/product/01_unspoken_insights.md` — hooks and reframe angles

**Template:** `templates/landing-page-template.md`
**Output Directory:** `gtm/campaigns/`

---

## Intake Questions

Before generating, ask the user:

1. **Page type:** Homepage, product page, use-case page, campaign landing page, or event page?
2. **Target persona:** VP Engineering, Head of Support, Support Engineer, or CTO?
3. **Traffic source:** Organic search, paid ads, email, social, or event?
4. **Primary CTA:** Demo request, waitlist signup, contact sales, download resource, or free trial?
5. **Key differentiator to emphasize:** Investigation acceleration, compounding context, support-native workflow, or trust progression?
6. **Proof points available:** Any customer quotes, metrics, or logos approved for use?

---

## Document Structure

Follow the template at `templates/landing-page-template.md`. Mandatory sections:

1. **Above the Fold** — hero headline, subhead, CTA, social proof bar
2. **Problem Section** — 3 pain points with evidence, stat callout
3. **Solution Section** — how it works in 3-4 steps, product visual placeholder
4. **Differentiation Section** — category comparison grid
5. **Social Proof Section** — customer quote and metric callouts
6. **Final CTA Section** — headline, button, objection buster

---

## Writing Standards

### Voice & Tone
- **Outcome-first.** Headlines state what changes for them, not what BuildWright is.
- **Scannable.** Every section has one job. Readers skim — make each heading carry meaning.
- **Specific.** "Cut investigation from 4 hours to 35 minutes" beats "improve efficiency."

### Section-by-Section Guidance

#### Hero Section
- **Headline formula:** [Outcome the persona wants] + [without the thing they fear]
  - Example: "Resolve Support Tickets in Minutes, Not Hours"
  - Example: "SLA Compliance Without Headcount Growth"
- **Subhead:** Explain the mechanism in one line
  - Example: "BuildWright assembles context across your tools and codebases to surface root cause hypotheses — so your team fixes instead of searches."
- **CTA button:** Action verb + outcome (not "Learn More")
  - Good: "See How It Works", "Start a Pilot", "Book a Demo"
  - Bad: "Learn More", "Get Started", "Click Here"

#### Problem Section
- Use the three strongest pain points for the target persona:
  - **VP Eng:** Investigation waste, headcount pressure, SLA risk
  - **Head of Support:** Escalation rates, knowledge loss, team burnout
  - **Support Eng:** Tab overload, repeat investigations, context switching
  - **CTO:** Platform fragmentation, build-vs-buy, competitive pressure
- Include the **70/30 stat** as the callout

#### Solution Section
- Map to BuildWright's workflow: Ticket → Context Assembly → Root Cause Hypothesis → Fix PR
- Keep to 3-4 steps maximum
- Each step: short headline + one sentence

#### Differentiation Section
- Use category-level comparison, not competitor names
- Columns: Ticketing Systems | Monitoring Tools | Code Copilots | BuildWright
- Rows: Investigation support, cross-tool context, codebase intelligence, trust progression

#### Social Proof
- **Default design partner reference (use now):** "Actively piloting with a Fortune 500 fintech company — 3,600 tickets/month, 280-person support org. Cleared infosec review." This is real, specific, and available without customer name approval. Use it as the primary proof point until named case studies are approved.
- If customer approval exists: use name, title, company, specific quote
- If no approval: use anonymized ("VP of Engineering at a $200M ARR FinTech")
- Metrics: choose 2-3 from TTRCH, escalation reduction, SLA improvement

### What to Avoid
- Stock photo references — describe product screenshots or diagrams instead
- "Revolutionary", "cutting-edge", "next-generation" — banned modifiers
- Multiple CTAs competing for attention — one primary CTA repeated
- Naming competitors in the comparison grid (use categories)
- Claims beyond validated evidence (check `04_weakest_links.md`)

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_hypothesis.md` | 70/30 split for problem section, H1-H5 for pain framing |
| `docs/product/product_strategy_deck.md` | Positioning headline, outcome language, TAM for credibility |
| `docs/product/01_unspoken_insights.md` | Hook angles for hero headline alternatives |
| `docs/market/market_reviews.md` | Category gaps for differentiation grid |
| `docs/customer/` | Proof points — quotes, metrics (verify approval status) |
| `docs/forums/reddit_forum_threads.md` | Practitioner language for problem section authenticity |
| `docs/product/04_weakest_links.md` | Guardrails on claims |

---

## Output Conventions

- **Filename:** `landing-page-[type]-[persona].md` (e.g., `landing-page-homepage-vpe.md`)
- **Directory:** `gtm/campaigns/`
- **Format:** Markdown with section headers matching page layout
- **Word count:** 500-800 words (total page copy)

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read relevant source documents from `docs/`
3. Read the template at `templates/landing-page-template.md`
4. Select persona-appropriate pain points and headline angles
5. Draft section-by-section following template structure
6. Verify CTA consistency (same primary CTA in hero and final sections)
7. Cross-check all claims against source documents
8. Run the writing rules checklist from the template
9. Save to `gtm/campaigns/landing-page-[type]-[persona].md`
