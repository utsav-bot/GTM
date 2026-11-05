# Website Review: Buyer Lens

**Site reviewed:** https://buildwright-site-69f3nionk-srikanths-projects-9bd3724b.vercel.app (Vercel preview)
**Pages:** Home, How it works, Calculator, Benchmark, Playground, About, Why
**Date:** 2026-10-16
**Method:** Copy review of the rendered text on every page. Visual design, motion and mobile layout were not assessed.

## Who is reading

**Primary reader: VP of Customer Support / Customer Operations** at a B2B software company that sells configured software to enterprises (Unilog / HighRadius / Model N shape). Owns the escalation queue, SLAs and CSAT. Sits next to customer success on renewals. Lives in Zendesk, Salesforce Service Cloud or ServiceNow, not in Jira. Has already been pitched AI deflection by Zendesk AI, Intercom Fin, Sierra and Decagon. Will forward the site to the VP Engineering, who owns the code and the security review.

**Secondary reader: VP Engineering**, who decides whether BuildWright gets read access to the codebase and logs.

The question the primary reader is asking: *"Is this different from the five AI support tools I saw this quarter, and can I trust it with my customers' escalations?"*

Scores are out of 10, for how well the section moves this reader toward booking a demo.

---

## Scorecard

| # | Page / Section | Score |
|---|---|---|
| 1 | Home: Navigation | 5 |
| 2 | Home: Hero | 7 |
| 3 | Home: The problem ("Stop playing hot potato") | 5 |
| 4 | Home: The solution ("Skip the hunt") | 4 |
| 5 | Home: What BuildWright does ("Clear the ticket queue") | 5 |
| 6 | Home: How it works (5 steps + integrations) | 7 |
| 7 | Home: Founders | 6 |
| 8 | Home: FAQ | 8 |
| 9 | Home: Final CTA + footer | 7 |
| 10 | How it works page | 8 |
| 11 | Calculator page | 6 |
| 12 | Benchmark page | 5 |
| 13 | Playground page | 3 |
| 14 | About page | 4 |
| 15 | Why page | 6 |
| | **Overall** | **5.7** |

The strongest material is the trust story: read-only, Shadow / Copilot / Autopilot, graded evidence, and the build-vs-buy answer. The weakest points are the length of the copy (see the next section) and three things a support buyer looks for first: proof from a real customer, the tools they actually run, and numbers they can verify.

*Revised 2026-10-16 after founder feedback that the site reads like a stack of LinkedIn posts. Sections 3, 4, 12 and 14 were marked down for length.*

---

## The biggest problem: the site reads like LinkedIn posts

The site is too long, and it's long in a particular way. Every section is written like a LinkedIn post: it sets a scene, builds tension, delivers a takeaway, and ends on a call to action. That structure works in a feed, where one post gets someone's full attention. On a website it's a problem. A VP of Support scans the headlines, looks for proof, and decides in under a minute whether to book a demo. Each extra paragraph pushes the proof further down the page.

This is probably why: the content-engine voice rules (hook, tension, reframe, short paragraphs) were written for the feed, and they seem to have been applied to the website too. Websites need a different set of rules (below).

### The numbers

| Page | Words | Paragraphs of 35+ words |
|---|---|---|
| Home | ~1,130 | 7 |
| How it works | ~840 | 3 |
| Benchmark | ~720 | 6 |
| About | ~730 | 7 |
| Calculator | ~380 | 1 |

*(Word counts include the text inside the product mockups.)* Sentence length isn't the problem. Sentences average 11–14 words, which is fine. The problem is that there are too many of them, and too many say the same thing again.

**The same point, made over and over** (counts across Home, How it works, Calculator, Benchmark and About):

| Phrase | Times used |
|---|---|
| "root cause" | 20 |
| "escalation" | 19 |
| "unblock" | 11 |
| "back to business" | 7 |
| "read-only" | 9 |
| "revenue lever" | 5 |
| "Book a demo" | 24 (6 on the 380-word calculator page) |

### Five habits that make it read like LinkedIn

