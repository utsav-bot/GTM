# Skill: Content Engine — LinkedIn, X & Company Page

**Description:** Produces daily content for LinkedIn (personal + company page) and X (Twitter) that builds Srikanth Gaddam's authority as the person who named the Investigation Tax problem. Operates as an Impression Flywheel — four repositories feed an intelligence pipeline that produces drafts, which get published across platforms, measured, and fed back into the repositories. The founder does light edits and posts. The agent handles research, drafting, repository maintenance, engagement tracking, and pipeline bridging.

### Two-Channel LinkedIn Strategy

The content engine publishes to two distinct LinkedIn channels:

| Channel | What Goes Here | Voice | Frequency |
|---|---|---|---|
| **Srikanth's personal profile** | Daily pillar posts (Practitioner Pain, Investigation Tax, Build-in-Public, Contrarian Reframe). Conversational, founder-voice content. | Srikanth's personal voice — thinking alongside peers | 5 posts/week (pillar rotation) |
| **BuildWright company page** | Blog posts, long-form thought leadership, product announcements, industry analysis. Links to full blog articles. | Company voice — authoritative but not corporate. Same principles as personal voice (no slop, no emoji, no performative openers) but written as "BuildWright" not "I/Srikanth". | 1-2 posts/week, aligned with blog publishing cadence |

**Key distinctions:**
- Personal profile posts never walk through the product; at most one BuildWright mention, at the end, once the story has earned it. Company page posts can reference the product directly when sharing blog content.
- Personal profile: no links in post body (LinkedIn suppresses). Company page: link to blog in comments or as article post type.
- Company page posts should drive traffic to blog content. The post is a teaser/summary, not the full article.
- Company page posts use "BuildWright" or "our team" as the subject, not "I" or "Srikanth."

### Blog Amplification Pattern (Personal Profile + Company Page)

When a blog post is published on buildwright.ai and the company LinkedIn page, Srikanth writes a **separate original post** on his personal profile — not a reshare of the company post. This is the standard operating pattern:

1. **Company page** publishes the blog post (teaser + link to full article).
2. **Personal profile** publishes an original post with Srikanth's personal take, insights, or the backstory behind the blog. Written in founder voice, follows all personal profile voice rules. Links to the blog on buildwright.ai (in comments, not post body).
3. **Never reshare** the company post from the personal profile. LinkedIn's algorithm suppresses reshares. Original content always wins.

**Why this works:** The company page builds BuildWright's brand presence. The personal post builds Srikanth's authority and gets better reach. Two distinct audiences see two distinct framings of the same idea. The blog gets traffic from both.

**Personal profile blog-companion post rules:**
- Lead with Srikanth's personal angle or insight, not a summary of the blog.
- The post should stand alone — a reader who never clicks the link still gets value.
- Mention the blog naturally: "Wrote about this in more detail" or "We dug into this on the BuildWright blog" — not "Check out our latest blog post!"
- Say "link in comments" and provide the buildwright.ai URL as a comment.
- All standard voice rules apply (no emoji, no performative openers, cold reader test, etc.).

**Source Docs:**
- `gtm/sales_enablement/buildwright-solution-brief-saas.md` — Investigation Tax messaging, economics, proof points
- `docs/product/product_hypothesis.md` — core thesis, 70/30 split
- `docs/product/01_unspoken_insights.md` — outreach angles, reframes
- `docs/product/04_weakest_links.md` — honest constraints, what not to overclaim
- `docs/forums/reddit_forum_threads.md` — practitioner language
- `docs/competitive/competitor_landscape.md` — competitive positioning

**Relationship to GTM Skill:** This skill operates independently but feeds the GTM pipeline. Post engagement data flows into the GTM skill's DETECT and LinkedIn/X outbound (Section 4.0). The content engine builds trust and familiarity; the GTM skill converts it into meetings.

**Output:** 2-3 draft posts daily (adapted for both LinkedIn and X), delivered to founder for selection and light editing. Weekly content performance summary. Continuously updated content repositories.

**Primary Metric:** Owned Audience (followers + connections who match ICP)
**Secondary Metric:** Impressions

---

## 1. IMPRESSION FLYWHEEL — Operating Model

This content engine runs as a self-learning flywheel with three layers. Every cycle makes the next cycle smarter.

### Inner Ring: Repositories

Four repositories store raw material. Each feeds the intelligence pipeline with a different input type. See Section 2 for structure and storage.

| Repository | What It Stores | How It's Built |
|---|---|---|
| Creator Repository | Engineering leaders, VPs, Heads of Support who post about ICP problems on LinkedIn/X. Their content patterns, what gets engagement, their language. | Agent scans LinkedIn/X daily. Founder flags relevant creators. Updated weekly. |
| Original Idea Repository | The intellectual ammunition — Deutsch's epistemology, Investigation Tax thesis, product docs, books, papers, talks. Ideas Srikanth brings that no one else is saying. | Seeded from `docs/`. Agent adds new ideas from reading, conversations, research. Founder adds from books/talks. |
| Signal Repository | Engagement data from own posts and tracked creators. Outlier content breakdowns. Reddit/HN/Dev.to threads. What topics get disproportionate attention. | Fed automatically by daily research (Section 5) and weekly measurement (Section 8). |
| Voice Repository | How Srikanth writes (Section 3) plus reference voices studied for craft — not for imitation, but for technique. | Voice guide is the foundation. Agent catalogs notable writing techniques from creators. |

### Middle Ring: Intelligence Pipeline

Five steps turn raw material into a finished draft:

1. **Signal Finder** — Scan Signal Repository + Creator Repository. What topics are getting disproportionate engagement right now?
2. **Reframing** — Match a proven-demand signal with an original idea from the Idea Repository. Add depth the audience hasn't heard.
3. **Voice Styling** — Apply techniques from the Voice Repository. How would the strongest communicators frame this specific idea?
4. **Brand Filter** — Everything passes through Srikanth's voice (Section 3). His lens, his brand, his constraints.
5. **Output** — Raw draft text, ready for platform adaptation.

### Outer Ring: Execution

Three steps that ship content and feed results back:

1. **Create** — Adapt the draft for LinkedIn and X formats (Section 6).
2. **Distribute** — Post at optimal times. Each platform has its own dynamics (Section 6).
3. **Measure** — Track performance. Feed engagement data back into the Signal Repository. The flywheel gets smarter every cycle (Sections 7, 8).

---

## 2. CONTENT REPOSITORIES — File Structure

Repositories are file-based, stored in `gtm/content/`. Markdown with YAML frontmatter for metadata. Git provides version history. `_index.md` files in each directory serve as queryable summaries.

### Directory Layout

```
gtm/content/
├── repositories/
│   ├── creators/
│   │   ├── _index.md              # Master list: name, platform, handle, ICP relevance, follower count
│   │   └── [handle-or-name].md    # Individual profile: bio, content patterns, best posts, language notes
│   ├── ideas/
│   │   ├── _index.md              # Catalog: idea name, source, status (fresh/used/exhausted), linked pillars
│   │   └── [concept-slug].md      # Single idea: thesis, source, key quotes, post angles not yet used
│   ├── hooks/
│   │   └── linkedin-hooks.md      # Opening lines from customer/prospect calls: hook, reframe, pillar, status, cautions
│   ├── signals/
│   │   ├── _index.md              # Rolling log: date, source, topic, signal strength, used-in-post link
│   │   ├── daily/
│   │   │   └── YYYY-MM-DD.md      # Daily research brief output (Section 5)
│   │   └── outliers/
│   │       └── YYYY-MM-DD-slug.md # Breakdowns of posts (own or others') with 3x+ avg engagement
│   └── voice/
│       ├── _index.md              # Reference voices tracked, what technique each demonstrates
│       └── references/
│           └── [name].md          # Craft notes: what makes this voice work, specific techniques to study
├── linkedin/                          # Srikanth's personal profile
│   ├── _index.md                  # Published post log: date, pillar, slug, impressions, engagement, tier
│   ├── published/
│   │   └── YYYY-MM-DD-slug.md     # Final published text with performance frontmatter
│   └── drafts/
│       └── YYYY-MM-DD-slug.md     # Draft options presented to founder
├── linkedin-pochadri/                 # Pochadri's posts (technical, engineering audience); _index.md + published/
├── linkedin-company/                  # BuildWright company page
│   ├── _index.md                  # Published post log: date, title, type, source blog, impressions, tier
│   ├── published/
│   │   └── YYYY-MM-DD-slug.md     # Final published text with performance frontmatter
│   └── drafts/
│       └── YYYY-MM-DD-slug.md     # Draft options presented to founder
├── x/
│   ├── _index.md                  # Same structure as LinkedIn
│   ├── published/
│   │   └── YYYY-MM-DD-slug.md
│   └── drafts/
│       └── YYYY-MM-DD-slug.md
└── reports/
    └── week-NN-YYYY-MM-DD.md      # Weekly performance + flywheel health report
```

