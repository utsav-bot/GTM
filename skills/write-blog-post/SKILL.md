# Skill: Write Blog Post

**Description:** Generates thought leadership blog posts grounded in BuildWright's product thesis, market evidence, and customer insights. Blog posts can originate from scratch or expand high-performing LinkedIn/X posts into long-form. The content engine's research pipeline (signal repositories, ideas catalog, engagement data) feeds the blog skill with validated angles and fresh evidence.

**Source Docs:**
- `docs/product/` — product hypothesis, strategy, unspoken insights
- `docs/market/market_reviews.md` — market landscape and category gaps
- `docs/forums/reddit_forum_threads.md` — practitioner language and pain points
- `docs/competitive/competitor_landscape.md` — positioning context (avoid naming competitors unless strategic)
- `gtm/content/repositories/signals/_index.md` — rolling signal log with industry data, practitioner language, research sources
- `gtm/content/repositories/signals/daily/` — daily research briefs with fresh stats and quotes
- `gtm/content/repositories/ideas/_index.md` — angle catalog with fresh/used/exhausted status
- `gtm/content/linkedin/_index.md` — published post log with engagement tiers (identifies angles worth expanding)
- `gtm/content/x/_index.md` — same for X

**Template:** `templates/blog-post-template.md`
**Output Directory:** `gtm/content/blog/`

---

## Intake Questions

Before generating, ask the user:

1. **Topic or angle:** What's the core insight or thesis for this post?
2. **Target persona:** Who's the primary reader? (VP Engineering, Head of Support, Support Engineer, CTO)
3. **Content stage:** Awareness (industry trend), consideration (problem/solution), or decision (proof/comparison)?
4. **Specific source docs:** Any particular documents from `docs/` to emphasize?
5. **CTA goal:** What should the reader do next? (Subscribe, read case study, request demo, etc.)
6. **Expand from LinkedIn?** Is this post expanding a published LinkedIn/X post? If yes, which one? (Check `gtm/content/linkedin/_index.md` for high-performing candidates — `top` tier posts are natural expansion targets.)

---

## Two Generation Pathways

### Pathway 1: Original Post
Standard blog post from a thesis, angle, or industry trend. Follows the generation workflow below. Source material comes from `docs/` and signal repositories.

### Pathway 2: LinkedIn Expansion
A high-performing LinkedIn post (typically `top` tier) gets expanded into long-form. This is the natural content pipeline: **signal → LinkedIn post → blog expansion.**

When expanding from LinkedIn:
1. Read the published LinkedIn post and its frontmatter (angle, pillar, research source).
2. Read the original daily research brief that sourced the post (`signals/daily/YYYY-MM-DD.md`).
3. Pull additional evidence from `docs/` and signal repositories to deepen the argument.
4. The LinkedIn post's hook and reframe become the blog post's spine. The blog adds evidence, scenarios, and implications the LinkedIn format couldn't hold.
5. Mark the angle in `ideas/_index.md` as `expanded` with a link to the blog post.

---

## Document Structure

Follow the template at `templates/blog-post-template.md`. Mandatory sections:

1. **Metadata** — title, subtitle, author placeholder, date, category, persona, SEO keywords
2. **Hook** — open with insight, stat, or pain point (never product pitch)
3. **The Problem Nobody Talks About** — frame using source doc evidence
4. **Why Current Approaches Fall Short** — category gaps, not feature comparisons
5. **A Different Way to Think About It** — BuildWright's thesis framed as industry shift
6. **What This Looks Like in Practice** — concrete scenario with before/after
7. **The Implications** — forward-looking perspective
8. **Call to Action** — single, clear next step
9. **FAQ** (optional but recommended for AI-search visibility) — 3-5 questions with self-contained answers

---

## 2026 Blog Fundamentals

These are the operating principles every blog post must respect. They come from current B2B SaaS thought leadership research and reflect how readers and AI search engines (ChatGPT, Perplexity, Google AI Overviews) actually consume content in 2026.

### The Hook (first 100-150 words)

The first 5-10 seconds determine whether the reader continues. Most posts fail at the intro, not the content.

- **Specifics beat adjectives.** "43% of AI-generated code needs production debugging" beats "significant amounts of AI code need debugging." Lead with a number, a name, or a verbatim practitioner quote.
- **Answer the core question in the first 100 words.** AI search engines extract the answer from the opening. Don't bury the insight under preamble. By line 3, the reader (or LLM) should know what this post is about.
- **Use one of the four hook types:** curiosity gap (open a question the reader needs answered), pain point (name a frustration they feel daily), bold promise (lead with the outcome), or contrarian statement (challenge a recent trend with evidence).
- **No throat-clearing.** Skip "In today's fast-paced...", "It's no secret that...", and any opening that doesn't advance the argument.

### Structure for Scannability and Citation

In 2026, blog posts serve two audiences: humans scrolling on LinkedIn or mobile, and AI search engines composing answers. Both reward the same structural moves.

