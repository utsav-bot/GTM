# Templates

Reusable structural templates for GTM artifacts. Skills reference these templates when generating content. Templates define the skeleton; skills teach how to fill it with BuildWright-specific positioning.

## Template Inventory

| Template | File | Used By Skill | Output Directory |
|----------|------|--------------|-----------------|
| Blog Post | `blog-post-template.md` | `skills/write-blog-post/` | `gtm/content/` |
| Battle Card | `battle-card-template.md` | `skills/create-battle-card/` | `gtm/sales_enablement/` |
| Email Sequence | `email-sequence-template.md` | `skills/generate-email-sequence/` | `gtm/campaigns/` |
| Case Study | `case-study-template.md` | `skills/build-case-study/` | `gtm/content/` |
| Sales Deck | `sales-deck-template.md` | `skills/draft-sales-deck/` | `gtm/sales_enablement/` |
| Landing Page | `landing-page-template.md` | `skills/write-landing-page/` | `gtm/campaigns/` |
| Launch Plan | `launch-plan-template.md` | `skills/create-launch-plan/` | `gtm/product_marketing/` |
| Onboarding Guide | `onboarding-guide-template.md` | `skills/build-onboarding-guide/` | `gtm/customer_success/` |

## Template vs. Skill

- **Templates** define _structure_ — sections, order, metadata fields, checklists
- **Skills** define _content strategy_ — what to write, how to source evidence, BuildWright positioning rules, intake questions, generation workflow

Templates are intentionally generic enough to survive positioning pivots. Skills encode the current product thesis.

## Adding a Template

1. Create `templates/<name>-template.md`
2. Define all mandatory sections with placeholder guidance in brackets
3. Include a writing checklist at the bottom
4. Create a matching skill in `skills/<name>/SKILL.md` that references the template
5. Add a routing entry in `.cursor/rules/buildwright-gtm-skills.mdc`
6. Update this README