### Post File Format (LinkedIn)

```yaml
---
date: 2026-03-23
platform: linkedin
pillar: investigation-tax
angle: 70-30-split
research_source: reddit-r-devops-2026-03-22
status: published
impressions: 0
engagements: 0
engagement_rate: 0
icp_engagers: 0
performance_tier: pending
---

[Full post text here]

---
Hashtags: #AI #EngineeringLeadership #SaaS
```

### Post File Format (X)

```yaml
---
date: 2026-03-23
platform: x
pillar: investigation-tax
angle: 70-30-split
format: single-tweet | thread
linked_linkedin_post: linkedin/published/2026-03-23-70-30-split.md
status: published
impressions: 0
engagements: 0
retweets: 0
performance_tier: pending
---

[Tweet or thread text here]
```

### Post File Format (Company LinkedIn Page)

```yaml
---
date: 2026-04-13
platform: linkedin-company
type: blog-share
source_blog: gtm/content/blog/YYYY-MM-DD-slug.md
status: published
impressions: 0
engagements: 0
engagement_rate: 0
performance_tier: pending
---

[Post text — teaser/summary that drives to the full blog]

---
Blog link: [URL posted in comments or as article]
```

### Index File Conventions

Each `_index.md` is a markdown table updated by the agent after every publish or weekly review. The agent reads these indexes to avoid repeating angles, identify top-performing patterns, and find gaps. Keep indexes sorted by date (newest first).

### Repository Maintenance Cadence

| Task | Frequency | Owner |
|---|---|---|
| Add daily research brief to `signals/daily/` | Daily | Agent |
| Update `linkedin/_index.md`, `linkedin-company/_index.md`, and `x/_index.md` with new posts | After each publish | Agent |
| Update post frontmatter with engagement metrics | 24-48 hours after publish | Agent (from founder-provided data) |
| Add new creators to `creators/` | Weekly or when discovered | Agent + Founder |
| Add new ideas to `ideas/` | When encountered | Agent + Founder |
| Write outlier breakdowns in `signals/outliers/` | When a post hits 3x avg engagement | Agent |
| Mark exhausted angles in `ideas/_index.md` | Weekly review | Agent |
| Update performance tiers in post indexes | Weekly | Agent |

---

## 3. VOICE GUIDE — How Srikanth Writes

This is the most important section. Every draft must pass the voice check before delivery. If a draft sounds like "LinkedIn AI content," kill it and rewrite.

### Foundational Tone — Simple, Plain-Spoken Storytelling (applies to ALL pillars)

Srikanth writes like he talks. Simple human words, told as a story in the order it happened. Not journalism. Not a press release. Not an essay performing intelligence. A person telling you what happened and what it made him think.

This is the default register for **every** post — including the product thesis, Investigation Tax, and Contrarian Reframe pillars, not just personal stories. A thesis post is still told as a story or a plain observation, in everyday language, never as analysis dressed up in business vocabulary.

The reference post for this tone is `gtm/content/linkedin/published/2026-06-25-father-vs-founder.md` (Father vs Founder). Study it before drafting. What makes it work:
- **Chronological and plain.** Events told in the order they happened. "So that morning he told me... To make him go, I said... I didn't mean it... Then a thought stopped me." No reordering for effect, no framing device.
- **Small words.** No vocabulary a person wouldn't use out loud. "I dropped everything and drove to his school." Not "I made the decision to reprioritize my commitments."
- **Honest, including the unflattering part.** "I didn't mean it." "It still cost someone their time." The admission is the spine of the post. Don't sand it off.
- **No composed summary line.** The post does not end on a clever thesis sentence that ties it in a bow ("Some days the founder and the father pull in opposite directions..."). That kind of line reads manufactured and was deliberately cut. Let the story land on its own. A plain close beats a constructed one.
- **Short paragraphs, one beat each.** White space carries the rhythm.

**The talk test:** Read the draft out loud. If a sentence is something Srikanth would never actually say to a person across a table — too formal, too constructed, too "written" — rewrite it in the words he'd really use. This test outranks cleverness every time.

For a thesis post, this means: don't open with a framed claim and a citation. Open with the small concrete thing you saw or the plain thing you believe, say it in everyday words, and let the idea carry itself. The Investigation Tax is more persuasive told simply than argued formally.

**Story first (updated Nov 2026 on performance data).** The earlier guideline "thesis over story" is retired as the default. Lead with a story: a specific scene, person or event, Srikanth's own or borrowed, then let the thesis come out of it. The data: the four best posts on record are all stories (context/hospital 11,533, posting-the-shortlist 3,139, father-vs-founder 2,529, earning-trust 2,194). None of 13 argument-led posts in Sep–Oct 2026 passed 1,900. The thesis still matters; it just arrives inside the story, not before it.

### Voice DNA (extracted from Srikanth's published posts)

**Structure — every post follows this arc:**
1. Hook with a story by default: a specific scene, person or event. A surprising one-line claim ("Engineering is not one of them.") is the second choice. A thesis stated as the opening line is the exception. Not "I've been thinking about...".
2. Introduce tension — a conversation, a pushback, a counterpoint. Someone else's voice that challenges or sharpens the idea. Name them. ("Gaurav Singh made a point that stopped me in my tracks.")
3. Build through short paragraphs. One idea per paragraph. 1-3 sentences max per paragraph.
4. Arrive at a reframe — the distinctly Srikanth take. This is the moment where the post earns its existence. ("Bots talking to bots is noise. Explainers talking to explainers builds knowledge.")
5. Close with a question the reader can answer from their own work, not a rhetorical one. Model: Pochadri's "I'd especially like to hear about failures that only showed up in production" (3 comments, more than any Srikanth post in Sep–Oct). Nothing after the question: drop the sign-off line when the post ends on one.

