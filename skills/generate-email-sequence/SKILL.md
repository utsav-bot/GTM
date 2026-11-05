# Skill: Generate Email Sequence

**Description:** Creates targeted outreach and nurture email sequences grounded in BuildWright's product thesis and customer evidence.

**Persuasion Framework:** `skills/frameworks/cialdini-influence.md` — each email in the sequence maps to a primary Cialdini principle. Read before drafting.

**Source Docs:**
- `docs/product/product_hypothesis.md` — core thesis and supporting evidence
- `docs/product/01_unspoken_insights.md` — angles for pattern interrupts and reframes
- `docs/customer/` — customer pain points, language, and validated outcomes
- `docs/forums/reddit_forum_threads.md` — practitioner language for authentic tone

**Template:** `templates/email-sequence-template.md`
**Output Directory:** `gtm/campaigns/`

---

## Intake Questions

Before generating, ask the user:

1. **Sequence type:** Cold outreach, inbound follow-up, nurture, event follow-up, or re-engagement?
2. **Target persona:** VP Engineering, Head of Support, Support Engineer, or CTO?
3. **Trigger event:** What puts someone into this sequence? (Downloaded content, attended event, matched ICP criteria, etc.)
4. **Desired outcome:** Meeting booked, demo scheduled, content consumed, or pilot conversation?
5. **Number of emails:** 3-7 (default: 5)
6. **Cadence:** Days between emails (default: 3-3-4-5-7)

---

## Document Structure

Follow the template at `templates/email-sequence-template.md`. Mandatory sections per email:

1. **Subject line** — under 50 chars, curiosity-driven
2. **Preview text** — 40-90 chars complementing the subject
3. **Body** — structured with opener, insight/evidence, bridge, and CTA
4. **Single CTA** — one ask per email, escalating commitment across the sequence

Sequence arc — each email maps to a primary Cialdini principle. Read `skills/frameworks/cialdini-influence.md` before drafting.

- Email 1: **Authority + Reciprocity + Commitment** — one sentence of practitioner authority. Then give a useful insight about their world (reciprocity — they benefit from reading this regardless of whether they reply). Close with a problem-confirmation question ("Does this match what you see?") — not a meeting ask. That question is a commitment device: when they say yes, they've declared the problem real.
- Email 2: **Social Proof + Consistency** — proof from a peer company that matches their vertical and scale. Reference their confirmed problem from Email 1 if they replied ("You mentioned this resonates..."). If no reply, the proof point should be vertical-matched and specific. Default: "We're piloting this with a Fortune 500 fintech at 3,600 tickets/month. Patterns are consistent across similar orgs."
- Email 3: **Scarcity + Commitment (meeting ask)** — challenge an assumption (reframe). Introduce the meeting ask now — they've had two touches, the commitment ladder has rungs under this ask. If the cohort timing is real: add scarcity ("Closing our Q2 design partner cohort end of June — one slot in your vertical"). Never manufacture urgency that doesn't exist.
- Email 4: **Reciprocity (pure value)** — give something with no ask. A relevant piece of research, a blog post, a framework. No CTA beyond "useful if you're thinking through this." Not every email needs to push for a meeting.
- Final: **Unity + Reciprocity (breakup)** — respectful close. Frame as peer-to-peer: "We're building this with people who see the problem. If that's ever you, here if timing is right." Leave a value item (one-pager, link to post). No guilt. No pressure. The door stays open.

---

## Writing Standards

### Voice & Tone
- **Practitioner authority before peer-to-peer.** Email 1 must establish in one sentence why Srikanth has standing to say what he's about to say. "Before starting BuildWright, I ran engineering at enterprise SaaS and watched this pattern from the inside." This is not a credential list — it's one sentence that shifts the reader's model of who they're talking to.
- **Peer-to-peer after that.** The rest writes as a practitioner who understands their world, not a vendor with a quota.
- **Specific over generic.** "Your support team spends 70% of time searching across 6 tools" beats "improve your support efficiency."
- **Concise.** Every email body under 150 words. Respect their inbox.
- **Social proof must match the prospect's profile.** The default proof point is: "Piloting with a Fortune 500 fintech, 3,600 tickets/month — patterns are consistent across similar orgs." If the prospect is HR SaaS, use HR SaaS framing. If fintech, use fintech. Never drop generic "enterprise customers love us" language.
- **First-touch CTA is a question, not a meeting ask.** "Does this match what you see?" before "Worth 20 min?" The question invites confirmation of the problem. The meeting ask comes after that confirmation.

