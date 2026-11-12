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

## Content Engine — Key Operating Rules

When running the content engine (`skills/content-engine/SKILL.md`), these rules apply. Read the full SKILL.md for complete detail — what follows are the rules dense enough to need fast recall.

### Source Documents (read before drafting)
- `gtm/sales_enablement/buildwright-solution-brief-saas.md` — Investigation Tax messaging, economics, proof points
- `docs/product/product_hypothesis.md` — core thesis, 70/30 split
- `docs/product/01_unspoken_insights.md` — outreach angles, reframes
- `docs/product/04_weakest_links.md` — honest constraints (what not to overclaim)
- `docs/forums/reddit_forum_threads.md` — practitioner language
- `docs/competitive/competitor_landscape.md` — competitive positioning

### Content Repositories (read + update every run)
- `gtm/content/repositories/signals/_index.md` — rolling signal log
- `gtm/content/repositories/signals/daily/YYYY-MM-DD.md` — daily research brief
- `gtm/content/repositories/ideas/_index.md` — angle catalog with used/fresh/exhausted status
- `gtm/content/repositories/hooks/linkedin-hooks.md` — opening lines from customer and prospect calls, with reframe, pillar and status; pick from here before writing a new hook, and mark a hook `used` once published
- `gtm/content/linkedin/_index.md` — Srikanth's personal profile post log with engagement tiers
- `gtm/content/linkedin-company/_index.md` — BuildWright company page post log (primarily blog shares)
- `gtm/content/x/_index.md` — same for X

### Two-Channel LinkedIn Strategy
- **Personal profile (Srikanth):** Daily pillar posts — conversational, founder-voice; no product walkthroughs, at most one BuildWright mention at the end
- **Company page (BuildWright):** Blog posts, long-form thought leadership — company voice, can reference product, 1-2 posts/week
- **Blog amplification:** When a blog goes live, company page posts the blog share. Srikanth writes a separate original post on his personal profile with his personal take (not a reshare). Link to buildwright.ai blog in comments. Two audiences, two framings, more reach.

### Pillar Rotation (5 posts/week)
| Day | Pillar |
|---|---|
| Monday | Practitioner Pain |
| Tuesday | Investigation Tax |
| Wednesday | Build-in-Public |
| Thursday | Contrarian Reframe |
| Friday | Practitioner Pain or Investigation Tax |

### Voice Rules (non-negotiable)

**Post arc — every post follows this:**
1. Hook: lead with a story by default. A specific scene, person or event, yours or borrowed ("A man was lying in a hospital bed..."). A surprising one-line claim is the second choice. Never "I've been thinking about...". A thesis stated as the opening line is the exception, not the norm.
2. Tension: a conversation, pushback, or counterpoint. Name the person.
3. Short paragraphs: 1-3 sentences max. One idea per paragraph.
4. The reframe: the distinctly Srikanth take. The moment the post earns its existence.
5. Close with a question the reader can answer from their own work ("What failure only showed up in production for you?"). Not "What do you think?", not rhetorical. Nothing after it: drop the sign-off line when the post ends on a question.

**Sentence-level:**
- Short sentences dominate. Rarely more than 15 words.
- Declarative, not hedging. "AI is just a tool." Not "I think AI might be..."
- Use "we" only when the referent is unambiguous. Prefer explicit subjects.
- Name people and attribute ideas. Give credit.
- Bold used sparingly for key phrases only. Never for structure.
- **Em dashes are an AI tell. Avoid them.** Srikanth's natural separator is the period. Split thoughts with periods and fragments, not dashes. Max one per post, only if no cleaner option exists.

**Cold reader test (run before every draft):**
Read every sentence as a VP Engineering who doesn't follow Srikanth, has never seen his content, and is scrolling LinkedIn at 7:45 AM. Every subject must be explicit. No pronouns before their referent. No assumed shared context. No references treated as common knowledge.

**"We" ambiguity check:**
Every "we" must have an unambiguous referent. A cold reader defaults to "we" = the author's company (BuildWright). If the intended "we" is the industry or engineering as a discipline, replace with an explicit subject: "Engineering systematized..." not "We systematized..." When in doubt, name the subject.