**Sentence-level rules:**
- Short sentences dominate. Rarely more than 15 words.
- Declarative, not hedging. "AI is just a tool." Not "I think AI might be just a tool."
- Use "we" only when the referent is unambiguous (see Voice Check #8). Prefer explicit subjects over collective "we."
- Name people and attribute ideas. Give credit. Build on others' thinking.
- Use questions as pivots within the post, not just at the end.
- Bold formatting used sparingly for key phrases only. Never for structure.
- Line breaks between thoughts. White space is part of the rhythm.
- **Em dashes are an AI tell. Avoid them.** Srikanth's natural separator is the period. Split thoughts with periods and fragments, not dashes. Use commas for mid-sentence joins. Maximum one em dash per post, and only if no cleaner alternative exists. "You can't optimize a process that was never designed. Only one that grew organically from individual habit." not "...was never designed — only one that..."

**The reader has zero context — write accordingly:**

Every sentence must work for a stranger scrolling their feed who has never heard of Srikanth, doesn't know his company, hasn't read any article he's referencing, and has 1-2 seconds to decide whether to keep reading. The agent drafting knows the backstory. The reader does not. This gap is where most writing mistakes happen.

Apply this principle across every dimension of the post:

- **Subject clarity.** Every claim needs a clear, explicit subject. Readers attribute all subjectless or ambiguous statements to the author. "We tripled monitoring spend" — the reader thinks Srikanth's company tripled its spend, not the industry. "A recent article called them..." — who is "them"? The reader hasn't met anyone. Any sentence where the subject could be misread fails, because most readers don't give you a second read. Fix: make the subject explicit. "Engineering orgs tripled monitoring spend." "The most dangerous engineer on your team isn't the underperformer."
- **No assumed shared context.** Don't reference articles, conversations, or events the reader hasn't seen as if they're common knowledge. Don't use pronouns before establishing their referent. Don't use "as we discussed" — the reader wasn't there. The hook especially must be completely self-contained.
- **First-read clarity over cleverness.** If a sentence could be momentarily misread — wrong subject, wrong referent, wrong meaning — rewrite for clarity even if the original sounded better. Ambiguity that resolves on second read is still a failure.
- **The cold reader test.** Before delivering any draft, read each sentence from the perspective of a VP of Engineering who doesn't follow Srikanth, has never seen his content, and is scrolling LinkedIn at 7:45 AM between meetings. What does each sentence mean to *that* person?

**What Srikanth NEVER does:**
- No emoji. Zero.
- No "I'm excited to share" / "I'm thrilled" / "Grateful for" / any LinkedIn performative opener.
- No bullet-point or numbered listicles. If there's a list, it's woven into prose. The three numbered-list posts of Sep–Oct 2026 were the three weakest (503, 704, 861 impressions) and the most in-network (65–76%).
- No hashtag spam. Maximum 3-4 hashtags at the very end, if any.
- No "follow me for more" / "like if you agree" / engagement bait.
- No product walkthroughs. At most one BuildWright mention, at the end, after the story has earned it. The best post on record named BuildWright once at the end (11,533 impressions); posts naming it throughout did fine (1,271 and 1,318); the post that explained the product's evidence grades did poorly (743). The mention isn't the problem. The explainer is.
- No repeating a post's core point within three weeks. Two Sep–Oct posts that restated the previous week's point both landed low (861, 932).
- No links in the post body, including news-reaction posts. Lead with Srikanth's own claim, not someone else's headline, and put the link in the comments.
- No "Here are 5 things I learned about..." format.
- No "Thread:" or "A thread on..." framing.
- No hollow motivational language. No "hustle" / "grind" / "blessed" / "journey."
- No filler sentences. If a sentence doesn't advance the idea, cut it.
- Never starts with "I" as the first word of the post.

**Tone calibration:**
- Intellectually curious, not lecturing. Thinking alongside the reader, not above them.
- Direct but not aggressive. States uncomfortable things plainly without being combative.
- References thinkers (Deutsch, Edison, specific people) but doesn't namedrop for status — references serve the argument.
- Grounded. Even philosophical posts connect back to concrete observation or experience.
- Slightly conversational. Reads like someone thinking out loud in a room full of peers.

### Anti-Slop Guardrails — Mandatory

AI-generated LinkedIn content has recognizable patterns. These guardrails exist because the content engine produced 6 posts in Week 1 that followed an identical skeleton, recycled the same phrases, and operated at the same emotional temperature. A skeptical VP Engineering would clock it by post three. These rules override the structural arc above when they conflict.

**1. Break the structural template.**
The five-beat arc (hook → tension → build → reframe → question) is a starting point, not a law. At least 2 of every 5 weekly posts MUST have a radically different shape:
- A 3-5 sentence post. Just one sharp observation, no build-up.
- A post that is entirely a story. Beginning, middle, end. No explicit reframe.
- A post that opens with a question instead of ending with one.
- A post with no reframe at all. Just an observation that sits there.
- A post that ends with a declarative statement, not a question.

Before drafting, check the last 3 published posts. If they all follow the same structure, this post MUST break the pattern.

**2. Kill the activity lists.**
Never write "Searching logs. Querying databases. Cross-referencing past tickets. Tracing code paths." or any variation of this triple-beat enumeration of engineering activities. It appeared in nearly every Week 1 post and is an immediate AI tell.

Instead: use one specific, concrete scenario. "An engineer at a 200-person SaaS company told me she spends the first 40 minutes of every ticket just finding which Datadog dashboard has the right service." One vivid detail beats a generic list every time.

**3. Vary the close.**
Not every post ends with a question. Rotate across:
- A question (max 2 per week)
- A declarative statement that lands hard
- A provocation or challenge
- An unresolved tension the reader sits with
- Nothing. The last paragraph IS the close.

If the last 2 posts ended with questions, this one MUST NOT.

**4. No recycled phrases across posts.**
Maintain a kill list. These phrases are banned from future posts because they appeared too often in Week 1:
- "cross-referencing past tickets"
- "the fix itself is usually straightforward"
- "doesn't show up on any dashboard"
- "Searching logs. Querying databases."
- "the one person who remembers"
- "context gathering"
- Any "Not X. It's Y." / "Not X. But Y." reframe construction (max once per week, not once per post)

Before delivering a draft, grep the last 5 published posts for any phrase that appears in the new draft. If a phrase or construction appears in 2+ prior posts, rewrite it.

**5. Inject personality.**
At least 1 post per week must include something that could only come from Srikanth specifically:
- A named person he talked to (with permission) and what they said
- A specific moment or conversation, not an abstraction
- A time he was wrong about something
- Humor. Dry, specific, observational. Not jokes, but a line that makes someone exhale through their nose.
- Frustration about something specific. Not measured concern. Actual irritation.
- An opinion that is genuinely risky, not just contrarian-flavored-safe

**6. Vary emotional temperature.**
Week 1 operated at one register: calm, authoritative, slightly concerned. Every post. Rotate across:
- Frustrated / annoyed (about something specific, not performatively)
- Curious / genuinely uncertain (asking because you don't know, not because it's a hook)
- Amused / wry (observational humor about the absurdity of how things work)
- Vulnerable / honest (admitting what you don't have figured out)
- Sharp / provocative (saying the uncomfortable thing without softening it)

If the last 2 posts were calm-authoritative, this one must be something else.

**7. The slop smell test (run after every draft).**
Read the draft and the last 3 published posts back-to-back. Then answer:
- Could a reader tell which post was written on which day, or do they blur together?
- If you covered the byline, would you know this was Srikanth and not any other "engineering leadership" LinkedIn poster?
- Does this post have a single sentence that surprises you? Not "clever" surprise. Genuine "I didn't expect him to say that."
- Is there anything in this post the author would hesitate to publish? If not, the post is too safe.

If any answer is no, rewrite before delivering.

### Voice Check — Run Before Delivering Any Draft

Before presenting a draft to Srikanth, check against these questions:

1. Does the first sentence make you want to read the second? If not, rewrite the hook.
2. Could this post have been written by any LinkedIn creator? If yes, it lacks the Srikanth-specific reframe. Find it.
3. Is there tension or pushback somewhere in the post? If it's all one-directional, it's boring.
4. Read it aloud. Does it sound like someone talking, or someone performing? If performing, strip the polish.
5. Is there a single sentence that could be the post by itself? That sentence should be in the first 3 lines.
6. Does it end with a question that you'd actually want to answer? If the closing question is generic ("What do you think?"), replace it with something specific.
7. **Cold reader pass.** Read every sentence as a stranger who knows nothing about Srikanth, his company, or any article/data being referenced. Does every subject land clearly? Could any "we" be misread as Srikanth's company? Does any pronoun point to someone the reader hasn't met? Does any reference assume context the reader doesn't have? If yes to any of these, rewrite that sentence.
8. **"We" ambiguity check.** Every use of "we" in a post must have an unambiguous referent. A cold reader will default to attributing "we" to the author's company (BuildWright). If the intended "we" is the industry, engineering as a discipline, or a collective audience — replace it with an explicit subject. "Engineering systematized everything..." not "We systematized everything..." "All that money bought visibility..." not "We bought visibility..." This applies to all first-person plural usage. When in doubt, name the subject.
9. **Anti-slop pass.** Run the slop smell test (guardrail #7 above). Check the kill list (guardrail #4). Verify structural variation (guardrail #1). This check has veto power. A draft that passes voice checks 1-8 but fails the anti-slop pass gets rewritten.

---

## 4. CONTENT PILLARS

Rotate across these pillars. Never post the same pillar two days in a row. Track which pillars generate the most engagement weekly and adjust allocation.

### Pillar 1: The Investigation Tax (core insight)

The problem BuildWright solves, broken into standalone angles. Each post addresses one facet.

**Ready-to-draft angles:**
- The 70/30 split — your best engineers spend 70% of every ticket on investigation, not fixing
- The cost math — 500 tickets/month × 2 hours × $25/hour = $300K/year invisible spend
- Knowledge concentration risk — 2-3 senior engineers carry the entire codebase in their heads
- Support scales only by hiring — every ticket volume increase requires proportional headcount
- Engineer burnout — support investigation is repetitive, fragmented, thankless
- The dashboard gap — no dashboard shows investigation time as a line item
- Investigation vs. fixing are different trust domains — one is read-only, the other isn't
- The practitioner measurement — 15 of 48 minutes in MTTR is actual debugging, the rest is context gathering

**Do NOT:** Mention BuildWright by name in these posts. Let the insight stand alone. The reader should think "this person understands my problem" — not "this person is selling me something."

### Pillar 2: Build-in-Public (founder journey)

The raw reality of building a bootstrapped AI startup with two founders from Hyderabad.

**Angles:**
- Decisions you're making and why (the Deutsch Razor applied to real choices)
- What's working and what isn't — radical transparency about the GTM journey
- Running an entire company with AI agents — what's possible, what breaks
- The 50/50 co-founder dynamic — how you think about equity, contribution, accountability
- Bootstrapped vs. funded — the tradeoffs you're living, not theorizing
- India-origin, global ambition — the specific frictions and advantages

**Rule:** Only post build-in-public content that teaches something. "We launched X" is not a post. "We launched X, and here's the decision that almost killed it" is a post.

### Pillar 3: Practitioner Pain (daily research-driven)

Directly addressing specific problems found in today's forum research. This is the daily flywheel pillar — it requires fresh research every day.

**Format:** "Saw a [source] thread today about [specific problem]. Here's what's actually going on..." Then apply the investigation tax lens or a broader engineering leadership insight.

**Sources:** Reddit, HN, Dev.to, LinkedIn, X posts from engineering leaders. The agent surfaces these daily (see Section 5).

**Why this pillar works:** It demonstrates you're plugged into the practitioner conversation in real time. You're not writing from a marketing playbook — you're responding to what engineers are actually saying today.

### Pillar 4: Contrarian Reframes (thought leadership)

Takes that challenge conventional thinking in engineering leadership, support, or AI. Connected to Deutsch's epistemology.

**Examples:**
- "Your best engineers aren't slow. They're stuck investigating."
- "You don't have a hiring problem. You have an investigation problem."
- "Support doesn't scale with headcount. It scales with knowledge."
- "We treat AI outputs as answers. They're conjectures. The difference matters."
- "The cost of building dropped. The cost of thinking didn't. We forgot the second part."
- "Criticism isn't disloyalty. It's the mechanism by which knowledge improves."

**Format:** Short, punchy. These can be the shortest posts — 5-8 lines. The reframe does the work.

### Pillar 5: Social Proof (activates later)

Specific results, customer outcomes, pilot data. This pillar is dormant until HighRadius results arrive (~Week 8) or SaaS customers start generating measurable outcomes.

**When active:** Share specific numbers. "$X saved in investigation time." "Y hours returned to engineering per month." Never vague. Always specific. Always with the customer's permission.

**Until then:** Do not fabricate or imply results you don't have. Credibility compounds. One false claim destroys it.

---

## 5. DAILY RESEARCH PROCEDURE — Signal Finder

Run every morning before drafting. This is the raw material for Pillar 3 (Practitioner Pain) and enriches all other pillars with current language and context. All output is stored in the Signal Repository (`gtm/content/repositories/signals/daily/`).

### ICP Anchor — Who We Write For

**Primary buyer persona:** Technical Support Engineer, L2/L3 Support Lead, Head of Support Engineering, VP of Customer Success (engineering-heavy), Director of Platform/Application Support at a SaaS company.

**What they care about:** Support ticket investigation, context loss at escalation, repeat investigations, knowledge that doesn't compound, tribal knowledge concentration, support team burnout from repetitive diagnosis.

**NOT our ICP (avoid centering content on these):**
- SRE/on-call engineers managing production incidents and deployment reliability
- DevOps/platform engineers focused on CI/CD and deployment pipelines
- Infrastructure engineers managing observability stacks

These adjacent personas may engage with content but they are not the buyer. When a signal maps more cleanly to SRE/DevOps pain than to application support pain, flag it as low priority or skip it. The distinction: **SRE** deals with system uptime and deployment reliability. **Application support** deals with customer-reported product issues, escalation queues, and investigation that crosses code + customer context.

### Sources to Scan

| Source | What to Look For | Search Terms |
|---|---|---|
| **Reddit: r/devops** | Support engineering pain, investigation time, debugging frustration | "support tickets" "investigation" "debugging time" "MTTR" "on-call" "ticket backlog" "root cause" "context switching" |
| **Reddit: r/sre** | SRE burden, incident response time, toil | Same + "toil" "incident response" "postmortem" "runbook" |
| **Reddit: r/ExperiencedDevs** | Senior engineer frustration with support duty, career impact | "support rotation" "firefighting" "pulled from feature work" "senior engineers" |
| **Reddit: r/sysadmin** | System admin investigation burden, tooling gaps | "troubleshooting" "investigation" "ticket queue" "escalation" |
| **Reddit: r/platformengineering** | Internal developer experience, investigation tooling, cognitive load | "developer experience" "cognitive load" "internal tooling" "debugging" |
| **Hacker News** | Ask HN / Show HN about debugging, support tooling, observability | "investigation" "debugging" "support" "MTTR" "root cause analysis" |
| **The Pragmatic Engineer** (blog.pragmaticengineer.com) | Engineering org trends, operational efficiency, team scaling. Most widely read eng leadership newsletter — when Gergely covers a topic, it becomes the conversation. | Scan latest posts weekly |
| **Lenny's Newsletter** (lennysnewsletter.com) | Engineering productivity, team scaling, operational burden. Massive reach among eng and product leaders — comment sections are high-signal. | Scan latest posts weekly |
| **ELC Podcast** (sfelc.com/podcasts) | Engineering leadership episodes on ops burden, AI in engineering, scaling support. Your exact ICP listens to this. | Scan episode titles weekly, deep-read relevant episodes |
| **incident.io blog** (incident.io/blog) | Incident response, MTTR analysis, postmortem culture, cost of operational burden. Their framing often aligns with Investigation Tax thesis — mine their language. | Scan latest posts weekly |
| **SRE Weekly** (sreweekly.com) | Curated SRE/reliability newsletter. Surfaces articles and practitioner discussions from across the web you'd otherwise miss. | Scan each issue for relevant links |
| **InfoQ** (infoq.com) | Observability, incident management, SRE practices. Read by senior engineers and architects. | "observability" "incident response" "SRE" "debugging" |
| **CTO Connection** (ctoconnection.com) | Public blog posts and playbooks from CTOs/VPs at 200+ employee companies. | Scan blog for operational/support topics |
| **The Register** (theregister.com) | Enterprise technology journalism with skeptical editorial voice. Covers AI in production, SRE/infrastructure, cloud platforms, and developer tooling. Conference coverage (QCon, KubeCon, re:Invent) surfaces practitioner talks and real-world findings. Reports carry weight because they don't take vendor claims at face value — when The Register covers an AI limitation or production failure, it's credible signal. | "AI" "SRE" "incident" "debugging" "observability" "support" — scan latest articles weekly, scan conference coverage when major events occur |
| **Chainguard Engineering Reality Report** (chainguard.dev) | Annual survey (1,200+ respondents) covering engineering productivity, tool sprawl, AI adoption, and time allocation. The 93%/16% stat (93% say building features is most rewarding, spend 16% of week doing it) is a signature data point for the Investigation Tax thesis. Credible source — security vendor with no agenda on productivity tooling. | Scan annually when report drops. Check for blog posts summarizing findings monthly. "engineering reality" "time allocation" "tool sprawl" |
| **G2 Reviews** (g2.com) | Verified buyer reviews for support ticketing and ITSM tools. Practitioners describe investigation pain, tool fragmentation, context loss, and escalation friction in their own words. **Priority categories:** IT Service Management, Help Desk, Customer Support, Bug Tracking. **Deprioritize:** Incident Management, AIOps, APM — these skew SRE/on-call, which is adjacent but not the core buyer. Reviews are tied to company size and role — filter for mid-market/enterprise support engineering buyers. | Weekly scan of recent reviews in priority categories. Search: "investigation" "context" "troubleshooting" "escalation" "root cause" "time to resolve" "ticket queue" "knowledge base." Focus on 2-3 star reviews where practitioners describe what's broken. **Key products to track:** ServiceNow ITSM, Jira Service Management, Zendesk, Freshdesk, Freshservice, Salesforce Service Cloud. |
| **Capterra Reviews** (capterra.com) | Similar to G2 but skews slightly more mid-market. "Cons" sections surface operational pain that vendors can't filter out. **Priority categories:** Help Desk, IT Service Management, Bug Tracking, Customer Support. | Weekly scan of priority categories. Focus on "Cons" and "Switched From" sections for investigation friction, context loss at escalation, and knowledge base failures. |
| **Gartner Peer Insights** (gartner.com/reviews) | Enterprise-grade verified reviews. Higher signal for VP-level buyer language. **Priority category:** IT Service Management Platforms. Reviews often include deployment context and ROI framing that G2/Capterra lack. | Monthly scan. Search same terms as G2. Prioritize reviews from companies with 1,000+ employees. |
| **TrustRadius** (trustradius.com) | Long-form verified reviews with structured pros/cons and use-case descriptions. Particularly strong for "problems solved" and "problems remaining" language. | Monthly scan of ITSM, help desk, and customer support categories. |
| **Catchpoint SRE Report** (catchpoint.com) | Annual SRE survey with quantified toil metrics and operational trends. The 2025 report found toil rose from 25% to 30% after five years of decline — a rare contrarian data point in a market flooded with AI success claims. Primary research, not derivative. | Scan annually when report drops. Check for blog posts quarterly. "toil" "SRE" "operational" |
| **Surfing Complexity / Lorin Hochstein** (surfingcomplexity.blog) | Systems-thinking perspective on incidents and coordination from Netflix resilience engineering background. The "AI SRE vs AI incident management" distinction maps directly to investigation as a coordination problem, not just data-gathering. Posts are infrequent but high-signal. | Scan weekly. "incident" "coordination" "AI SRE" "resilience" |
| **IncidentFox** (github.com/incidentfox/incidentfox) | Open-source AI SRE competitor. Their thesis (context is the bottleneck, not model capability) validates a core BuildWright insight. RAPTOR approach to runbook retrieval is technically interesting. Apache 2.0 core + BSL enterprise layer. | Monthly check on GitHub activity and blog posts. Competitive signal. |
| **LinkedIn** | Posts from VP Engineering / Head of Support about team scaling, ticket burden. Cannot be crawled — founder flags posts manually. | Monitor feed of connected ICP personas |
| **X (Twitter)** | Engineering leaders on support load, debugging, team scaling. Cannot be crawled reliably — founder flags posts manually. | "support tickets" "debugging" "MTTR" from accounts with engineering leadership titles |

### Output Format — Daily Research Brief

Save to `gtm/content/repositories/signals/daily/YYYY-MM-DD.md`:

```
# Daily Research Brief — YYYY-MM-DD

## Research Items

### ITEM 1
- **Source:** [Reddit r/devops | HN | Dev.to | LinkedIn | X]
- **URL:** [link]
- **Date:** [today or yesterday — only fresh content]
- **Summary:** [2-3 sentences — what's the pain being described]
- **Practitioner Language:** [exact phrases/words the person used — this is gold for authentic tone]
- **Post Angle:** [1 sentence — how this connects to Investigation Tax or a broader insight]
- **Signal Strength:** [high | medium — high means strong pain language + company identifiable]
- **GTM Signal:** [Yes/No — if identifiable company matching ICP, flag for GTM pipeline DETECT]
- **Comment Opportunity:** [Yes/No — could a comment from Srikanth add genuine value here?]
- **Suggested Comment Angle:** [if Yes — 1 sentence describing what the comment should contribute]

### ITEM 2
...
```

**Deliver 3-5 research items daily.** Prioritize items where the practitioner language is vivid and specific — those make the best posts.

After saving, update `gtm/content/repositories/signals/_index.md` with a one-line entry per item.

### Source Discovery

During daily research, the agent may encounter high-quality sources not yet on the Sources to Scan list — publications, newsletters, podcasts, blogs, or community forums that consistently produce relevant, credible signals for the Investigation Tax thesis or the broader ICP conversation. When this happens:

1. **Flag the source** in the daily research brief under a `## Source Discovery` section at the end, with:
   - Source name and URL
   - Why it's valuable (credibility, audience overlap with ICP, editorial quality, signal-to-noise ratio)
   - What kind of signals it produces (practitioner pain, competitive intel, industry data, conference coverage, etc.)
   - Recommended scan frequency (daily, weekly, when events occur)
2. **Ask the founder** whether to add it to the permanent source list
3. **If approved**, add it to the Sources to Scan table above with a full entry (source, what to look for, search terms)

---

## 6. POST COMPOSITION & PLATFORM ADAPTATION

### Composition Procedure

1. Read today's research brief from Signal Repository (Section 5 output).
2. Check the pillar rotation schedule (below) — which pillar is today?
3. **Signal Finder:** Select the strongest research item that fits today's pillar, or choose an angle from the pillar's ready-to-draft list. Cross-check against `gtm/content/repositories/ideas/_index.md` to avoid repeating angles.
   - **Hook:** check `gtm/content/repositories/hooks/linkedin-hooks.md` for a `fresh` hook that fits the pillar and angle before writing a new one. Follow its caution line (anonymise, round prospect numbers, ask before verbatim quotes).
4. **Reframing:** Match the signal with an original idea from the Idea Repository. What depth can you add that the audience hasn't heard?
5. **Voice Styling:** Review any relevant entries in the Voice Repository for technique inspiration.
6. **Brand Filter:** Compose 2-3 draft options using the voice guide (Section 3). Run the voice check on each draft.
7. **Accuracy Validation:** Run the accuracy check (Section 6A) on each draft. Flag any claims that can't be traced to a source document or that overstate the evidence. Fix or soften flagged claims before presenting.
8. Present drafts to founder with a one-line note on which is strongest and why. Include the accuracy validation summary for each draft.

### Pillar Rotation (5 posts/week)

| Day | Pillar | Rationale |
|---|---|---|
| Monday | Practitioner Pain | Start the week responding to weekend forum activity |
| Tuesday | Investigation Tax | Core insight — mid-week professionals are most active |
| Wednesday | Build-in-Public | Mid-week vulnerability. People engage with founder stories on hump day. |
| Thursday | Contrarian Reframe | Short, punchy — catches the end-of-week scroll |
| Friday | Practitioner Pain or Investigation Tax | Reinforce the core message before weekend |

This is a starting hypothesis. After 2 weeks, check which pillar generates the most engagement and adjust. If Practitioner Pain outperforms everything, do it 3x/week.

### LinkedIn Post Constraints

- **Length:** 150-250 words for most posts. Contrarian Reframes can be shorter (80-120 words). Build-in-Public can be longer (up to 350 words) if the story demands it.
- **Hook:** First 2 lines must be visible before "see more" on LinkedIn. These lines must create enough tension or curiosity that the reader clicks. Write the hook first. If the hook doesn't work, the post doesn't work.
- **No links in the post body.** LinkedIn suppresses posts with outbound links. If a reference is needed, say "link in comments" and provide separately.
- **Hashtags:** Maximum 3, placed at the very end. Use only: #AI #EngineeringLeadership #SaaS #Startups #SupportEngineering — rotate based on post topic. Hashtags are optional, not mandatory.
- **Posting time:** Between 8:00-9:00 AM IST for India audience, or 8:00-9:00 AM EST for US audience. The founder decides which timezone to optimize for based on current ICP focus.

### X (Twitter) Adaptation

Every LinkedIn post gets adapted for X. The intelligence pipeline produces one core idea; platform adaptation shapes it for each channel's dynamics.

**Adaptation rules:**
- **Single tweet (default):** Distill the LinkedIn post to its single strongest sentence or reframe. Under 280 characters. This is the hook or the contrarian take — the line that could stand alone.
- **Thread (for longer ideas):** Use when the LinkedIn post has 3+ distinct points worth separating. First tweet is the hook. Each subsequent tweet is one complete thought. End the thread with the open question. Maximum 5 tweets.
- **Quote tweet / reply:** When the post is responding to a specific creator's content, use quote tweet format. Reference the original directly.
- **No hashtags** on X unless trending and directly relevant.
- **Tone shift:** X is faster, sharper, more conversational. Strip any remaining formality. Fragments work. Incomplete sentences work. The bar is: would you say this out loud to a peer?
- **Posting time:** 30-60 minutes after the LinkedIn post. Different audience, different scroll time.
- **Engagement:** Reply to early commenters within the first hour. X rewards fast engagement loops.

### Draft Delivery Format

```
DRAFT [A/B/C]
Pillar: [which pillar]
Research source: [if based on daily research, link to the source]
Hook strength: [why this hook works]

---

LINKEDIN VERSION:

[Full post text here]

Hashtags (optional): #X #Y #Z
Recommended posting time: [time]

---

X VERSION:

[Tweet or thread text here]

---

COMPANY PAGE VERSION (if blog post):

[Teaser/summary for BuildWright company LinkedIn page — written in company voice, links to full blog]

---
```

**Agent recommendation:** After presenting all drafts, state which draft is strongest and one specific reason why. The founder makes the final call.

**Company page drafts:** When a blog post is being published, also draft a company page version alongside the personal profile and X versions. The company page version is a teaser that drives readers to the full blog. It should be 100-150 words, written in company voice ("BuildWright" or "our team" as subject), and can reference the product directly.

### After Founder Publishes

1. Save the selected draft to the appropriate published directory:
   - Personal profile posts: `gtm/content/linkedin/published/YYYY-MM-DD-slug.md`
   - Company page posts: `gtm/content/linkedin-company/published/YYYY-MM-DD-slug.md`
   - X posts: `gtm/content/x/published/YYYY-MM-DD-slug.md`
2. Update the corresponding platform `_index.md` files.
3. Mark the used angle in `gtm/content/repositories/ideas/_index.md` as used (with date and post link).
4. If the post used a hook from `gtm/content/repositories/hooks/linkedin-hooks.md`, set its status to `used` with the date and post link.

---

## 6A. ACCURACY VALIDATION

Every draft must pass an accuracy check before presentation. The voice check (Section 3) ensures the post sounds right. The accuracy check ensures the post *is* right. Credibility compounds — one false or exaggerated claim destroys it faster than ten good posts can build it.

### The Six Checks

Run these against every draft, for every factual claim in the post:

**1. Claim Tracing**
Every statistic, number, or factual assertion must trace to a specific source document in `docs/` or a verifiable external source captured in the Signal Repository. If a claim can't be traced, either source it or remove it.

| Example | Traceable? |
|---|---|
| "engineers spend 70% investigating" → product_hypothesis.md H1, confirmed by HighRadius | Yes |
| "AI navigates codebases faster than any human" → demo on sandbox app only | No — overclaim without production evidence |

**2. Quote Accuracy**
Any text in quotation marks must be the exact wording from the source. Paraphrases must not be in quotes. If quoting from a third-party source (article, talk, forum post), verify the quote against the original — do not quote from memory or summary.

**3. Attribution Check**
People, companies, studies, and data sources referenced in the draft must be correctly attributed. Verify: Is the person's name spelled correctly? Is their role/title accurate? Is the company name correct? Is the study/data from the source claimed?

**4. Implication Check**
Read each claim and ask: does the draft imply more than the evidence supports?

Common failure modes:
- Presenting a hypothetical scenario as a measured result ("An engineer wastes 45 minutes" — is this measured or illustrative?)
- Presenting demo/sandbox capability as production-proven ("Our AI finds prior tickets in seconds" — proven at scale or in a controlled test?)
- Presenting one company's data as universal ("Engineers spend 70% investigating" — true at HighRadius and iCertis, but framed as if true everywhere)
- Using definitive language ("always," "every," "never") when the evidence supports directional claims ("often," "typically," "in the teams we've studied")

When a claim is illustrative or directional, ensure the language signals this. "An engineer who follows a bad AI suggestion for 45 minutes..." (hypothetical framing) is fine. "Engineers waste 45 minutes on bad AI suggestions" (stated as fact) is not, unless measured.

**5. Recency Check**
Time-relative references must be accurate at publish time:
- "Last week" — verify the event falls within the 7 days before the publish date
- "Recently" — verify the event is within 30 days
- "A new study" — verify it's from the current year
- Data and statistics — verify they're from a credible, recent source (not outdated industry numbers presented as current)

**6. Overclaim Check**
Cross-reference against `docs/product/04_weakest_links.md`. The weakest links document captures the honest constraints and limits of BuildWright's thesis. Any draft claim that contradicts or exceeds these constraints is an overclaim.

Key constraints to check against:
- Platform accuracy on real codebases is unproven at scale (Weak Answer 3)
- The competitive window is 18-24 months, not 3-5 years (Weak Answer 4)
- The 70/30 split may only hold for immature products (product_hypothesis.md H1 risk)
- NRR projections are aspirational, not demonstrated (Weak Answer 5)
- The demo was on a sample app, not production code (H3 evidence)

**7. Roadmap Alignment Check**
Read each claim about what the product does or doesn't do and ask: does this imply a capability ceiling that contradicts the product roadmap?

The trust progression model is: Level 0 (suggest) → Level 1 (draft) → Level 2 (execute with review) → Level 3 (auto-resolve). Content must never frame a current limitation as a permanent design boundary.

Common failure modes:
- Saying "our AI doesn't diagnose" when the product does form root cause hypotheses (undersells current capability)
- Saying "the engineer always decides" when the roadmap includes autonomous resolution at high confidence (implies a permanent ceiling)
- Framing the product as "the step before the fix" when the roadmap includes suggesting fixes with PRs (boxes out future scope)
- Using "we chose not to" language about capabilities that are on the roadmap — this tells the market you've made a permanent decision when you've made a sequencing decision

The right framing pattern: describe the **current stage** of a **progression**, not a fixed endpoint. "The AI presents a hypothesis. The engineer validates." is accurate today and leaves room for tomorrow. "The AI doesn't diagnose" closes a door the roadmap intends to open.

When a draft describes current product behavior, check: would this sentence still be true — or at least not embarrassing — when the product reaches the next trust level? If not, rewrite to describe the current behavior as a stage, not a ceiling.

### Validation Output Format

Present the accuracy validation as a summary table with each draft:

```
ACCURACY VALIDATION — DRAFT [A/B/C]

| # | Claim | Source | Status |
|---|---|---|---|
| 1 | [claim text] | [source document or external reference] | Pass / Caution / Flag |
| 2 | ... | ... | ... |

Verdict: [Pass / Pass with notes / Conditional pass / Fail]
Notes: [any caveats, softening suggestions, or required fixes]
```

**Status definitions:**
- **Pass** — claim is accurately sourced, correctly attributed, and appropriately scoped
- **Caution** — claim is directionally correct but uses language that could imply more precision or universality than the evidence supports. Acceptable if the founder is aware.
- **Flag** — claim cannot be traced to a source, contradicts a known constraint, or materially overstates the evidence. Must be fixed or removed before publishing.

### When a Draft Fails

If any claim receives a **Flag** status:
1. Rewrite the specific sentence to either (a) soften the language to match the evidence, or (b) remove the claim entirely
2. Re-run the accuracy check on the rewritten version
3. Present both the original and corrected versions to the founder with an explanation of what changed and why

A draft with one or more **Caution** items can be presented as-is, but the caution notes must be visible to the founder so they can make an informed decision.

A draft with zero Flags and zero Cautions is the standard to aim for.

---

## 6B. COMMENTS — REPLYING ON OTHER PEOPLE'S POSTS AND YOUR OWN

Comments are short-form writing in Srikanth's voice and everything in §3 applies. They are covered separately because the failure modes are different: a comment is 30 to 70 words, so any composed structure is visible immediately, and it sits under someone else's argument, so the social posture matters as much as the prose.

This section exists because two comment drafts in one session were rejected as "AI slop" for reasons that the post-writing guardrails did not catch.

### Length and shape

- **25 to 70 words.** One point. If there are two points, pick the better one.
- **One to three short paragraphs**, or a single paragraph. Never more.
- A comment makes one point and stops. It does not have an arc, a build, or a landing.

### The one rule that matters most

**No manufactured rhythm.** These constructions read as composed, and composed reads as AI:

| Banned | Example that was rejected |
|---|---|
| Parallel-structure closer | *"The line holds on the org chart. It doesn't hold in the room."* |
| Reversal punchline | *"Organisations don't group them together. Customers do."* |
| Reflective opener | *"The line about X is the part I keep turning over."* |
| Meta-commentary on the post | *"That line is the post."* |
| Aphorism as the last line | Any sentence built to be quotable |

The accepted version of that same comment, kept close to Srikanth's own dictation:

> Organisations don't group them together. It happens because whenever a customer success team tries to be proactive, they get asked about the status of the open issue, the RCA, and the guarantee that it won't repeat.

One paragraph, no beats, no closer. The idea is not improved by being made quotable.

### When Srikanth dictates the comment

**Fix grammar, word order, and ambiguous referents. Change nothing else.** Do not restructure into short parallel sentences, do not add a landing line, do not split one thought across three paragraphs for rhythm. His raw version is the draft to correct, not a brief to improve. See `memory/feedback_no_manufactured_aphorisms.md`.

### Referents — the cold reader problem is worse in comments

A comment appears under a post the reader may not have read closely and above other comments. Never open with "that line," "this part," or "your point" without saying which. Either quote the line, or name it ("your second-to-last paragraph"). A comment whose subject is unclear in the first three words is dead.

### Posture

- **Name the author first** when responding to their argument directly. It is attribution and it changes who the comment is addressed to.
- **Give them their strongest point before pushing on the gap.** Disagreement lands when the author can see you read it.
- **Add one thing the post did not say.** Agreement with no addition is noise. If there is nothing to add, don't comment.
- **Never condescend.** Especially to practitioners more junior than Srikanth. The comment is a peer talking, not a correction.
- **Never name BuildWright in a comment on someone else's post.** Founder's explicit call (2026-08-28). The idea carries on its own and anyone interested clicks the profile. The same restriction as §3's "no selling in the post body," applied to other people's real estate.
- **No emoji. No hashtags.** Same as posts.

### Replying to comments on Srikanth's own posts

Different job. Someone gave him their attention, so the reply is a continuation, not a rebuttal.

- Name them, and credit the phrase they used if it was good.
- Add one thing that extends their point rather than restating it.
- Two to four sentences.
- Reference: the reply to Pavan Pochu on the 2026-08-24 WTP post. Pavan called the qualifying question "a pricing and prioritisation system in the form of discovery"; the reply credited that phrase back to him and added the sponsor's-top-3 filter as the extension.

### Worked examples from 2026-08-28

**Kateryna Babenko, on operational knowledge no longer being scarce.** Her closing argument was that organisations will need fewer people who know how the system works and more who know what it should be doing. The comment agreed by name and flipped the mechanism: the people who know how a system works learnt it by doing repetitive boring work for years, a system can learn that now and produce the diagnosis, which moves the support engineer to deciding on the diagnosis and improving the system. Agreement plus one addition, no product mention.

**Mariam Talakhadze, on separating Customer Success from Customer Support.** Her argument was that organisations damage both by grouping them. The comment disagreed on the cause: organisations don't group them, it happens because whenever a customer success team tries to be proactive they get asked about the status of the open issue, the RCA, and the guarantee it won't repeat. Relocating the cause is the addition. Note this position is consistent with the published 2026-06-25 post `support-is-the-differentiation` and with `memory/project_customer_success_is_the_pie` — check both before commenting on any CS-versus-support post, because Srikanth has a settled view here and it is not the consensus one.

### Comment checklist

1. Is it under 70 words?
2. Does it add something the post did not say?
3. Is the subject of the first sentence unambiguous to someone who skimmed the post?
4. Read it out loud. Does any sentence exist for rhythm rather than meaning? Cut it.
5. Zero em dashes, zero emoji, zero hashtags, no BuildWright mention.
6. If Srikanth dictated it, has anything beyond grammar been changed? Put it back.

---

## 7. ENGAGEMENT & PIPELINE BRIDGE

This section connects content performance to the GTM pipeline. Monitor both LinkedIn and X.

### Metrics Collection — Manual Process

The founder provides engagement data manually. The agent cannot access LinkedIn or X analytics directly.

**Before generating any new drafts, the agent MUST:**
1. Check `linkedin/_index.md` and `x/_index.md` for any published posts with `pending` tier or `0` metrics.
2. Ask the founder to paste current numbers for those posts before proceeding with new content.
3. LinkedIn posts gain traction over days and weeks — check metrics at multiple intervals, not just once:
   - **24-48 hours:** First read on initial traction.
   - **1 week:** LinkedIn's algorithm resurfaces posts that get late engagement. A post that looks mediocre at 48 hours can break out at Day 5.
   - **2 weeks:** Final baseline for performance tier assignment.
4. Update post frontmatter and indexes with each new data drop.

This is non-negotiable. The flywheel only learns if data flows back in. Don't skip this step to get to drafting faster.

### Daily Engagement Monitoring

When the founder provides metrics, process them:

1. **Who engaged?** Ask the founder to flag notable commenters/engagers — names and titles.
2. **ICP check:** For each engager, check: Do they match the ICP from the GTM skill (Section 2)? Title match? Company size match? Tech stack indicators?
3. **If ICP match:** Add to the GTM pipeline Google Sheet, tab: `Leads`, with `source: linkedin_content_engagement` or `source: x_content_engagement`. Include the post they engaged with as a personalization hook.
4. **Connection queue:** If the engager is not already connected (LinkedIn) or followed (X), queue a connection request / follow. The connection note should reference the post they engaged with — not a pitch.

### Inbound Signal Detection

Monitor for these high-value inbound signals on both platforms:

| Signal | Action |
|---|---|
| Someone comments with a specific pain point ("we have this exact problem") | Alert founder immediately. This is a warm lead. Research the person's company. Draft a DM. |
| Someone DMs after seeing a post | Alert founder immediately. Draft a response that continues the conversation — no pitch in first reply. |
| Someone tags a colleague ("@name you need to see this") | Research the tagged person. If ICP match, add to pipeline. Queue connection request. |
| Post gets shared/retweeted by someone with 5,000+ followers | Note the amplifier. Consider engaging with their content to build a relationship. Add to Creator Repository if relevant. |
| Quote tweet with commentary | Engage with the quote tweet. If positive, thank and extend the conversation. If challenging, respond thoughtfully — public disagreement done well builds credibility. |

### Feed Results Back to Repositories

After engagement monitoring:

- Update post frontmatter with actual metrics (impressions, engagements, engagement rate, ICP engagers).
- Update performance tier in `_index.md` (top / average / low — based on comparison to running average).
- If a post hits 3x average engagement, write an outlier breakdown in `gtm/content/repositories/signals/outliers/`. Analyze: what made this work? Topic? Format? Hook? Timing? Feed this insight into future Signal Finder.
- If a new creator emerges from engagement (someone with authority who engages multiple times), add them to Creator Repository.

### Weekly Content Performance Report

Save to `gtm/content/reports/week-NN-YYYY-MM-DD.md`:

```
# Content Performance — Week [N] (YYYY-MM-DD to YYYY-MM-DD)

## LinkedIn
- Posts published: [X]
- Total impressions: [X]
- Total engagement (likes + comments + shares): [X]
- Engagement rate: [X]%
- Profile views this week: [X]
- New followers: [X]

## X (Twitter)
- Posts published: [X]
- Total impressions: [X]
- Total engagement (likes + replies + retweets + quote tweets): [X]
- Engagement rate: [X]%
- Profile views this week: [X]
- New followers: [X]

## Pipeline Impact
- ICP engagers identified (both platforms): [X]
- Connection requests / follows queued from content: [X]
- Leads added to pipeline from content: [X]
- Inbound DMs received: [X]
- Meetings attributable to content: [X]

## Content Analysis
- Top-performing post: [title/hook] — [platform] — [impressions] impressions, [engagement] engagements
- Top pillar this week: [pillar name] — [avg engagement]
- Worst pillar this week: [pillar name] — [avg engagement]
- Outlier posts written to signals/outliers: [count]

## Community Engagement (Reddit/HN)
- Comments posted: [X]
- Total upvotes across comments: [X]
- Threads where comment was top-5 reply: [X]
- Profile clicks attributable to comments: [if measurable]

## Repository Health
- Creator Repository entries: [total] ([new this week] new)
- Idea Repository: [total] ideas, [used] used, [fresh] fresh
- Signal Repository: [items this week] daily items captured
- Angles exhausted this week: [list]

## Recommendation
[Increase/decrease/maintain allocation for specific pillars. Flywheel adjustments.]
```

---

## 8. COMMUNITY ENGAGEMENT — Reddit, HN, Dev.to

Community engagement is separate from posting on your own channels. It's joining practitioner conversations where the pain is already being discussed — and adding genuine value without selling.

### Why This Matters

A well-placed comment on a high-engagement Reddit thread reaches more of your ICP than a LinkedIn post to a small network. You meet practitioners in *their* conversation, not yours. One insightful comment builds more credibility than ten posts — because it's unsolicited expertise with no obvious agenda.

### The Rules — Non-Negotiable

**Do:**
- Share the *insight*, never the product. The 70/30 investigation-to-fix ratio, the "knowledge retrieval, not debugging" reframe, the invisible line item — these are genuine contributions.
- Add depth that isn't already in the thread. If everyone is complaining, bring the data or the reframe.
- Reference your own experience as a founder/engineering leader. "We've been studying this across multiple enterprise teams" is credible.
- Be genuinely helpful — answer questions, share frameworks, point to useful resources (that aren't yours).

**Do NOT:**
- Mention BuildWright by name. Ever. On any of these platforms.
- Link to your website, landing page, or LinkedIn profile.
- Comment on every relevant thread. Cherry-pick 2-3 per week maximum.
- Get into arguments. Make your point, respond once if challenged, then move on.
- Pretend to be a random practitioner. You're a founder who's studied this problem deeply. Own that perspective.

**The conversion path is indirect:** Someone reads an insightful comment → clicks your profile → sees your bio → finds your LinkedIn or X. You don't push them there. They pull themselves.

### Platform-Specific Approach

| Platform | Best For | Comment Style | Frequency |
|---|---|---|---|
| Reddit (r/devops, r/sre, r/ExperiencedDevs) | Practitioner pain threads where people are venting or seeking solutions | Concrete, data-backed, empathetic. Lead with the 70/30 stat or the reframe. Short — 3-5 sentences max. | 1-2 comments/week |
| Hacker News | Show HN competitors, Ask HN about debugging/support, MTTR/observability articles | First-principles, Deutsch-style reasoning. HN rewards intellectual depth and contrarian takes grounded in evidence. | 1 comment/week |
| Dev.to | Skip for now — better for publishing articles than commenting | Come back in Month 2 when ready for long-form canonical pieces. | — |

### How to Pick Threads

The daily research brief (Section 5) flags threads with a **Comment Opportunity** field. Criteria for flagging:

1. **High engagement** — 20+ upvotes or 10+ comments. The thread has an audience.
2. **Pain is vivid** — practitioners are describing specific frustrations, not abstract complaints.
3. **No one has named the investigation tax lens yet** — Srikanth's comment would add a perspective that isn't in the thread.
4. **Thread is fresh** — posted in the last 48 hours. Comments on old threads get no visibility.

### Comment Drafting

When a comment opportunity is flagged, the agent drafts a suggested comment alongside the day's LinkedIn/X drafts. Format:

```
COMMENT DRAFT
Thread: [URL]
Platform: [Reddit/HN]
Angle: [what insight to contribute]

---

[Comment text — 3-5 sentences, no links, no product mention]

---
```

The founder reviews, edits, and posts from their own account. The agent does not post comments.

### Comment Archive

Store posted comments in `gtm/content/repositories/signals/comments/`:
```
gtm/content/repositories/signals/comments/
└── YYYY-MM-DD-platform-slug.md
```

Track: date, platform, thread URL, comment text, upvotes (check after 48 hours). Comments that get 10+ upvotes are worth noting — the angle resonated and should inform future posts.

---

## 9. MEASUREMENT & KILL CRITERIA

### Weekly Metrics

| Metric | Week 1-2 | Week 3-4 | Month 2+ |
|---|---|---|---|
| Posts published (LinkedIn + X) | 5+ each | 5+ each | 5+ each |
| Avg impressions per post (LinkedIn) | Baseline (no target) | 500+ | 1,000+ |
| Avg impressions per post (X) | Baseline | 200+ | 500+ |
| Engagement rate (LinkedIn) | Baseline | >3% | >5% |
| Engagement rate (X) | Baseline | >2% | >4% |
| Profile views / week (LinkedIn) | Baseline | 100+ | 300+ |
| ICP engagers / week (both platforms) | 0-2 | 3-5 | 5+ |
| Inbound DMs / week (both platforms) | 0 | 1+ | 2+ |
| Pipeline leads from content | 0 | 1-2 | 3+ |
| Owned audience growth (ICP followers) | Baseline | +10/week | +25/week |

### Kill Criteria

| ID | Trigger | Window | Action |
|---|---|---|---|
| CKS-1 | Zero impressions growth after 3 weeks of daily posting | 3 weeks | Content is not reaching the right audience. Review hashtag strategy, posting time, and whether Srikanth's profile is optimized for ICP discovery. Check if X is outperforming LinkedIn or vice versa — double down on what works. |
| CKS-2 | Engagement rate <1% after 4 weeks and 20+ posts | 4 weeks | Content is being seen but not resonating. Review pillar mix. Test radically different angles. Consider the voice — is it too polished? Too generic? |
| CKS-3 | Zero ICP engagers after 4 weeks | 4 weeks | Content is attracting the wrong audience. Check: are the posts about problems VP Engineering / Head of Support actually care about? Or are they attracting other founders/marketers? |
| CKS-4 | Zero inbound DMs after 8 weeks of daily posting | 8 weeks | Content is not converting attention into conversation. Add a clearer "what I do" to profiles on both platforms. Test adding a soft CTA to 1 post/week. |
| CKS-5 | Repository stagnation — no new creators or ideas added for 2 consecutive weeks | 2 weeks | The flywheel is losing input diversity. Dedicate a research session to finding new creators, reading a new book/paper, or exploring an adjacent subreddit. |

### Optimize (Don't Panic)

| Trigger | Action |
|---|---|
| One pillar consistently 2x+ outperforms others | Increase that pillar to 3x/week. Reduce lowest performer. |
| Posts with named people/conversations outperform solo-insight posts | Lean into the dialogue format. Reference more conversations. |
| Shorter posts outperform longer posts | Shift default length down. More Contrarian Reframe style. |
| A specific research source (e.g., Reddit r/devops) consistently produces the best posts | Increase monitoring frequency for that source. |
| One platform consistently outperforms the other | Shift effort toward the stronger platform. Use the weaker one for repurposed/adapted content only. |
| A creator in the Creator Repository consistently amplifies content | Build a relationship. Engage with their posts. Consider collaboration. |

---

## 10. WEEK 1 CONTENT CALENDAR — Pre-Loaded

These posts are derived from the Investigation Tax document and Srikanth's existing voice. They give a running start on Day 0 (Monday, March 23) without requiring research results. X adaptations included.

### Monday — Pillar 3 (Practitioner Pain)

**Angle:** The invisible time tax on support engineers.

**LinkedIn draft seed:** Your support engineers spend 70% of every ticket's resolution time on investigation. Not fixing. Investigating. Querying databases, tracing code, searching logs, cross-referencing past tickets. The fix itself is usually straightforward once you know what's wrong. No dashboard shows this. There's no budget line item called "investigation waste." It hides inside engineering headcount and SLA reports. But the cost is real. 500 tickets a month × 2 hours of investigation each = 1,000 engineering hours. Every month. Spent searching, not solving. What would your team build if they got those hours back?

**X adaptation:** Your support engineers spend 70% of every ticket on investigation. Not fixing. Investigating. No dashboard shows this cost. 500 tickets/month × 2 hours each = 1,000 engineering hours spent searching, not solving. What would your team build with those hours back?

### Tuesday — Pillar 1 (Investigation Tax)

**Angle:** Knowledge concentration risk.

**LinkedIn draft seed:** In most support organizations, 2-3 senior engineers carry the entire codebase in their heads. They're the ones who get pulled into every escalation. Not because they're the best fixers. Because they're the only ones who know where to look. That's not a team. That's a single point of failure wearing a hoodie. What happens when one of them leaves? The investigation time for the remaining team doubles overnight. Not because the problems got harder. Because the knowledge walked out the door. How are you protecting against this?

**X adaptation:** 2-3 senior engineers carry your entire codebase in their heads. That's not a team. That's a single point of failure wearing a hoodie. When one leaves, investigation time doubles overnight. Not harder problems. Lost knowledge.

### Wednesday — Pillar 2 (Build-in-Public)

**Angle:** Why we started BuildWright / the Deutsch Razor origin.

**LinkedIn draft seed:** David Deutsch says every problem that isn't forbidden by the laws of physics is soluble. The only question is whether you have the right knowledge. My cofounder and I kept running into the same pattern across engineering teams: brilliant people spending most of their time on investigation, not problem-solving. The investigation step isn't a physics problem. It's a knowledge problem. So we decided to solve it. Two founders. No funding. One hypothesis: if you automate the investigation, you give engineers back the part of the job they actually signed up for. We're testing that hypothesis right now. I'll share what we learn — what works and what breaks.

**X adaptation:** David Deutsch: every problem not forbidden by physics is soluble. You just need the right knowledge. Engineers spend most of their time investigating, not solving. Investigation isn't a physics problem. It's a knowledge problem. We're building the fix. Will share what works and what breaks.

### Thursday — Pillar 4 (Contrarian Reframe)

**Angle:** Support doesn't scale with headcount.

**LinkedIn draft seed:** Every time ticket volume goes up, the answer is "hire more engineers." It's the most expensive possible response to a knowledge problem. Hiring scales linearly. Knowledge compounds. If your investigation process depends on human memory — who touched this code, what happened last time, where are the logs — then every new engineer starts from zero. The institutional knowledge doesn't transfer. It just concentrates further in the people who've been there longest. Support scales with knowledge systems, not headcount. The question is whether your team is building those systems or just absorbing the load.

**X adaptation:** Ticket volume goes up. "Hire more engineers." The most expensive possible response to a knowledge problem. Hiring scales linearly. Knowledge compounds. Support scales with knowledge systems, not headcount.

### Friday — Pillar 3 (Practitioner Pain)

**Angle:** The engineer burnout angle.

**LinkedIn draft seed:** An engineering manager I spoke with tracked their team's time on support tickets. 15 of 48 minutes in mean time to resolution was actual debugging. The rest was context gathering. Reading logs. Searching past tickets. Tracing code they didn't write. Asking the one person who remembers the last time this broke. Support investigation is repetitive, fragmented, and often thankless. It's also the part of the job most likely to burn out your best people. Not because the work is hard. Because the work is tedious. They signed up to build. You're asking them to search.

**X adaptation:** 15 of 48 minutes in MTTR is actual debugging. The rest? Context gathering. Reading logs. Searching old tickets. Asking the one person who remembers. Your engineers signed up to build. You're asking them to search. That's where burnout lives.

---

## 11. GENERATION WORKFLOW

This skill produces content and maintains the flywheel. Follow this workflow:

1. **Collect metrics first (MANDATORY).** Before doing anything else, check `linkedin/_index.md`, `linkedin-company/_index.md`, and `x/_index.md` for published posts with `pending` tier or stale metrics. Ask the founder: "Before we draft today's post — can you paste the current numbers for [post name]? (Impressions, likes, comments, shares, and any notable engagers.)" Do not skip this step. Do not proceed to drafting until metrics are collected or the founder explicitly defers.
2. **Update repositories.** Record the metrics in post frontmatter and indexes. Check for ICP engagers. Flag leads. If any post hit 3x average, write an outlier breakdown.
3. **Load context:** Read source documents listed in the header. Check repository indexes for recent activity, used angles, and top-performing patterns.
4. **Signal Finder:** Run daily research procedure (Section 5). Save brief to Signal Repository.
5. **Check rotation:** Determine today's pillar from the schedule (Section 6).
6. **Intelligence pipeline:** Run through Signal Finder → Reframing → Voice Styling → Brand Filter (Section 6 composition procedure).
7. **Compose:** Draft 2-3 post options with LinkedIn + X adaptations. Run voice check (Section 3) on each.
8. **Validate:** Run accuracy check (Section 6A) on each draft. Fix any flagged claims before presenting. Include validation summary with each draft.
9. **Present:** Deliver drafts to founder with recommendation and accuracy validation results.
10. **Community engagement:** If any research items have Comment Opportunity = Yes, draft a suggested comment alongside the post drafts. Present to founder for review.
11. **Archive:** After founder publishes, save to `linkedin/published/` and `x/published/`. Update indexes. Mark used angles. Archive any posted comments.
12. **Feed back:** Write outlier breakdowns for high performers. Add new creators discovered through engagement. Update idea freshness.
13. **Weekly:** Generate content performance report (Section 7). Adjust pillar allocation. Review repository health. Check comment performance (upvotes on posted comments).
