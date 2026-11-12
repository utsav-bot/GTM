# BuildWright GTM — Claude Code Context

## What This Project Is

A SaaS go-to-market content engine for **BuildWright** — a product that solves the Investigation Tax problem (engineering teams spend ~70% of every ticket on investigation, 30% on fixing). Srikanth Gaddam is the founder. This workspace generates all GTM artifacts: LinkedIn/X content, blog posts, battle cards, landing pages, email sequences, solution briefs, and more.

---

## Directory Layout

```
docs/          → Source truth (product thesis, customer research, competitive intel, forums)
gtm/           → All generated output artifacts
  content/     → LinkedIn (personal + company page), X, blog posts + content repositories (signals, ideas, hooks, creators, voice)
  positioning/ → ICP, personas, messaging frameworks
  sales_enablement/ → Battle cards, solution briefs, objection handling
  campaigns/   → Landing pages, email sequences, ads
  product_marketing/ → Launch plans, feature announcements
  customer_success/  → Onboarding, expansion playbooks
skills/        → Full skill definitions (read these before generating any artifact)
templates/     → Structural scaffolds (10 templates, filled by skills)
integrations/  → Python Google Workspace SDK (Docs, Sheets, Slides)
```

---

## Skill Router

Match the user's request to the right skill and read the full `SKILL.md` before generating.

| Request type | Skill | Template | Output dir |
|---|---|---|---|
| LinkedIn post, X post, daily content, content engine | `skills/content-engine/SKILL.md` | None | `gtm/content/linkedin/` + `gtm/content/linkedin-company/` + `gtm/content/x/` |
| Blog post, article, thought leadership | `skills/write-blog-post/SKILL.md` | `templates/blog-post-template.md` | `gtm/content/` |
| Battle card, competitive card, vs [competitor] | `skills/create-battle-card/SKILL.md` | `templates/battle-card-template.md` | `gtm/sales_enablement/` |
| Email sequence, nurture, outreach, drip | `skills/generate-email-sequence/SKILL.md` | `templates/email-sequence-template.md` | `gtm/campaigns/` |
| Client email, prospect email, follow-up, intro request, reply draft | `skills/client-communication/SKILL.md` | None | Draft in chat; Srikanth sends |
| Case study, customer story | `skills/build-case-study/SKILL.md` | `templates/case-study-template.md` | `gtm/content/` |
| Sales deck, pitch deck | `skills/draft-sales-deck/SKILL.md` | `templates/sales-deck-template.md` | `gtm/sales_enablement/` |
| Landing page, web copy | `skills/write-landing-page/SKILL.md` | `templates/landing-page-template.md` | `gtm/campaigns/` |
| Launch plan, GA plan | `skills/create-launch-plan/SKILL.md` | `templates/launch-plan-template.md` | `gtm/product_marketing/` |
| Onboarding guide, getting started | `skills/build-onboarding-guide/SKILL.md` | `templates/onboarding-guide-template.md` | `gtm/customer_success/` |
| Solution brief, prospect brief | `skills/create-solution-brief/SKILL.md` | `templates/solution-brief-template.md` | `gtm/sales_enablement/` |
| Cold outreach, daily batch, follow-ups, pipeline report, meeting prep, reply handling, competitor discovery | `skills/outreach-agent/SKILL.md` | None | Google Sheet `outreach-tracker` (ID in skill) |
| ICP assessment, "does X fit our ICP", company URL or name to evaluate, should we target X | `skills/assess-icp/SKILL.md` | None | Google Sheet `outreach-tracker` (ID in skill) |

Always read source documents from `docs/` at generation time. Never hardcode content.

**Customer context lives in `docs/customer/customer-summaries.md`.** One summary per account. Call transcripts, email trails, pricing and contract terms are kept in the internal repo and are not part of this export. Do not contact anyone named there without checking with Srikanth.

---

## Content Engine — Essentials

The full rules live in `skills/content-engine/SKILL.md`: source documents, research procedure, pillar rotation, voice guide, draft format, accuracy checks and the publish steps. Read it before drafting any post. Only the rules that must never be missed are repeated here.

**Repositories to read and update every run**
- `gtm/content/linkedin/_index.md`: Srikanth's post log with performance and a Format column. Check what has worked before choosing an angle.
- `gtm/content/linkedin-pochadri/_index.md`: Pochadri's posts (technical, engineering audience).
- `gtm/content/linkedin-company/_index.md`: company page (blog shares).
- `gtm/content/repositories/hooks/linkedin-hooks.md`: opening lines from real calls and talks, ranked. Pick from here first.
- `gtm/content/repositories/ideas/_index.md` and `signals/_index.md`: angles and research, with used/fresh status.

**What the data shows (34 posts logged, Nov 2026):** stories travel, frameworks don't. The top four posts are all stories (11,533 / 3,139 / 2,529 / 2,194 impressions); no argument-led post passed 1,900. Surprising openers reach ~53% out-of-network, thesis openers ~30%. Comments are the gap: 6 across 13 Sep–Oct posts.

**Non-negotiables**
- Lead with a story: a specific scene, person or event. A surprising one-line claim is second choice.
- Close on a question the reader can answer from their own work, with nothing after it.
- No numbered or bulleted listicles. No product walkthroughs. At most one BuildWright mention, at the end.
- No links in the post body. No repeating a post's core point within three weeks.
- No em dashes (max one per post), no emoji, never start with "I", max 3 hashtags at the end.
- Cold reader test: every sentence must work for a VP Engineering who has never heard of Srikanth. Every "we" must have a clear referent.
- Every statistic traces to a source in `docs/` or the signals log. Quotes are verbatim.

**After a post is published:** save it to the platform's `published/` folder, add the row (with Format) to its `_index.md`, and mark the idea and hook `used`.

---

## File Naming Convention

All output files: `YYYY-MM-DD-slug.md` (e.g., `2026-03-26-investigation-tax.md`)

## Brand Conventions
- "BuildWright" — one word, capital B and W. Always.
- Primary competitor: **PlayerZero** (highest — same problem, same core use case; differs on segment, they are mid-market, BuildWright is Fortune 500 enterprise). Then Resolve AI (high), Devin and Factory AI (medium). Sierra and Decagon are large horizontal players; Pylon is ticketing/deflection; Resolve AI and incident.io sit on the adjacent observability layer.
- TAM: $3-6B conservative
- Proof points: Unilog (paid customer, live since Sep 2026; 70% diagnosis accuracy gate crossed 2026-10-08), HighRadius (design partner; origin of the support focus), BrassRing (engineering team call 2026-11-06, trial under discussion)
