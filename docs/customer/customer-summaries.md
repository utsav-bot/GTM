# Customer and Prospect Summaries

Status as of 2026-11-12. One summary per account. Call transcripts, email trails, commercial terms and pricing are kept in the internal repo and are not included here.

Confidential. Shared under NDA. Do not contact anyone named here without checking with Srikanth first.

---

## At a glance

| Company | What they sell | Stage | Main contact (role) |
|---|---|---|---|
| Unilog | B2B e-commerce portals for distributors | Customer, pilot live | CPTO; Director, Professional Services |
| BrassRing | Applicant tracking and onboarding software for enterprises | Discovery and demo done, trial being discussed | VP Product Engineering |
| HighRadius | Order-to-cash and treasury software for F500 finance teams | Design partner, two pilot tracks, both stalled | VP Engineering (R2R); VP Customer Operations (Collections) |
| Model N | Revenue management software for life sciences and high tech | Inbound prospect, gone quiet | VP Global Customer Support, Life Sciences |
| Maxima | AI-native accounting automation | Closed-lost (Oct 2026) | Deployment team |
| Vistex | SAP solutions and implementation for F500 | Warm, walkthrough requested (June) | Delivery Head |
| iCertis | Contract lifecycle management | Discovery done, quiet | Support leader |
| Entain | Sports betting and gaming | Discovery, lukewarm | Senior PM, Colleague Experience |
| Track Hospitality | Hospitality software | Outreach drafted | CEO |
| Chargebee | Subscription billing | Warm intro pending | Engineering Head |
| Darwinbox, Keka, greytHR, Zenoti, Mindbody, Kibo | HR, wellness and commerce SaaS | Founder or exec outreach sent, no reply | Founders, CEOs, product leads |
| Conga, HiBob, Ironclad, Recurly, ServiceTitan, Waystar | Enterprise SaaS | LinkedIn outreach to support leaders (June) | Support directors and engineers |

---

## Unilog — customer

**Company.** B2B e-commerce portals for distributors in HVAC and construction. The same product runs as about 70 separate codebases, one per customer, each with its own database. The same symptom can have a different cause at every customer.

**Why they fit.** This is the clearest example of the ICP: configured software sold to enterprises, where every issue depends on that customer's setup. About 350 cases a month need a developer, at roughly 4 hours of investigation each, handled by an 11-person L2/L3 team. Engineers get pulled off product work to investigate.

**How the deal happened.**
- The CPTO is a former direct report of Srikanth's. That relationship opened the door.
- The live demo answered their capability questions on the spot, and they agreed to a scoped pilot in the same meeting (30 July).
- The Director of Professional Services became the champion. He owned the scope and the success metrics and made the internal case to his leadership. He left cost savings out and led with customer experience, capacity, faster onboarding and keeping knowledge in the system.
- He had already built his own internal triage agent. Srikanth didn't attack the build. He argued that Unilog's engineering should go into its own product, not internal tools, and the champion made that argument himself.
- From first meeting to go-ahead took about 45 days.

**The pilot.**
- Runs inside Unilog's own Google Cloud environment, read-only.
- Sources: Cloudflare, load-balancer and application logs, Site24x7, GCP health, the Oracle database, ticket metadata and GitLab.
- Scope: production cases (bugs, defects, configuration, questions) across all of Unilog's customers.
- BuildWright posts one diagnosis per ticket in Jira: root cause, evidence, next step and a confidence score.
- Success gate: 70% of diagnoses rated "correct or materially helpful" by Unilog's own L2/L3 leads.

**Results so far.** About 40% of diagnoses were accepted in the first four weeks. The pilot crossed the 70% gate on 2026-10-08, across a few hundred tickets. There is no investigation-time baseline yet, so don't claim time saved. Unilog is already asking for code fixes (pull requests). BuildWright is holding off until diagnosis accuracy is solid.

**Naming.** Unilog can't be named publicly yet. Use "a B2B commerce platform for distributors" in external material until naming rights are confirmed.

---

## BrassRing — trial being discussed

**Company.** Applicant tracking (recruiter and candidate facing) and onboarding software for large enterprises. A legacy product: 50+ repositories, Java, SOAP, multi-tenant databases. Owned by Signal Labs since July 2026. Engineering is run by an outsourced engineering firm.

**How it started.** Srikanth met the VP Product Engineering and the Signal Labs CEO in person at a Signal Labs event on 29 October. The VP asked for a pilot discussion and brought five of his engineers to the call on 6 November.