**1. Setting the scene before the point.** Several sections narrate a moment before they say anything about the product.
- "By the time a ticket reaches your team, your customer is already frustrated."
- "When a user gets stuck, their task stops. So does their patience."
- "Imagine a support experience where customers don't need to raise a ticket for every question."
- About: "Tickets come from customers still learning the product, a new admin who inherited the account, or someone who logged a ticket the moment their task stalled."

The buyer already knows their own pain. One line to name it is enough.

**2. Lines written to be quoted.** Some sentences read like takeaways rather than information, which is the pattern flagged in `feedback_no_manufactured_aphorisms`.
- "Enterprise software runs on trust, and trust has to be earned."
- "One confident wrong answer costs more time than the investigation it was meant to save."
- "Faster resolutions pave the way for renewal and expansion conversations."
- "Your engineers do not need another AI tool that sends them down a rabbit hole."

Each one delays the fact that follows it. Cut it and start with the fact.

**3. A paragraph, then bullets that repeat the paragraph.** On About, each of the three sections has a 50–70 word paragraph followed by three bullets that say the same thing again. The home solution section does the same. Keep one: the bullets.

**4. Two headlines for one idea.** The hero H1 and sub-headline both say "back to business faster." The "Noise" and "Self-serve" cards describe the same capability. Home and About share about 70% of their content. The SUP-128 ticket mockup appears on five pages.

**5. A call to action at the end of every section.** The home page has six "Book a demo" buttons in about 1,100 words. When every section ends in a CTA, the reader stops noticing them, the same way they stop noticing "link in comments."

### Web copy rules (instead of the LinkedIn rules)

- **Headline:** 10 words or fewer. It must make sense when skimmed on its own.
- **Supporting line:** one sentence, 25 words or fewer. No scene-setting.
- **Then proof:** a visual, a number with a source, a logo, or a ticket. Not more prose.
- **No paragraph over two sentences.** If it needs three, it's a blog post.
- **Bullets:** eight words or fewer, and they replace the paragraph rather than following it.
- **One idea, one place.** Say each claim once on the page where it matters most, and link to it from elsewhere.
- **CTAs:** hero, after the proof, and at the end. Three per page at most.
- **The skim test:** read only the H1 and H2s. If that doesn't tell the whole story, fix the headlines. Don't add body copy.

**Targets:** Home ~450 words (from ~1,130). How it works ~500. About ~300. Benchmark ~400.

### Before and after

**Home: the problem** (~95 words → 30)

> *Before:* Escalated tickets are a game of hot potato between support and engineering. By the time a ticket reaches your team, your customer is already frustrated. Support and engineering ping-pong questions and follow-ups to work out what went wrong. While it runs, your customer's work is blocked and every hour counts. Senior engineers get pulled off the roadmap to dig through logs and code, the RCA arrives days after the incident, and the whole process repeats on the next escalation.
>
> *After:* Escalations bounce between support and engineering for days. Senior engineers dig through logs instead of building. The customer stays blocked, and the RCA arrives after the damage is done.

**Home: the solution** (~110 words + 3 bullets → 30 words + 3 short bullets)

> *After:* BuildWright investigates every escalated ticket before an engineer opens it. It traces the code, reads the logs, checks past resolutions, and posts the root cause on the ticket.
> - Engineers start at the fix, not the hunt
> - Every resolved ticket speeds up the next one
> - Product knowledge stays when people leave

**How it works: trust levels intro** (~45 words → 12)

> *Before:* Enterprise software runs on trust, and trust has to be earned. BuildWright reads your systems with read-only access and never changes your code, data or production. Every solution runs at a trust level your team sets.
>
> *After:* Read-only, always. Your team decides how much it does on its own.

**How it works: honest grounding** (~60 words → 25)

> *Before:* Your engineers do not need another AI tool that sends them down a rabbit hole. One confident wrong answer costs more time than the investigation it was meant to save. BuildWright never invents an answer. Every diagnosis is graded on evidence. When the evidence is missing, it says so and asks for what it needs.
>
> *After:* Every diagnosis is graded on its evidence. When the evidence isn't there, BuildWright says so and asks for what it needs.

**Benchmark: the problem** (four paragraphs of story → the bug report quote plus one line)

> *After:* Off by a few cents, only sometimes, and nothing in the ticket says where to look. This kind of ticket bounces between teams for days.

