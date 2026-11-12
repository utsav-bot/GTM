# LinkedIn Messaging Hooks

Ready-to-use opening lines for LinkedIn posts (and X), taken from real customer and prospect calls. Call records stay in the internal repo; see `docs/customer/customer-summaries.md` for account context. Each hook is the first two lines of a post: what shows before "see more". The reframe is where the post should land.

**Rules for using these**
- Never name the company or the person in the post. Use a descriptor: "an engineering leader at an enterprise HR software company".
- Prospect numbers are rough and from one conversation. Round them, and say where they came from ("a team I spoke with last week").
- A quote in quotation marks must be verbatim. If the speaker would recognise it, ask before posting.
- Voice rules from `CLAUDE.md` apply: no em dashes, short sentences, don't start with "I", no selling BuildWright in the body.
- When a hook is used, set its status to `used`, add the post file, and mark the matching angle in `gtm/content/repositories/ideas/_index.md`.

Status: `fresh` (unused), `used`, `exhausted`. Format: story, bold claim, argument, list. Stories travel furthest; see the ranking at the end.

---

## From an enterprise HR software engineering team (2026-11-06)

Legacy applicant-tracking product, 50+ repos, ~250 configuration settings, engineering team using Claude Code on tickets.

### 1. Twenty out of a hundred
**Hook:** About 100 tickets reached one engineering team last period. Twenty needed a code change.
**Reframe:** The other eighty were configuration, data or questions. An engineer still had to investigate each one to find that out. That's the investigation tax, measured by the team paying it.
**Pillar:** Investigation Tax · **Status:** fresh
**Caution:** Prospect's screen-share numbers. Round them, don't name the company.

### 2. The AI that never sees production
**Hook:** Most engineering teams now point AI at their tickets. Almost none let it see production, which is where the answer usually is.
**Reframe:** A coding assistant reads code and schema. The bug usually lives in one customer's configuration and data. A coding assistant is not an investigator.
**Pillar:** Contrarian Reframe · **Status:** fresh
**Pairs with:** hook 7 (same gap, a different team, two months earlier).

### 3. An afternoon and nine weeks
**Hook:** The fix took an afternoon. The customer got it nine weeks later.
**Reframe:** A four-week sprint, four weeks in QA, one week in staging. When the release train is that long, a wrong diagnosis doesn't cost an hour. It costs a cycle. Diagnosis accuracy is a release problem, not just a support metric.
**Pillar:** Practitioner Pain · **Status:** fresh

### 4. Who checks the AI?
**Hook:** An engineer asked the question every AI support vendor should answer first. Who checks the AI's answer?
**Reframe:** Frontline support can't verify an engineering diagnosis. So start where the reviewer can judge it: tickets escalated to engineering. Move to support and success once the product and customer context is built.
**Pillar:** Build-in-Public · **Status:** fresh
**Caution:** Don't name the engineer.

### 5. No test suite covers 250 settings
**Hook:** 250 settings. Hundreds of privilege combinations. No test suite covers that.
**Reframe:** Fix one customer, break another. Regressions in configured software come from combinations nobody can test. The knowledge of which combinations break is the asset.
**Pillar:** Contrarian Reframe · **Status:** fresh
**Overlaps:** ideas index, "Reading the config table is table stakes." Use as a supporting line, or pair with it.

### 6. "We just go to the database"
**Hook:** "We just go to the database and figure it out. That's all." That's how an engineering leader described finding customer context, ticket by ticket.
**Reframe:** Every ticket starts by rebuilding who the user is, what privileges they have and what's switched on. The same lookup, repeated forever, held in nobody's system.
**Pillar:** Practitioner Pain · **Status:** fresh
**Caution:** Verbatim quote. Ask the speaker before using it in quotation marks.

---

## From an AI-native accounting startup's deployment team (2026-09-16, closed-lost 2026-10-26)

### 7. "It still relies on us to construct the prompt"
**Hook:** A deployment engineer uses Claude for every root-cause analysis. His complaint: "It still relies on us to construct the prompt."
**Reframe:** The expertise didn't go away. It moved into the prompt. The model can reason. It can't know which customer, which integration and which data source matter. That context is the product.
**Pillar:** Contrarian Reframe · **Status:** fresh
**Pairs with:** hook 2.

### 8. "Mostly just a manual judgment call"
**Hook:** Ask a support engineer how they tell a configuration problem from a code bug. The honest answer: "Mostly just a manual judgment call."
**Reframe:** The most consequential routing decision in support is made by instinct, with no record of how it was made. That's why it can't be taught or scaled.
**Pillar:** Practitioner Pain · **Status:** fresh

### 9. Half the queue is noise
**Hook:** 100 to 200 tickets a month. About half of them need anyone to act.
**Reframe:** The other half still has to be read, judged and closed by a person. Noise isn't free just because it doesn't need a fix.
**Pillar:** Practitioner Pain · **Status:** fresh