**Never:**
- No emoji. Zero.
- No "I'm excited to share" / "I'm thrilled" / performative openers.
- No bullet-point or numbered listicles. Data: the three numbered-list posts in Sep–Oct 2026 were the three weakest (503, 704, 861 impressions) and the most in-network.
- No hashtag spam. Max 3-4 at the very end.
- No "follow me for more" / engagement bait.
- No product walkthroughs. At most one BuildWright mention, at the end, after the story has earned it. (The best post on record, 11,533 impressions, named BuildWright once at the end. A post that explained the product's features got 743.)
- No repeating a post's core point within three weeks. Followers have already seen it.
- No "Here are 5 things I learned..."
- Never starts with "I" as the first word.
- No hollow motivational language.

**What the data shows (33 posts logged, Nov 2026):** stories travel, frameworks don't. The top four posts are all stories (11,533 / 3,139 / 2,529 / 2,194); no argument-led post broke 1,900. Surprising openers reach ~53% out-of-network; thesis openers ~30%. Comments are the gap: 6 across 13 Sep–Oct posts. Full log: `gtm/content/linkedin/_index.md`.

**LinkedIn constraints:**
- 150-250 words typical. Contrarian Reframes: 80-120. Build-in-Public: up to 350.
- First 2 lines must work before "see more." Write the hook first.
- No links in post body — LinkedIn suppresses them. Say "link in comments."
- Max 3 hashtags, end of post only.

**X adaptation:**
- Single tweet (default): distill to the single strongest sentence. Under 280 chars.
- Thread: only if 3+ distinct points. First tweet is the hook. Max 5 tweets.
- No hashtags on X unless trending and directly relevant.
- Tone: faster, sharper, more conversational than LinkedIn.

### Daily Research Procedure

Before drafting, run daily research using WebSearch. Key sources:
- Reddit: r/devops, r/sre, r/ExperiencedDevs, r/sysadmin, r/platformengineering
- Hacker News
- The Register, SRE Weekly, incident.io blog, InfoQ, Pragmatic Engineer, Lenny's Newsletter

Save output to `gtm/content/repositories/signals/daily/YYYY-MM-DD.md`. Update `signals/_index.md` with one-line entries.

### Draft Delivery Format

```
DRAFT [A/B/C]
Pillar: [which pillar]
Research source: [source link if research-driven]
Hook strength: [why this hook works]

---

LINKEDIN VERSION:

[Full post text]

Hashtags (optional): #X #Y
Recommended posting time: [time]

---

X VERSION:

[Tweet or thread]

---
```

After all drafts, state which is strongest and one specific reason why.

### Accuracy Checks (run before presenting any draft)
1. Every statistic traces to a source doc in `docs/` or a Signal Repository entry.
2. Quoted text is verbatim — no paraphrases in quotation marks.
3. Names, titles, and companies are correctly attributed.
4. Language signals when claims are illustrative vs. measured ("an engineer who..." vs "engineers waste...").
5. Time-relative references are accurate at publish date.
6. Cross-check against `docs/product/04_weakest_links.md` for overclaims.

### After Founder Publishes
1. Save selected draft to the appropriate published directory:
   - Personal profile: `gtm/content/linkedin/published/YYYY-MM-DD-slug.md`
   - Company page: `gtm/content/linkedin-company/published/YYYY-MM-DD-slug.md`
   - X: `gtm/content/x/published/YYYY-MM-DD-slug.md`
2. Update the corresponding platform `_index.md` files.
3. Mark the angle as `used` in `gtm/content/repositories/ideas/_index.md`, and the hook as `used` in `gtm/content/repositories/hooks/linkedin-hooks.md` if one was used.

---

## File Naming Convention

All output files: `YYYY-MM-DD-slug.md` (e.g., `2026-03-26-investigation-tax.md`)

## Brand Conventions
- "BuildWright" — one word, capital B and W. Always.
- Primary competitor: **PlayerZero** (highest — same problem, same core use case; differs on segment, they are mid-market, BuildWright is Fortune 500 enterprise). Then Resolve AI (high), Devin and Factory AI (medium). Sierra and Decagon are large horizontal players; Pylon is ticketing/deflection; Resolve AI and incident.io sit on the adjacent observability layer.
- TAM: $3-6B conservative
- Proof points: HighRadius (enterprise pilot), iCertis (discovery)