**How support runs.** Clients raise tickets in Microsoft Dynamics. The Global Support Center handles L1, mostly configuration and how-to questions. Escalations go to an engineering queue, and code fixes become Azure Boards tickets. Four-week sprints, then about five weeks of QA and staging soak before a fix reaches production.

**Numbers (rough, period not stated).** About 336 tickets reached support, about 100 went to engineering, and about 20 needed a code fix. So roughly 80% of what engineering sees is not a code fix.

**The pain, in their words.** About 250 configuration settings combined with user privileges. Every ticket means pulling the user, their privileges and their settings from the database. Knowledge is split across engineers. A second pain is regressions: a fix in one place breaks another because of settings combinations they can't test exhaustively.

**AI today.** Engineers use Claude Code connected to Azure Boards. It sees code and schema only, with no production data and no customer configuration context. They validate every step by hand. That gap is the BuildWright wedge, and they described it themselves.

**Their questions.** Production database access, PII handling, hosting (they want it inside their own infrastructure), how accuracy and hallucinations are shown, and whether the user is support (who can't validate an engineering diagnosis) or engineering.

**Status.** The VP asked for the recording and for documentation, and asked how they can try it. Options offered: a sandbox, or a deployment inside their Azure. Next: a follow-up with trial options and a security note, scoped to engineering escalations for one or two of their customers. Still unknown: hours per escalated ticket, team sizes, and whether the VP or Signal Labs approves a pilot.

---

## HighRadius — design partner

**Company.** Order-to-cash, treasury and AP software for F500 finance teams. 300+ engineers and about 3,000 tickets a month.

**How it started.** Srikanth worked at HighRadius. The first meeting (Feb 2026) was a demo of a different product idea, aimed at PMs writing requirements. The VP Engineering redirected it: "I do see one opportunity... we tend to get a lot of customer support tickets." That redirect is where BuildWright's support focus came from.

**What we learned.**
- The Treasury/R2R support team confirmed that analysis takes roughly 70% of effort and the fix 30%.
- The bottlenecks are fragmented tenant and environment lookup, infra logs behind a separate ticketing queue, priority inflation, and few written playbooks. Most knowledge passes person to person.
- Phase 1 has to be analysis first, not auto-fix.
- The VP Engineering said support salaries are a small line for them and that they don't want to cut headcount. The pitch has to be about revenue and customer success, not support cost.

**HighAQ.** In July 2026 HighRadius launched HighAQ, a new support model built for its AI agents. It has a 7-category taxonomy, client-side triage, reclassification accuracy targets and quarterly noise root-cause reports. It is process, not automation. The BuildWright pitch is to sit underneath it: "HighAQ made public promises. BuildWright is how those promises get kept." Customers must name which of 190+ AI agents caused an issue, and that is the sharpest wedge.

**Status.** There are two pilot tracks, R2R (VP Engineering) and Collections (VP Customer Operations, with the Sr. Director of Engineering for Collections). A demo was delivered for Collections. The Sr. Director owes a pilot scope and has been silent since mid-August, even after the VP pushed him once. Next move: send a first-cut scope for him to edit rather than asking him to write one.

---

## Model N — inbound prospect

**Company.** Revenue management software for life sciences and high tech. Owned by Vista Equity.

**Contact.** VP Global Customer Support, Life Sciences. He has 40+ years in support, is a KCS pioneer, and built phone-home diagnostics at SGI in the 1990s. He isn't a sceptic to win over. He's looking for a modern version of something he built himself. He dislikes the word "vendor" and wants to be first inside Model N and across Vista.

**What he wants.** Not deflection. He wants freed engineer capacity so his team can sell and deliver its premium support tiers. Under Vista he can't add headcount. His FY27 line: "If we delight, they grow. If we don't, they go." His specific pain is root-cause reports to customers: about two weeks today, against a target of one day internal and three days external.

**Incumbent.** Forethought is signed and being implemented by his support operations team. He has said "I don't think they can do everything." Don't raise Forethought. Let him.

**What worked.** A capability-led reply got seven days of silence. A short scene from Srikanth's own CTO years, with one question he could answer in a line, got a same-day reply and a meeting.

**Status.** Two calls in early September went well, and a demo with his team was booked for 23 September. It was cancelled on the day. Four follow-up emails since mid-October have had no reply. His boss, the CCO, is the economic buyer. A medical issue limits his hours and travel until early 2027. Next move: a text or call, or a quiet check through the person who made the introduction, not another email.

**Rules.** Don't lead with cost, and never say "headcount reduction" (his phrase is "headcount alignment"). Keep his figures out of anything written. Treat him as a partner.

---

## Maxima — closed-lost

**Company.** AI-native accounting automation, an early-stage startup.

**What happened.** Exploration call 16 September with the deployment team, who handle every customer issue first. Their intake (Pylon to Asana) neither deflects nor diagnoses. Investigation is a manual judgement call. They see 100–200 tickets a month, about half of them actionable, and about 30% go to engineering. The deployment engineer proposed a sandbox POC himself, replaying a multi-day incident. A demo followed.

**Outcome.** On 26 October they declined. They found it hard to see the value at their volume, incidents are rare, and their in-house triage is improving.

**Lesson.** Low ticket volume and a young codebase make the investigation pain too small to buy for. That supports the ICP: legacy, multi-owner enterprise software.

---

## Vistex — warm prospect

**Company.** SAP solutions and implementation for F500 clients, $300M+ revenue.

**Why it matters.** Vistex runs support at a loss: senior billable staff work on support contracts that pay far less than their billable rate. Vistex would rather not own support after the warranty period ends. This opened a new ICP hypothesis: services and implementation firms, where support is negative-margin and not just a cost.

**Pilot idea.** Land during the warranty period, when Vistex is obliged to support and can't hand it back to the client.

**Status.** The Delivery Head wanted a product walkthrough (June 2026). It hasn't been scheduled.

---

## iCertis — discovery

**Company.** Contract lifecycle management for enterprises.

**What we learned.** iCertis runs a classic L0 to L3 funnel. The biggest pain is customer sentiment, not SLA: dashboards can look healthy while customers are unhappy, and that puts renewals at risk. Diagnosis and context-gathering take most of the effort and cost more at each escalation level. Leadership wants to scale support without adding headcount at the same rate.

**Status.** The warm-intro outreach (long, credibility-led email) has gone quiet since April.

---

## Entain — discovery, lukewarm

Senior PM, Colleague Experience. A short email with three questions got a same-day reply and an offer to walk through their ticket workflow. She agreed with the problem "to some extent". They already use third-party triage vendors and knowledge-base articles and feel they're improving. Lesson: acknowledge existing tools with PMs and look for the remaining gaps.

---

## Track Hospitality Software — outreach drafted

CEO outreach drafted for the HBS alumni channel (October 2026). Not sent yet.

---

## Chargebee — warm intro pending

The intro is coming from a former direct report of Srikanth's who used to work at Chargebee. The targets are the Engineering Head and the Operational Efficiency lead. The intro was requested in May 2026 and hasn't happened yet.

---

## Founder and exec outreach (April 2026), no reply

Darwinbox (co-founder and product head, personal contact, one follow-up sent), Keka (founder and CEO), greytHR (co-founder and CEO), Zenoti (founder and CEO), Mindbody (Sr. Director, Product and AI Tools), Kibo Commerce (VP Engineering, six-page outreach in March).

## Support-leader outreach (June 2026), LinkedIn

Conga (Director, Technical Support), ServiceTitan (Director, Global Support and Services), Waystar (Strategic Partner Support Manager), Ironclad (Senior Technical Support Engineer), HiBob (Customer Experience Engineer, replied, meeting asked), Recurly (Technical Support Supervisor, replied, meeting asked). None became a meeting.

---

## Patterns across accounts

- **Warm paths convert, cold ones don't.** Unilog, HighRadius, Model N and BrassRing all came through a relationship or a personal introduction. Cold LinkedIn and founder outreach has produced no meetings.
- **Scenes beat capability claims.** A situation the buyer recognises from their own chair gets replies. Feature arguments get silence.
- **Hand the scope to the operator.** Asking Unilog's champion "what's the bare minimum you need to evaluate in 90 days? You scope it" brought back the scope, the metrics and the buying process.
- **When a prospect admits a weakness in their own solution, ask about it.** Ask where it fails before saying it works.
- **Revenue, not cost.** Every senior buyer (HighRadius VP Engineering, the Model N VP, Unilog's champion) moved away from support-cost savings towards customer experience, retention and capacity.
- **Low volume and a young codebase means no deal** (Maxima). Legacy, multi-owner enterprise software is the ICP. The VP Engineering is the gate. In-person meetings and events beat cold outreach.