**About: each of the three sections** (paragraph + three bullets → headline + three bullets). Delete the paragraphs.

The voice itself is fine: plain words, no hype, no em dashes. The fix is to cut, not to rewrite. Most sections already contain their best sentence. Keep that sentence and delete the rest.

---

## Top five fixes, in priority order

0. **Cut the copy by more than half (see "The biggest problem" above).** Then:
1. **Lead with the escalation investigation, not ticket deflection.** The home page sells deflection first (solution section, the "Noise" and "Self-serve" cards). That puts BuildWright in the most crowded category in support software. The differentiated product is the root cause on the escalated ticket. Put that first and make deflection the supporting point.
2. **Remove or source every unsourced number.** 95%, 52%, 70% "diagnosed independently", 63%, "3x", and "770+ hours" all appear with no source a buyer can check. the internal answer bank already says the 95% has no baseline or case count. It also records 40% of diagnoses accepted at Unilog, which contradicts the "70% diagnosed independently" claim on the calculator page. An enterprise buyer who catches one inflated number discounts the whole site.
3. **Add real customer proof.** Today the site has no logo, no quote and no pilot result. The only proof is an open-source ERPNext bug. Unilog is a live customer. Even anonymized ("A B2B commerce platform: X% of escalation diagnoses accepted by engineers in the first four weeks") beats nothing. Before naming Unilog, confirm the agreement allows it (open item in the answer bank).
4. **Name the support buyer's own tools.** Salesforce Service Cloud is missing from the integrations. So are the log tools enterprises run (Splunk, New Relic, CloudWatch, Elastic, GCP Logging). The hero says "Works in Jira and Linear", which are engineering tools. A support VP reads that as "this isn't for me."
5. **Hide the Playground until it works.** It is in the main nav and says "opening soon." A buyer who clicks it hits a dead end on the second click.

---

## Section-by-section

### 1. Home: Navigation (5/10)

**What works:** Short labels. "Calculator" and "Benchmark" signal confidence. "Book a demo" is always visible.

