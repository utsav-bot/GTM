# Agent Skills

This directory holds Cursor agent skills for BuildWright GTM. Each skill teaches the agent a specialized capability for generating GTM documents grounded in source materials from `docs/`.

## How Skills Work

1. User asks to create a GTM artifact (e.g., "write a blog post about the investigation bottleneck")
2. The skill router (`.cursor/rules/buildwright-gtm-skills.mdc`) matches the request to the correct skill
3. The skill reads source docs from `docs/`, applies BuildWright positioning, and fills the template
4. Output is saved to the appropriate `gtm/` subdirectory

## Skill Inventory

| Skill | Directory | What It Does | Template | Output |
|-------|-----------|-------------|----------|--------|
| Write Blog Post | `write-blog-post/` | Thought leadership grounded in product thesis and market evidence | `blog-post-template.md` | `gtm/content/` |
| Create Battle Card | `create-battle-card/` | Competitive positioning cards for sales enablement | `battle-card-template.md` | `gtm/sales_enablement/` |
| Generate Email Sequence | `generate-email-sequence/` | Outreach and nurture sequences by persona | `email-sequence-template.md` | `gtm/campaigns/` |
| Build Case Study | `build-case-study/` | Customer success stories from call reviews and engagement data | `case-study-template.md` | `gtm/content/` |
| Draft Sales Deck | `draft-sales-deck/` | Slide-by-slide presentation content for sales meetings | `sales-deck-template.md` | `gtm/sales_enablement/` |
| Write Landing Page | `write-landing-page/` | Conversion-optimized page copy by persona and traffic source | `landing-page-template.md` | `gtm/campaigns/` |
| Create Launch Plan | `create-launch-plan/` | Tiered launch plans with channel strategy and timelines | `launch-plan-template.md` | `gtm/product_marketing/` |
| Build Onboarding Guide | `build-onboarding-guide/` | Phased customer onboarding with trust progression milestones | `onboarding-guide-template.md` | `gtm/customer_success/` |

## Skill Structure

Each `SKILL.md` follows a consistent pattern:

1. **Metadata** — name, description, source doc references
2. **Intake questions** — what to ask before generating
3. **Document structure** — mandatory sections (references the template)
4. **Writing standards** — tone, voice, BuildWright terminology, positioning rules
5. **Source document instructions** — which `docs/` to read, what to extract
6. **Output conventions** — naming, directory, format
7. **Generation workflow** — step-by-step execution

## Adding a New Skill

1. Create a new directory: `skills/<skill-name>/`
2. Add a `SKILL.md` following the structure above
3. Create a matching template in `templates/<skill-name>-template.md`
4. Add a routing entry in `.cursor/rules/buildwright-gtm-skills.mdc`
5. Update this README
