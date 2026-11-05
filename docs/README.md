# Document Intake

Source documents that inform GTM skills and content generation. Skills reference these paths directly at generation time.

## Folder Structure

| Folder | What to put here |
|--------|-----------------|
| `product/` | Product specs, hypotheses, strategy, roadmaps, architecture docs |
| `competitive/` | Competitor analyses, feature comparisons, win/loss reports |
| `customer/` | Customer call reviews, scope docs, discovery summaries |
| `market/` | Market research, TAM/SAM/SOM analyses, industry reports |
| `forums/` | Practitioner discussions, Reddit threads, community insights |
| `positioning/` | ICP definitions, persona research, messaging frameworks |
| `brand/` | Brand guidelines, tone & voice guides, style guides |
| `sales/` | Sales playbooks, call transcripts, demo scripts, pricing docs |

## Current Inventory

### product/
- `product_hypothesis.md` — core thesis (70/30 investigation split, five sub-hypotheses with confidence levels)
- `product_strategy_deck.md` — positioning, TAM ($3-6B conservative), GTM recommendations
- `01_unspoken_insights.md` — five unspoken truths (invisible problem, tribal knowledge, AI misdirection fear, senior eng competitor, industrialization of diagnosis)
- `02_market_assumptions.md` — three assumptions with fragility ratings
- `04_weakest_links.md` — honest stress tests (Resolve AI differentiation, TAM defensibility, design partnership gaps)

### competitive/
- `competitor_landscape.md` — Resolve AI (HIGH), Devin (MEDIUM-HIGH), Factory AI (MEDIUM), Sourcegraph (LOW-MEDIUM), Cursor (LOW), Copilot (LOW), Lovable/Bolt (NEGLIGIBLE)

### customer/
- `HighRadius/highradius-treasury-scope-v4.md` — scope doc for design partnership
- `HighRadius/calls/reviews/Customer1_Murali_HighRadius_Review.md` — VP Eng call (Feb 2026), redirected to support persona, score 14/25
- `HighRadius/calls/reviews/Customer2_Somnath_HighRadius_Review.md` — Eng Manager call (Mar 2026), confirmed 70/30, Phase 1 = analysis acceleration
- `iCertis/calls/reviews/iCertis_Discovery_Support_Summary.md` — discovery stage, L1/L2 augmentation need

### market/
- `market_reviews.md` — category gaps (ticketing, monitoring, code search, copilots), tool fragmentation evidence (6-21 tools)

### forums/
- `reddit_forum_threads.md` — practitioner language, brownfield gap, "time to start debugging" metric

### Empty folders
`positioning/`, `brand/`, `sales/` — no documents yet.

## Supported Formats

Markdown (`.md`) preferred. Also accepts `.txt`, `.pdf`, `.docx`.

## How Documents Become Skills & Rules

1. Add your document to the appropriate folder
2. Reference it when asking the agent to build a skill or rule
3. The agent extracts key information and encodes it into `skills/` or `.cursor/rules/`

## Naming Convention

```
product/feature-spec-auth-module.md
competitive/competitor-acme-comparison-q1-2026.md
customer/interview-enterprise-pilot-2026-03.md
```