**What a buyer hits:**
- "Playground" goes to a page that says "opening soon." That reads as unfinished.
- "Why BuildWright" is the page that answers "how are you different," and it's only linked from the footer. That page should be easy to find.
- "About BuildWright" mostly repeats the home page (see #14).

**Fix:** Nav = How it works · Benchmark · Calculator · Why BuildWright · Book a demo. Bring Playground back when it's live.

### 2. Home: Hero (7/10)

> "Unblock your customers in minutes and keep them out of the escalation queue"

**What works:** The H1 is about the customer outcome, which is how a support VP is measured. The ticket mock (file, method, lines, recommended action) shows the product in one glance. "Diagnosis only. Read-only by design." answers the security question before anyone asks it.

**What a buyer hits:**
- "Cut diagnosis time by up to 95%" is the first number on the site and it has no source. "Up to" makes a buyer assume it was the best case.
- The sub-headline says "back to business faster" and "in minutes," repeating the H1 without adding anything new.
- "Works in Jira and Linear" tells a support leader the tool belongs to engineering. Their team works in Zendesk, Salesforce or ServiceNow.
- "AI root cause for B2B support" (eyebrow) is the clearest line in the hero and it's the smallest text.

**Fix:** Keep the H1. Replace the sub-headline with the mechanism: *"BuildWright investigates every escalated ticket across your code, logs and past resolutions, then posts the root cause on the ticket before an engineer opens it."* Change the proof line to *"Read-only. Works in Zendesk, Salesforce, ServiceNow and Jira."* (only list tools that are really supported).

### 3. Home: The problem, "Stop playing hot potato" (5/10)

**What works:** "Hot potato" and "ping-pong questions" describe the escalation loop exactly the way a support leader would. "The RCA arrives days after the incident" is a pain they've felt. The Investigation 70% / Fix bar is a good visual.

**What a buyer hits:**
- **63%** "switch to a competitor after one bad experience" has no source on the page. It reads as a B2C retail stat. Enterprise customers on multi-year contracts don't switch after one bad ticket, so a B2B buyer won't believe it.
- **70%** is attributed to "Practitioner and industry reports." That's vague. It's BuildWright's core thesis, and the label makes it look like the company is citing itself.
- **42%** (Stripe Developer Coefficient) is real but dates from 2018, covers maintenance broadly and speaks to engineering, not support.
- None of the three stats is about escalation cost or renewal risk, which is what this buyer is measured on.

**Fix:** Swap 63% for a B2B number tied to renewals or SLA penalties, with a named primary source (see `feedback_source_authority`). Attribute 70% honestly, e.g. "Measured in discovery across N enterprise support teams," or present it as the thesis instead of a statistic.

### 4. Home: The solution, "Skip the hunt and go straight to the fix" (4/10)

**What works:** The headline is sharp and on-message.

**What a buyer hits:**
- The first sentence, "Imagine a support experience where customers don't need to raise a ticket for every question," is the deflection pitch. Every AI support vendor opens this way. The headline promises investigation and the body opens with deflection.
- "Imagine" asks the reader to picture an outcome when the section should be showing it.
- The bullets are abstract: "support intelligence that learns," "hard-won product knowledge in the system." No specifics.
- "Turn support from a cost center into a revenue lever" comes with no mechanism. As an aim it's fine (see `feedback_outcome_is_aim_not_claim`), but it needs one sentence of *how*: faster RCAs reach the account team before the renewal call.

**Fix:** Open with the escalated ticket: *"When a ticket reaches engineering, BuildWright has already traced the code, read the logs and checked how similar tickets were solved. The root cause is on the ticket."* Move the deflection line to the end.

### 5. Home: What BuildWright does, "Clear the ticket queue" (5/10)

**What works:** Three cards is the right structure. "Find the root cause on every escalation" is the strongest card on the page.

**What a buyer hits:**
- "Eliminate the noise" and "Unblocked without a single call" are the same capability (answer the user before a ticket exists), described twice. A buyer can't tell them apart.
- **52%** "of tickets never needed to be raised" has no source anywhere in the repo. It's also the kind of deflection number Zendesk and Intercom publish, so it pulls BuildWright into their category.
- Card order (Noise → Self-serve → Investigation) puts the commodity first and the differentiator last.

**Fix:** Two cards, investigation first: (1) Root cause on every escalation, (2) Answers before a ticket is raised. Use the third slot for the learning loop ("a fix at one customer speeds up the same issue at the next"), which no deflection tool offers.

### 6. Home: How it works, 5 steps + integrations (7/10)

**What works:** Step 02 is concrete and believable ("An automation rule assigns it to BuildWright"). Step 04 ("loop BuildWright back in with more context, like a senior teammate") is a strong image. Read-only is repeated where it matters.

**What a buyer hits:**
- Step 01 "Ask BuildWright": where does the end user ask? A widget inside the product? The support portal? Who installs it? A support VP will want to know what they have to deploy.
- Step 05 "Delight your customer" is filler. It's the result, not a step.
- "10+ platforms" sits next to a list of 14 logos, which undersells.
- Missing for enterprise: **Salesforce Service Cloud**, Intercom, Splunk, New Relic, CloudWatch, Elastic, GCP/Azure logging. "HyperDX" will mean nothing to most of these buyers.
- Missing entirely: **where BuildWright runs.** The Unilog deployment runs inside the customer's own cloud. For an enterprise buyer that's a top-three question and a real advantage, and the site doesn't mention it.

**Fix:** Merge step 05 into step 04. Add one line under step 01 on where users ask. Add "Runs in your cloud or ours" if it's true for the standard offer.

### 7. Home: Founders (6/10)

**What works:** The pedigree is credible. Ex-CTO at Zaggle and Sr. Director of Engineering at HighRadius tells a fintech buyer that the founders have run this kind of support org.

**What a buyer hits:**
- On the home page, this slot is where buyers expect customer proof. Founder bios in that position make it look like there's no customer proof to show.
- Credentials are listed without a connection to the problem. One line like *"Srikanth ran escalation engineering for HighRadius's enterprise customers"* (if accurate) is worth more than both alma maters.

**Fix:** Replace this slot on the home page with customer proof (fix #3). Keep founders on About, with one line each on why they're the ones to solve this problem.

### 8. Home: FAQ (8/10)

**What works:** This is the best section on the site.
- The build-vs-buy answer is excellent. "We run BuildWright as a challenger next to your build on your real escalations" answers the objection at Vista-owned and engineering-heavy targets head on.
- "In sensitive cases, such as a disputed payment, it stops and escalates" is a specific, fintech-aware detail.
- The security answer is concrete (AES-256-GCM, redaction both ways, 30-day trace, tenant isolation).

**What's missing (what a buyer will ask on the call anyway):**
- **SOC 2 / ISO status**, even if it's "in progress, target date X." Enterprise procurement asks this first.
- **Does our data train your models?** Which LLM providers are used?
- **Deployment:** SaaS, customer VPC, or both.
- **Time to value:** how long from signing to the first diagnosis, and how much work it takes from the customer's team.

### 9. Home: Final CTA + footer (7/10)

**What works:** "We build the demo around your own escalations" is the right offer. It turns the demo into an evaluation, and the buyer gets something out of it either way.

**What a buyer hits:** "Start making support a revenue lever today" is the third use of "revenue lever" on the page and it reads like a slogan by now. The CTA doesn't say what the buyer needs to bring (3–5 recently resolved escalations?), so it's harder to say yes.

**Fix:** *"Send us five escalations your team already solved. We'll show you what BuildWright finds, and you grade it."*

### 10. How it works page (8/10)

**What works:**
- **Shadow / Copilot / Autopilot** is the single most persuasive idea on the site for an enterprise buyer. Trust that's earned step by step, with the customer in control, is how F500 teams adopt anything.
- Step 2.2, "so nobody jumps between six browser tabs," is practitioner language.
- The SUP-214 "Ungrounded" card is a smart move: it shows the product refusing to guess.
- Step zero's Ask BuildWright example ends with "Still blocked? Raise a ticket with this answer attached." That's a good detail.

**What a buyer hits:**
- "Meet the **only** tool that says 'I don't know'" is a superlative a competitor or skeptical VP Eng can disprove in a minute, and it opens the company to a legal challenge. "A tool that says 'I don't know'" is just as strong.
- "Reclaims 770+ hours" isn't explained (per month? per customer? from what volume?). It reads as made up.
- "Slash diagnosis time by up to 95%" appears again (see fix #2).

### 11. Calculator page (6/10)

**What works:** Three inputs, instant output, and the honest footnote ("An estimate, not a quote... Your baseline should come from sampling your own tickets"). The 30-minute cost assessment offer is a good mid-funnel CTA.

**What a buyer hits:**
- **$45/h default fully loaded engineer rate** is an India rate. A US enterprise buyer's fully loaded senior engineer costs $100–150/h. The default undersells the savings by 2–3x and suggests BuildWright is built for offshore teams. Default to a US rate, or let the buyer pick a region.
- **80% of investigation handled at steady state** is the model's biggest assumption. The repo's own measured number is 40% accepted at Unilog. If a buyer asks "where does 80% come from?" on a call, nobody can answer that today.
- The three stat tiles (**95%** less diagnosis time, **52%** smaller volume, **70%** diagnosed independently) look like measured results and none is sourced. The 70% contradicts the 40%.
- "Turn support from cost center to revenue driver" is the heading above a cost calculation. The page doesn't calculate any revenue.

**Fix:** Default rate $110/h with a region toggle. Make "share handled by BuildWright" a slider defaulting to 40–50%, labelled as early pilot data. Remove the three stat tiles or replace them with sourced ones.

### 12. Benchmark page (5/10)

**What works:**
- A real, public, checkable bug (ERPNext PR #53925) with the exact file, method and lines matching the shipped fix. A VP Eng can verify it in five minutes, and that's what makes it persuasive.
- Using only the customer's description as input is the right test.
- "BuildWright doesn't mark its own homework" is a strong heading.

**What a buyer hits:**
- **"This bug was not cherry-picked"** next to a sample of one makes the reader assume it was. Either show a hit rate across N bugs or drop the sentence.
- **τ²-bench results show parity, not an advantage**: retail 0.82 vs 0.81–0.83, airline 0.79 vs 0.80 (slightly below). τ²-bench also tests retail/airline customer-service agents, not root-cause analysis on code. A VP Eng will read this as "it ties the baseline on an unrelated task" and wonder why it's on the page. If the point is "the production agent is solid even with our knowledge layer off," say so in one line. Better: move it below the fold or remove it until there's an RCA-specific result.
- "Roughly 3x more reliably" for learned resolutions has no method or sample size.

**Fix:** Run BuildWright on 20–30 public, closed ERPNext/Odoo bugs and publish the hit rate, misses included. "Correct file in 17 of 25, said 'I don't know' on 4, wrong on 4" would be more persuasive than any number currently on the site.

### 13. Playground page (3/10)

**What works:** The plan (watch it investigate, check the evidence grade, see the trust levels) is the right demo.

**What a buyer hits:** "Playground opening soon." The page is in the main nav and has nothing to try. It repeats cards from three other pages.

**Fix:** Remove it from the nav and sitemap until it's live. If it stays, add a "notify me" email capture so the click at least produces a lead.

### 14. About page (4/10)

**What works:** The mission line, "Make support a revenue lever in your enterprise," and the "Why it matters" paragraph are the clearest statement of the vision on the site. *"Your customer success team relies on them before every escalation call and cross-sell conversation"* speaks directly to the CS-is-the-pie thesis.

**What a buyer hits:**
- About 70% of the page repeats the home page: the same three cards, the same ticket mock, the same founders, the same calculator teaser.
- Wording conflicts with the rest of the site. Here "your team writes the RCA while the ticket is still fresh." Everywhere else BuildWright posts the RCA. A buyer will wonder who actually writes it.
- "52% of support tickets never needed to be raised" appears again, unsourced.
- Nothing about the company itself: why the founders started it, where the team is, who has backed it.

**Fix:** Make About about the company: the founding story (two people who ran escalations at HighRadius and CreditVidya), the vision (eliminate the ticket), the team and backers. Cut the repeated product sections.

### 15. Why page (6/10)

**What works:** "Diagnosis is the last major artisanal process in software engineering" is a memorable, ownable frame. Version control → CI/CD → observability → diagnosis lands with a VP Eng immediately.

**What a buyer hits:**
- The frame is for engineers. A support VP doesn't think in terms of "industrializing diagnosis." This page needs one paragraph in their terms.
- The comparison table compares categories (Ticketing, Monitoring/AIOps, Code copilots). The buyer is comparing **specific alternatives**: Zendesk AI / Intercom Fin (deflection), PlayerZero, Resolve AI, and building it in-house. The real competitors aren't on the page.
- "Manages support tickets: Yes" for BuildWright contradicts the rest of the site, which says BuildWright works *inside* the existing ticketing tool. Showing it as a ticketing tool invites the question "are you replacing Zendesk?"
- "Assembles context from 6+ fragmented tools" vs "10+ platforms" elsewhere.

**Fix:** Change the table columns to *AI deflection tools · AI SRE / incident tools · Build in-house · BuildWright*. Change "Manages support tickets" to "Works inside your ticketing tool." Add a support-leader paragraph under the H1.

---

## Patterns across the site

- **Repetition:** The SUP-128 tax-rounding card appears on five of seven pages. By the third, it looks like the only example there is. Add a second example from another domain (a config issue, a permissions bug, a data-sync failure).
- **Mixed audience:** Pages switch between the support VP ("unblock your customers") and the VP Eng ("roadmap hours") paragraph by paragraph. Pick a primary reader per page: Home and About for support/CS, How it works / Benchmark / Why for engineering.
- **Voice:** Clean. No em dashes, no emoji, short sentences, plain verbs. The FAQ and How it works pages show the plain, honest voice at its best. The weakest copy is where slogans replace mechanisms ("revenue lever," "delight your customer," "support intelligence").
- **Honesty is the brand, and the stats work against it:** The site's best idea is "the tool that says I don't know." Unsourced 95% / 52% / 70% claims undercut it on the same pages. Graded evidence for diagnoses only works as a selling point if the marketing numbers meet the same standard.

## Lens check

- **As VP Customer Success:** After the home page I'd know the product is safe (read-only, trust levels) but not that it works for a company like mine, because no customer like me appears. I'd book the demo because of the FAQ and the "your own escalations" offer, not because of the numbers.