- **Self-contained paragraphs (130-160 words).** Each paragraph must make sense extracted on its own. AI search engines pull individual paragraphs into answers — if a paragraph relies on context from earlier in the post, it won't get cited.
- **H2/H3 hierarchy that mirrors search queries.** Section headings should answer questions readers actually ask. "Why ServiceNow can't build investigation AI" beats "Section 3: Competitive Analysis."
- **Tables, callouts, and FAQ blocks boost extractability.** A comparison table or FAQ section at the end is one of the highest-leverage additions a post can have. Sites using FAQ schema see 18-22% improvement in AI citation visibility.
- **Short paragraphs, white space.** No wall-of-text paragraphs. One idea per paragraph. The post should be scannable on a phone screen.

### Authority and Citation-Friendliness

AI search engines cite sources with verifiable credibility. Vague claims get ignored. Precise, attributed statements get cited.

- **Every statistic carries its source inline.** "Stripe's Developer Coefficient found engineers spend 42% of their time on maintenance" — not "studies show engineers spend significant time on maintenance."
- **Name real people, real companies, real reports.** Generic ("a recent survey") loses to specific (Lightrun 2026 State of AI-Powered Engineering Report, n=1,000).
- **Author bio with credentials.** Name, role, why you have authority on this topic. E-E-A-T (Experience, Expertise, Authoritativeness, Trustworthiness) is what AI search engines weigh.
- **"Last updated" timestamps.** Perplexity especially rewards freshness. Update older posts and reflect it in the metadata.

### Word Count by Intent

The 1,200-1,800 word default is a starting point, not a rule. Match length to intent:

| Post type | Target length |
|---|---|
| Quick reaction / build-in-public / opinion | 800-1,200 words |
| Standard thought leadership (problem framing) | 1,500-2,200 words |
| Commercial investigation (buyer is evaluating a category) | 2,000-2,800 words |
| Deep research / definitional / cornerstone | 2,500-4,000 words |

For B2B SaaS commercial-intent content, time on page jumps from 2:43 (1,000-2,000 words) to 3:29 (2,000-3,000 words), and bounce rate drops from 61% to 56%. Longer is generally better up to ~4,000 words, after which returns diminish. Never pad to hit a number — but don't truncate either if the argument needs the space.

### Founder-Led Voice

Founder-led content works best when grounded in lived experience and willing to share informed opinions.

- **Sharper opinions than brand-led content.** A founder can say "we think the entire category is wrong" in a way a marketing team can't. Use that latitude.
- **Explain why decisions were made, not just what was decided.** "We chose diagnosis-only over auto-resolution because misdirection during an SLA window is worse than no help at all" is more credible than "BuildWright is diagnosis-only."
- **Personal accountability.** First-person when stating a position you'd defend in a room. "I think incumbents can't build this" beats "It is believed that incumbents face structural barriers."
- **Consistency over volume.** One sharp post per week beats five mediocre ones. The body of work compounds.

### Pre-Publish Checklist (additions)

In addition to the writing checklist in the template, verify:

- [ ] Core insight answered in first 100 words
- [ ] At least one self-contained paragraph perfectly extractable for AI citation
- [ ] All stats attributed inline with source name
- [ ] H2/H3 headings phrased as queries readers would search
- [ ] At least one comparison table or structured block (where the argument supports it)
- [ ] FAQ section at the end (3-5 questions) if the post is commercial-investigation or definitional
- [ ] Author bio includes role, company, and one-line authority signal
- [ ] No paragraph longer than 160 words
- [ ] No throat-clearing intro; reader knows the thesis by line 3

---

## Writing Standards

### Voice & Tone
- **Authoritative but accessible.** Write like a peer who's done the research, not a vendor with an agenda.
- **Evidence-first.** Every claim should trace back to a source document in `docs/` or a signal repository entry.
- **Practitioner language.** Use terms from `docs/forums/reddit_forum_threads.md` and signal repository daily briefs — "tabs not tickets", "time to start debugging", "tribal knowledge". Avoid marketing jargon.

### Voice Checks (adapted from content engine)

Run these before delivering any draft:

1. **Cold reader test.** Read every sentence as a VP of Engineering who has never heard of BuildWright, hasn't read any referenced article, and is scanning the post between meetings. Every subject must be explicit. No pronouns before their referent. No assumed shared context.
2. **"We" ambiguity check.** Every "we" must have an unambiguous referent. A cold reader defaults to "we" = BuildWright. If the intended "we" is the industry or engineering as a discipline, replace with an explicit subject.
3. **Em dashes.** Avoid them. Split thoughts with periods and fragments, not dashes. Maximum one per post, only if no cleaner alternative exists. Em dashes are an AI tell.
4. **First-read clarity over cleverness.** If a sentence could be momentarily misread — wrong subject, wrong referent, wrong meaning — rewrite for clarity.
5. **No filler sentences.** If a sentence doesn't advance the argument, cut it.

### Positioning Guardrail — Support Engineering Investigation

BuildWright's core promise is about **support engineering investigation** — the 70% of every support ticket spent gathering context across fragmented tools before the fix. Blog posts must stay centered on this:

- **On-target:** Ticket resolution, context gathering, L1/L2/L3 escalation, tool fragmentation in support workflows, investigation time, tribal knowledge loss in support teams, duplicate investigations, support engineer productivity.
- **Adjacent (use sparingly, only when connecting back to support):** SRE, on-call, incident management, monitoring, observability.
- **Off-target (avoid):** Pure SRE/incident response content, on-call rotation optimization, alert fatigue without support ticket connection.

The core buyer is VP Engineering / Head of Support Engineering dealing with ticket volume and support engineer productivity. Every blog post should speak to their pain.

### BuildWright-Specific Rules
- BuildWright is one word, capital B and W. Never "Build Wright" or "Buildwright".
- Lead with the **70/30 investigation split** — this is the foundational insight.
- Reference **TTRCH** (Time to Root Cause Hypothesis) as the metric BuildWright defines.
- Frame the problem as **industrialization of diagnosis**, not "AI for support".
- Position against **the senior engineer who "just knows"**, not against other tools.
- Use the **support wedge** narrative: enter through support investigation, expand into QA/prediction.
- Reference **brownfield/production** code context — BuildWright works on existing codebases, not greenfield.

### What to Avoid
- Generic AI hype ("revolutionary", "game-changing", "leverage AI")
- Opening with "In today's fast-paced..." or similar clichés
- Feature lists disguised as thought leadership
- Naming competitors unless the post is explicitly a comparison piece
- Promising outcomes BuildWright hasn't validated (check `docs/product/04_weakest_links.md`)
- Emoji in blog posts
- Bullet-point listicles as a substitute for prose
- Hollow motivational language

---

## Source Document Instructions

Read the following docs and extract as indicated:

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_hypothesis.md` | Core thesis, 70/30 split data, five sub-hypotheses, confidence levels |
| `docs/product/01_unspoken_insights.md` | Five unspoken truths — use as hook or reframe angles |
| `docs/product/product_strategy_deck.md` | Positioning language, TAM data, strategic recommendations |
| `docs/market/market_reviews.md` | Category gaps, tool fragmentation evidence, what existing tools miss |
| `docs/forums/reddit_forum_threads.md` | Practitioner quotes, real language, pain point validation |
| `docs/competitive/competitor_landscape.md` | Category positioning (use for "why current approaches fail" section) |
| `docs/product/04_weakest_links.md` | Honest constraints — don't over-promise beyond what's validated |
| `gtm/content/repositories/signals/_index.md` | Recent industry data, fresh stats, source URLs |
| `gtm/content/repositories/signals/daily/*.md` | Practitioner language, specific data points, research item details |
| `gtm/content/repositories/ideas/_index.md` | Angle freshness — avoid exhausted angles, identify expansion candidates |
| `gtm/content/linkedin/_index.md` | Engagement tiers — `top` tier posts are validated angles worth expanding |

---

## Accuracy Validation

Every blog post must pass accuracy checks before delivery. Credibility compounds — one false or exaggerated claim destroys it faster than ten good posts can build it.

1. **Claim tracing.** Every statistic, number, or factual assertion must trace to a source document in `docs/` or a signal repository entry. If a claim can't be traced, source it or remove it.
2. **Quote accuracy.** Any text in quotation marks must be exact wording from the source. No paraphrases in quotes.
3. **Attribution check.** People, companies, studies, and data sources must be correctly attributed. Verify names, titles, companies.
4. **Implication check.** Does the draft imply more than the evidence supports? Hypothetical scenarios must be framed as illustrative ("An engineer who..." not "Engineers waste...").
5. **Recency check.** Time-relative references must be accurate at publish date.
6. **Overclaim check.** Cross-reference against `docs/product/04_weakest_links.md`. Platform accuracy on real codebases is unproven at scale. Don't overclaim.

---

## Output Conventions

- **Filename:** `YYYY-MM-DD-slug.md` (e.g., `2026-03-20-investigation-bottleneck.md`)
- **Directory:** `gtm/content/blog/`
- **Format:** Markdown
- **Word count:** Match intent (see 2026 Blog Fundamentals above). Default range 1,800-2,800 for commercial-investigation thought leadership; 1,200-1,800 for opinion/build-in-public.
- **Apply style:** Reference `buildwright-doc-style.mdc` if the post will be exported to Google Docs

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. If expanding from LinkedIn: read the published post, its research source, and engagement data
3. Read relevant source documents from `docs/`
4. Read signal repositories for fresh evidence and practitioner language
5. Check `ideas/_index.md` to confirm the angle is fresh or identify expansion candidates
6. Read the template at `templates/blog-post-template.md`
7. Draft the post following template structure
8. Cross-check all claims against source documents (accuracy validation)
9. Run voice checks (cold reader test, "we" ambiguity, em dashes, first-read clarity)
10. Verify BuildWright terminology and positioning
11. Verify positioning guardrail (support engineering investigation, not SRE drift)
12. Run the writing checklist from the template
13. Save to `gtm/content/blog/YYYY-MM-DD-slug.md`
14. If expanded from LinkedIn, update `ideas/_index.md` with `expanded` status and blog link