### 10. The deal we lost
**Hook:** A startup said no to us last month. It was the most useful no we've had.
**Reframe:** Low ticket volume and a young codebase mean the investigation pain is real but too small to buy for. The pain grows with age, owners and customers. That told us exactly who to sell to: legacy, multi-owner enterprise software.
**Pillar:** Build-in-Public · **Status:** fresh
**Caution:** Don't name the company. Keep the tone grateful, not sour.

### 11. The person who apologises
**Hook:** At most young software companies, the person who apologises to the customer is not the person who can find the bug.
**Reframe:** No SLA, no RCA process, just "keep the customer informed and give a rough ETA." The frontline owns the apology and none of the evidence.
**Pillar:** Practitioner Pain · **Status:** fresh

---

## From a F500 finance software company (Feb–Jul 2026)

### 12. The demo they didn't like
**Hook:** The best product decision we made came from a customer who didn't like our demo.
**Reframe:** "I'm skeptical... but I do see one opportunity. We tend to get a lot of customer support tickets." A VP of Engineering redirected the whole company in one sentence. Listening beat pitching.
**Pillar:** Build-in-Public · **Status:** fresh

### 13. "Code is the source of truth"
**Hook:** A support lead told me "code is the source of truth." Most support tools never read the code.
**Reframe:** Knowledge bases describe how the product should behave. The code says how it does. Investigation starts where the documentation ends.
**Pillar:** Contrarian Reframe · **Status:** fresh

### 14. A ticket to read the logs
**Hook:** To read the infrastructure logs, the support team had to raise a ticket with another team.
**Reframe:** Investigation inside investigation. Every access boundary adds a queue, and the customer waits through all of them.
**Pillar:** Practitioner Pain · **Status:** fresh

### 15. Everything is critical
**Hook:** At month-end, every ticket is marked critical. Which means none of them are.
**Reframe:** Priority inflation destroys the triage signal, and the SLA reports built on it. The fix isn't stricter rules. It's knowing which ticket actually matters before a person reads it.
**Pillar:** Practitioner Pain · **Status:** fresh

### 16. Not the hotfix
**Hook:** Every AI demo ends with a pull request. The support lead I spoke to wanted the opposite.
**Reframe:** "I don't want anything on the hotfixes... I was more looking on the analysis." Trust is earned on diagnosis first. Auto-fix comes after the team believes the analysis.
**Pillar:** Contrarian Reframe · **Status:** fresh

---

## From a VP of Global Support at a revenue-management ISV (Sep 2026)

**Caution for this whole section:** he is a recognisable industry figure. Ask before quoting him verbatim. Never use his figures.

### 17. "What are you hiding?"
**Hook:** When a root-cause report is late, the customer hears one question. "What are you hiding?"
**Reframe:** An RCA isn't an engineering document. It's a trust document with a clock on it. Every day of investigation reads as evasion.
**Pillar:** Investigation Tax · **Status:** fresh
**Overlaps:** ideas index, "The RCA has a customer watching the clock."

### 18. Prevention is the RCA
**Hook:** "It's not the fact you solve the problem. It's what are you doing to prevent it from happening."
**Reframe:** Customers don't read an RCA for the fix. They read it for the promise. You can't promise prevention without knowing the real cause.
**Pillar:** Contrarian Reframe · **Status:** fresh

### 19. A case is still a case
**Hook:** A case handled by an AI agent is still a case your company handled.
**Reframe:** Deflection moves the work. It doesn't move the accountability. If the agent is wrong, the customer blames the vendor, not the bot.
**Pillar:** Contrarian Reframe · **Status:** used (2026-09-22, `linkedin/published/2026-09-22-cases-closed-is-outdated.md`, as the second line rather than the opener)

### 20. Start at step eight
**Hook:** The customer already did steps one to seven. Support makes them do it again.
**Reframe:** "We start at step eight, make sure they understood step eight, and do nine and ten." Context handoff is a customer experience problem, not an internal process one.
**Pillar:** Practitioner Pain · **Status:** used (2026-10-14, `linkedin/published/2026-10-14-three-problems-in-enterprise-support.md`, as a supporting line in point 3)

### 21. If we delight, they grow
**Hook:** "If we delight, they grow. If we don't, they go." The best one-line support strategy I've heard this year.
**Reframe:** Support isn't a cost line to shrink. It's where renewal is decided, one ticket at a time.
**Pillar:** Contrarian Reframe · **Status:** fresh

---

## From a B2B commerce platform for distributors (Jul–Aug 2026, live customer)

Related angles already in `ideas/_index.md`: "director with Claude", "config table is table stakes", "behaviours are different for different customers", "pick the wedge by volume". Don't duplicate those. These hooks are new lines.

### 22. Build AI into your product
**Hook:** Build AI into your product. Not into your internal tools.
**Reframe:** An internal triage agent competes for the same engineers as the roadmap. The champion made this argument to his own leadership: "we should channelize our energy towards what this organization is good at."
**Pillar:** Contrarian Reframe · **Status:** fresh