### BuildWright-Specific Angles

Use these as email themes — each one can anchor an email. Primary Cialdini principle noted for each:

| Angle | Source | Primary Principle | Example Subject Line |
|-------|--------|------------------|---------------------|
| 70/30 investigation split | `product_hypothesis.md` H1 | Reciprocity (give the data, they can use it) | "What if your team's real bottleneck isn't fixing bugs?" |
| Tool fragmentation (6+ tools) | `product_hypothesis.md` H2 | Social Proof (everyone in this space has this problem) | "I counted 6 tools in one investigation. Sound familiar?" |
| Investigation is invisible | `01_unspoken_insights.md` #1 | Authority (research-backed framing) | "The $7B problem that's not on any P&L" |
| Tribal knowledge = retention risk | `01_unspoken_insights.md` #2 | Scarcity (knowledge walking out the door) | "What happens when your senior engineer leaves?" |
| AI misdirection fear | `01_unspoken_insights.md` #3 | Commitment (confirm fear before proposing solution) | "The real risk isn't AI failing — it's AI being confidently wrong" |
| Competing with the senior eng | `01_unspoken_insights.md` #4 | Unity (we're solving this together) | "Your best investigator shouldn't be a person" |
| TTRCH as a metric | `product_strategy_deck.md` | Authority + Reciprocity (give them a metric they can actually measure) | "Do you measure time-to-root-cause?" |

### Persona-Specific Tuning

| Persona | Pain Language | CTA Style |
|---------|--------------|-----------|
| VP Engineering | Headcount, SLA compliance, NRR | "Worth a 20-min conversation?" |
| Head of Support | Escalation rates, team burnout, knowledge loss | "Can I show you what we're seeing?" |
| Support Engineer | Tab overload, context switching, repeat investigations | "Here's a 3-min demo" |
| CTO | Platform risk, build vs buy, competitive pressure | "Can I share what [peer companies] are doing?" |

### What to Avoid
- "Just checking in" or "circling back" — banned phrases
- Mentioning BuildWright more than once per email
- Multiple CTAs in one email
- Generic benefit language without evidence
- Overselling outcomes not yet validated (check `04_weakest_links.md`)
- "As a leader in..." or "We're excited to..." — corporate filler

---

## Source Document Instructions

| Source | What to Extract |
|--------|----------------|
| `docs/product/product_hypothesis.md` | 70/30 split, tool fragmentation, TAM data for credibility |
| `docs/product/01_unspoken_insights.md` | Five unspoken truths — one per email as angle |
| `docs/customer/` (call reviews) | Real customer language, validated pain points, specific examples |
| `docs/forums/reddit_forum_threads.md` | Practitioner language, specific pain phrases to echo |
| `docs/product/04_weakest_links.md` | Guardrails — don't promise what's not validated |

---

## Output Conventions

- **Filename:** `YYYY-MM-DD-[sequence-type]-[persona].md` (e.g., `2026-03-20-cold-outreach-vp-engineering.md`)
- **Directory:** `gtm/campaigns/`
- **Format:** Markdown
- **Length:** 5 emails default, each body under 150 words

---

## Generation Workflow

1. Ask intake questions (or use provided answers)
2. Read relevant source documents from `docs/`
3. Read the template at `templates/email-sequence-template.md`
4. Select angles from the angles table above (one per email, no repeats)
5. Draft each email following template structure
6. Verify persona-appropriate language and CTA escalation
7. Cross-check claims against source documents
8. Run the writing rules checklist from the template
9. Save to `gtm/campaigns/YYYY-MM-DD-[sequence-type]-[persona].md`
