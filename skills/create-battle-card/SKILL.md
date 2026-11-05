# Skill: Create Battle Card

**Description:** Builds competitive battle cards that equip sales with positioning, objection handling, and landmines for specific competitors.

**Source Docs:**
- `docs/competitive/competitor_landscape.md` — threat levels, differentiation axes, competitive positioning
- `docs/product/product_hypothesis.md` — core thesis and defensibility arguments
- `docs/product/product_strategy_deck.md` — positioning, competitive defense strategy

**Template:** `templates/battle-card-template.md`
**Output Directory:** `gtm/sales_enablement/`

---

## Intake Questions

Before generating, ask the user:

1. **Which competitor?** Name the specific competitor (or "all" for the full set from competitor_landscape.md)
2. **Deal context:** Is this for a specific deal or general enablement?
3. **Audience:** Account executives, solutions engineers, or both?
4. **Known objections:** Any specific objections coming up in conversations?

---

## Document Structure

Follow the template at `templates/battle-card-template.md`. Mandatory sections:

1. **Header** — competitor name, threat level, last updated, owner
2. **Quick Summary** — 2-3 sentences on what they do and why they come up
3. **Positioning Comparison** — side-by-side table on key dimensions
4. **Where We Win** — evidence-backed advantages
5. **Where They Win** — honest assessment of their strengths
6. **Landmines to Set** — questions that expose competitor gaps
7. **Objection Handling** — response scripts for common pushback
8. **Trap Plays** — strategies for different competitive scenarios
9. **Key Proof Points** — evidence that supports our positioning

---

## Writing Standards

### Voice & Tone
- **Direct and actionable.** Sales reps read this mid-deal — no essays.
- **Honest about weaknesses.** Credibility with the sales team requires candor.
- **Evidence-grounded.** Every claim maps to a source doc or customer conversation.

### BuildWright-Specific Positioning

Use these differentiation axes from `docs/competitive/competitor_landscape.md`:

| Axis | BuildWright Position |
|------|---------------------|
| **Entry point** | Support ticket / customer issue (not alert, not code review) |
| **Persona** | Support engineer, VP Engineering (not SRE, not developer) |
| **Environment** | Brownfield / production (not greenfield) |
| **Workflow** | Ticket → Context Assembly → RCA → Fix PR (end-to-end) |
| **Intelligence** | Compounding enterprise context — 4 memory layers (not stateless) |
| **Trust model** | Progressive: L0 Suggest → L1 Draft → L2 Execute → L3 Auto-resolve |

### Competitor-Specific Framing

- **Resolve AI (HIGH):** They're infra/SRE, we're application/support. They start from alerts, we start from tickets. Ask: "Do your support engineers use PagerDuty, or do they start in Salesforce/Zendesk?"
- **Devin (MEDIUM-HIGH):** They build new code, we investigate existing code. Ask: "Is your bottleneck writing new features or diagnosing production issues?"
- **Factory AI (MEDIUM):** They automate dev workflows, we automate investigation. Different buying center.
- **Sourcegraph (LOW-MEDIUM):** Code search is one step in investigation, not the whole workflow.
- **Cursor/Copilot (LOW):** IDE-native, developer-facing, greenfield-optimized. Different persona entirely.

### What to Avoid
- Trash-talking competitors — focus on differentiation, not disparagement
- Claiming capabilities BuildWright doesn't have yet
- Generic "we're better" without evidence
- Overlong cards — one page front, one page back (metaphor for digital)

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/competitive/competitor_landscape.md` | Threat levels, positioning gaps, differentiation per competitor |
| `docs/product/product_hypothesis.md` | H3 (AI can own investigation) and H4 (context compounds) as win themes |
| `docs/product/product_strategy_deck.md` | Competitive defense section, positioning language |
| `docs/product/04_weakest_links.md` | Resolve AI differentiation risk, honest constraints for "where they win" |
| `docs/customer/` (call reviews) | Real deal dynamics, what customers actually ask about |

---

## Output Conventions

- **Filename:** `battle-card-[competitor-slug].md` (e.g., `battle-card-resolve-ai.md`)
- **Directory:** `gtm/sales_enablement/`
- **Format:** Markdown with tables
- **Length:** Scannable — aim for under 800 words per card

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read `docs/competitive/competitor_landscape.md` for the target competitor
3. Read `docs/product/product_hypothesis.md` and `docs/product/product_strategy_deck.md` for positioning
4. Read `docs/product/04_weakest_links.md` for honest constraints
5. Read the template at `templates/battle-card-template.md`
6. Generate the battle card following template structure
7. Verify all claims are traceable to source docs
8. Run the maintenance checklist from the template
9. Save to `gtm/sales_enablement/battle-card-[competitor-slug].md`