### 23. The team that would fix the root cause
**Hook:** Support investigation doesn't just cost hours. It costs the team that would have fixed the root cause.
**Reframe:** Free up the bandwidth and you can stand up a team that only works on root causes and design changes. The cost is the fixes that never happen.
**Pillar:** Investigation Tax · **Status:** fresh
**Overlaps:** ideas index, "the support doom loop."

### 24. From 15 to 2
**Hook:** A support engineering team of 15 now runs its escalated ticket flow with 2.
**Reframe:** The other 13 went back to product work. The win isn't cheaper support. It's engineers building again.
**Pillar:** Investigation Tax · **Status:** fresh
**Caution:** This is a BuildWright result, so it's a company-page or build-in-public post, not a personal pillar post (which never sells BuildWright).

---

## From an enterprise contract-management company (Apr 2026)

### 25. Green dashboard, unhappy customer
**Hook:** The SLA dashboard was green. The customer was unhappy enough to think about leaving.
**Reframe:** SLAs measure response, not resolution, and never sentiment. The renewal risk sits in the ticket history, not the dashboard.
**Pillar:** Practitioner Pain · **Status:** fresh
**Overlaps:** ideas index, "the dashboard gap."

---

## From founder experience and industry history

### 26. The server that called its vendor
**Hook:** In the 1990s, a broken server would call its vendor before the customer even noticed. Enterprise software never got that.
**Reframe:** Phone-home diagnostics worked because hardware failures look the same everywhere. Configured software never got it because every failure depends on one customer's setup, data and version. A system that can read that setup can finally do what the server did: find the problem before anyone files a ticket.
**Pillar:** Contrarian Reframe · **Format:** story · **Status:** fresh
**Note:** Used once as a supporting point inside the numbered three-problems post (2026-10-14, 704 impressions). Never as the opener. Lead with it this time.

---

## From an AI DevCon talk by Lamis Mukta, Anthropic Applied AI (Nov 2026)

Public talk on context engineering and memory. Named, credible source at an event: the same shape as the best post on record (the hospital story, 11,533 impressions).
- Source: `docs/market/2026-11-12-ai-devcon-context-engineering-lamis-mukta.md` (verbatim quotes)

### 27. The newest model doesn't know your organisation
**Hook:** Anthropic's applied AI team said it plainly at AI DevCon: the newest model doesn't know what it takes to succeed in your organisation.
**Reframe:** Lamis Mukta's point was that intelligence alone doesn't compound. Context does. In support, that context is how each customer is set up and what broke last time. A smarter model starts every ticket without it.
**Pillar:** Contrarian Reframe · **Format:** story (talk at an event) · **Status:** fresh
**Caution:** Quote only the verbatim lines in the source file. Tag Lamis Mukta.

### 28. Better the second time
**Hook:** An AI agent should be better at a task the second time it does it. Most aren't.
**Reframe:** Anthropic reports agents with good memory get more accurate and cheaper on repeat tasks, because they've noted what went wrong. Support is the most repetitive investigation work there is, and most tools forget every ticket.
**Pillar:** Investigation Tax · **Format:** bold claim · **Status:** fresh
**Pairs with:** BuildWright's own measurement (relevant material roughly tripled on the next similar case), already used in fix-the-system-not-the-code.

### 29. Who's allowed to change what the AI knows?
**Hook:** One wrong lesson, written to the memory every agent reads, and every agent is wrong.
**Reframe:** Anthropic's production rules for agent memory: version every change, record which session produced it, and keep organisation-wide knowledge read-only. In support, that's the difference between learning from one customer's ticket and teaching that customer's quirk to everyone.
**Pillar:** Contrarian Reframe · **Format:** bold claim · **Status:** fresh
**Audience note:** engineering leaders evaluating AI; good for Pochadri's channel too.

---

## Use these first (ranked 2026-11-12 on performance data)

Stories are the only format that has broken past ~1,900 impressions (see `gtm/content/linkedin/_index.md`). Pick from the story-shaped hooks first, then the bold claims.

**Stories**
0. **#27 The newest model doesn't know your organisation.** Timely, named source at an event, the format of the best post on record. Use this week.
1. **#12 The demo they didn't like.** An origin story told in order: the demo, the VP's redirect, what changed.
2. **#26 The server that called its vendor.** Industry history with a clear before and after.
3. **#3 An afternoon and nine weeks.** A single ticket's journey from fix to customer.
4. **#11 The person who apologises.** A frontline engineer owning an apology without the evidence.
5. **#10 The deal we lost.** Honest, unflattering, and the lesson is the ICP.

**Bold claims (second choice)**
6. **#1 Twenty out of a hundred**, with #2 as the reframe.
7. **#7 "It still relies on us to construct the prompt."**
8. **#17 "What are you hiding?"**

**Close every one of them on a question the reader can answer from their own work**, with nothing after it. For example, after #3: "What's the longest a fix of yours sat waiting for a release?"
