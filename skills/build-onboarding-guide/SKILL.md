# Skill: Build Onboarding Guide

**Description:** Creates customer onboarding guides with phased milestones, setup checklists, and adoption playbooks tailored to each customer's environment.

**Source Docs:**
- `docs/product/product_hypothesis.md` — trust progression model, four memory layers
- `docs/customer/` — customer-specific context (tool stack, team structure, SLA targets)
- `docs/product/product_strategy_deck.md` — onboarding-relevant positioning and risk framing

**Template:** `templates/onboarding-guide-template.md`
**Output Directory:** `gtm/customer_success/`

---

## Intake Questions

Before generating, ask the user:

1. **Which customer?** Name and folder path in `docs/customer/` (or "generic" for a template-level guide)
2. **Customer's tool stack:** What systems does their support team use? (Salesforce, Jira, Elastic, MySQL, etc.)
3. **Team size and structure:** How many support engineers? L1/L2/L3 tiers? SWAT team?
4. **SLA targets:** What are their current SLA commitments?
5. **Phase 1 scope:** What's the agreed starting point? (e.g., investigation acceleration for one product line)
6. **Timeline:** Target go-live date and total onboarding duration

---

## Document Structure

Follow the template at `templates/onboarding-guide-template.md`. Mandatory sections:

1. **Welcome & Overview** — expectations, onboarding team contacts
2. **Phase 1: Foundation (Week 1-2)** — setup checklist, baseline metrics
3. **Phase 2: First Value (Week 3-4)** — first 10 tickets, L0 workflow, guided walkthrough
4. **Phase 3: Team Adoption (Week 5-8)** — full team rollout, adoption milestones, friction playbook
5. **Phase 4: Optimization (Week 9+)** — trust level advancement, expansion, compounding value
6. **Resources** — links to documentation, support, feedback
7. **Onboarding Checklist** — master go/no-go list

---

## Writing Standards

### Voice & Tone
- **Supportive and clear.** The customer should feel guided, not overwhelmed.
- **Outcome-oriented.** Each phase ends with a tangible milestone, not an activity list.
- **Realistic.** Set expectations honestly — L0 first, trust builds over weeks.

### BuildWright-Specific Onboarding Concepts

#### Trust Progression (Core Framework)

The onboarding guide is structured around BuildWright's trust progression model:

| Level | Name | What BuildWright Does | Onboarding Phase | Success Indicator |
|-------|------|----------------------|-----------------|-------------------|
| L0 | Suggest | Provides investigation context and hypothesis | Phase 2 | Team finds suggestions useful >50% of the time |
| L1 | Draft | Drafts RCA reports and proposed fixes | Phase 3-4 | Drafts require minor edits, not rewrites |
| L2 | Execute with Review | Submits fix PRs for human review | Post-onboarding | PRs are approved >70% of the time |
| L3 | Auto-resolve | Handles end-to-end with audit trail | Long-term | Reserved for well-understood issue patterns |

#### Four Memory Layers

Explain to customers how BuildWright's intelligence compounds during onboarding:

1. **Episodic memory** — learns from each ticket investigation
2. **Knowledge graph** — maps relationships across codebase, services, and teams
3. **Procedural patterns** — recognizes recurring investigation paths
4. **Code intelligence** — deep understanding of their specific codebase

#### Baseline Metrics

Always capture before go-live:

| Metric | Why It Matters |
|--------|---------------|
| Average investigation time per ticket | Primary TTRCH baseline |
| Escalation rate (L1→L2→L3) | Shows investigation completeness improvement |
| SLA compliance rate | The outcome metric leadership cares about |
| Tools used per investigation | Shows fragmentation reduction |
| Time from ticket to first meaningful action | "Time to start debugging" from practitioner language |

### Customer-Specific Customization

When generating for a specific customer, use call review data:

#### HighRadius Example Data
- **Tool stack:** Salesforce, Jira, Bouncer/Elastic, MySQL/Aurora, Product UI, IMS
- **Team:** SWAT team led by Satish, newer product lines (Treasury) as priority
- **Pain:** 4-8 hour SLAs, 70/30 investigation-to-fix confirmed by Somnath
- **Phase 1:** Analysis acceleration — not auto-fix
- **Champion:** Murali (VP Eng), Somnath (Eng Manager)

#### iCertis Example Data
- **Pain:** Diagnosis consumes most effort, context fragmented across systems and people
- **Need:** L1/L2 augmentation (contextual first response, investigation context assembly)
- **Stage:** Discovery — not yet onboarding

### Handling the Friction Playbook

Common friction points and responses should be customized per customer:

| Friction Pattern | Root Cause | Response |
|-----------------|------------|----------|
| "It missed context from X" | Integration gap | Prioritize connecting that system |
| "The hypothesis was wrong" | Expected at L0 — context still building | Rate it so BuildWright learns; review accuracy trend weekly |
| "My team doesn't trust it" | Natural skepticism | Start with resolved tickets as validation exercises |
| "It's another tool" | Workflow friction | Embed in their existing ticket system, not a separate interface |
| "Senior engineers don't use it" | Perceived as junior-tier tool | Position as "investigation accelerator that captures their knowledge" |

### What to Avoid
- Rushing to L1/L2 before L0 is validated
- Overpromising accuracy in week 1 — context compounds, it gets better
- Generic guides that don't reference the customer's actual tool stack
- Skipping baseline metrics — impossible to show value without them
- Framing BuildWright as a "replacement" for team members

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/customer/[Company]/calls/reviews/*.md` | Tool stack, team structure, SLA targets, Phase 1 scope, champion details |
| `docs/customer/[Company]/*.md` | Scope docs for agreed deliverables and timeline |
| `docs/product/product_hypothesis.md` | Trust progression model (H3), compounding context (H4) |
| `docs/product/product_strategy_deck.md` | Phase 1 recommendations, risk framing for setting expectations |
| `docs/product/04_weakest_links.md` | Accuracy expectations — be honest about early-stage performance |

---

## Output Conventions

- **Filename:** `onboarding-guide-[company-slug].md` (e.g., `onboarding-guide-highradius.md`) or `onboarding-guide-generic.md`
- **Directory:** `gtm/customer_success/`
- **Format:** Markdown with tables and checklists

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. If customer-specific: read all documents in `docs/customer/[Company]/`
3. Read `docs/product/product_hypothesis.md` for trust progression and memory layers
4. Read `docs/product/product_strategy_deck.md` for Phase 1 recommendations
5. Read the template at `templates/onboarding-guide-template.md`
6. Customize phases, timelines, and friction playbook for the customer
7. Insert customer-specific tool stack, team structure, and SLA data
8. Verify baseline metrics are defined and measurable
9. Run the onboarding checklist from the template
10. Save to `gtm/customer_success/onboarding-guide-[company-slug].md`
