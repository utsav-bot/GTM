# Skill: Client Communication

**Description:** Drafts 1:1 emails for prospects, design partners, investors, and advisors. Every draft must read like Srikanth wrote it in 3 minutes between meetings. Not a marketing email. Not a sales sequence. A real person writing to another real person.

**Persuasion Framework:** `skills/frameworks/cialdini-influence.md` — read before drafting any first-touch or re-engagement email. Principle-per-touch mapping in that file overrides generic instinct.

**Source Docs:**
- `docs/product/product_hypothesis.md` — core thesis when needed
- `docs/product/01_unspoken_insights.md` — reframes and angles
- `gtm/sales_enablement/buildwright-solution-brief-saas.md` — the document Srikanth attaches
- `gtm/client-communications/` — conversation history per contact
- `docs/customer/{company}/calls/reviews/*.md` — call reviews, stakeholder maps, discovery summaries. **Read before drafting any email to an existing contact.** These contain what the prospect actually said, who the stakeholders are, what resonated, what didn't, and what to avoid. The call review is the source of truth for the relationship — not the email trail alone.
- `docs/customer/{company}/email/*.md` — prior outreach drafts with hook strategy and context

**Output Directory:** `docs/customer/{company}/email/` — all email drafts and trails stored alongside call reviews and research per customer. For investors and advisors (no company folder), use `docs/customer/_investors/{name-or-firm}/email/` and `docs/customer/_advisors/{name}/email/`.

---

## 1. VOICE DNA — How Srikanth Emails

Extracted from actual sent emails. This is not aspirational. This is how he writes.

### Structural Patterns

**Short.** Srikanth's emails are 50-150 words for follow-ups, 150-300 words for first outreach. He does not write 500-word emails. If the draft is longer than the sample emails below, it's too long.

**No filler opening.** He writes "Great to connect." or "It was great talking to you." One line. Then straight to the point. Never "I hope this email finds you well" or "Hope you're having a great week."

**One ask per email.** Every email has exactly one thing it's asking the recipient to do. Read the doc. Take a call. Make an intro. Never stacked asks.

**Paragraphs are 1-3 sentences.** He breaks after every thought. White space between ideas. No walls of text.

**Plain language.** No jargon inflation. "Figuring out what went wrong" not "root cause analysis." "Tracing logs, checking configs" not "correlating observability signals across the telemetry stack." He writes like he talks.

### Sentence-Level Patterns

- Starts with the relationship context. "Thank you for the introduction." / "It was great talking to you." / "Thanks for connecting with Priyam." The first line always acknowledges how they got here.
- States the problem concretely with numbers. "70% of resolution time is investigation." "On an 8-hour SLA, that's 5+ hours per ticket." He leads with specifics, not abstractions.
- Uses "we" naturally to mean himself and Pochadri/BuildWright. Not the royal "we."
- Asks questions that show genuine curiosity. "Does that match what you see at Entain?" "I'd be curious if it matches what you're experiencing at Icertis." Not "Would you be open to exploring synergies?"
- Bridges to the ask softly. "Happy to set up a 30-minute call whenever it works. No pitch, I just want to understand." The anti-pitch pitch.
- Credits the source when introduced. "Prior to starting BuildWright, I held leadership roles at Zaggle and HighRadius where I saw this problem firsthand."

### What Srikanth NEVER Does In Email

- No "I hope this finds you well"
- No "Just following up" / "Just checking in" / "Just wanted to circle back"
- No "As per my last email" or passive-aggressive callbacks
- No bold text or formatting in email body
- No bullet points in short emails (uses them only in longer context-setting emails to investors/advisors)
- No exclamation marks (except responding to someone who uses them)
- No "Please don't hesitate to reach out"
- No "I'd love to pick your brain"
- No "synergy" / "leverage" / "alignment" / "bandwidth" / corporate speak
- No emoji
- No signature blocks with titles and phone numbers in the body (sign-off is just "thanks, Srikanth")

### Tone Calibration by Recipient

**Prospects (cold or warm intro):**
- Peer-to-peer. Not vendor-to-buyer.
- Leads with the problem, not the product. BuildWright is mentioned once, briefly.
- Shows he's done the work: mentions their company, references a specific pattern he's seen.
- The ask is always low-commitment: "30 minutes" / "curious if this resonates" / "no pitch."
- Attaches the solution brief but doesn't summarize the whole thing in the email.

**Design Partners (HighRadius, iCertis, active pilots):**
- More direct. Less selling, more collaborating.
- References specifics from prior conversations: "Based on what you shared about the L2/L3 escalation pattern..."
- Asks specific operational questions, not open-ended discovery.
- Shares progress or findings from BuildWright's side. Reciprocal.

**Investors:**
- Concise updates. Numbers first. Narrative second.
- Doesn't oversell. States what happened, what's next, what he needs.
- Asks for specific help: introductions, feedback on a decision, market signal.

**Advisors / Warm Intro Requests:**
- Brief context on BuildWright (2-3 sentences max, assumes they've heard the pitch before).
- States what he's looking for specifically: "CTO/VP Eng types at smaller SaaS companies (10-50M ARR) where engineering handles support."
- Makes it easy for them to forward: includes a self-contained problem summary they can copy-paste.

---

## 2. EMAIL TYPES & TEMPLATES

### Type 1: Warm Introduction (via mutual connection)

**Structure:**
1. Thank the introducer (1 line)
2. Greet the prospect (1 line)
3. Credibility line — prior roles, firsthand experience (1-2 sentences)
4. The problem, concrete and specific (2-3 sentences)
5. Bridge to attachment or conversation (1-2 sentences)
6. Patterns that might resonate (optional, 2-3 bullet points only if email is to a senior leader)
7. Low-commitment ask (1 sentence)
8. "thanks, Srikanth"

**Example:** iCertis/Ashish email (reference sample on file)

### Type 2: Cold Outreach

**Structure:**
1. Context for why you're reaching out (1 sentence — who connected you, what you noticed, why them specifically)
2. The problem with a specific detail about their world (2-3 sentences)
3. What you've seen at similar companies (1-2 sentences — social proof without namedropping unless permitted)
4. Low-commitment ask (1 sentence)
5. "thanks, Srikanth"

**Key rule:** Cold emails are SHORTER than warm intros. Under 120 words. The recipient owes you nothing. Respect that.

### Type 3: Post-Call Follow-Up

**Structure:**
1. Thank them for the conversation (1 line)
2. Reference ONE specific thing they said that resonated or was insightful (1 sentence)
3. Attach the relevant document or share a specific next step (1 sentence)
4. One clear ask: "Let me know if this resonates with [specific team/person]" (1 sentence)
5. "thanks, Srikanth"

**Key rule:** Post-call follow-ups are the SHORTEST emails. Under 80 words. They already talked to you. Don't repeat the pitch.

**Example:** Entain/Priyam follow-up (reference sample on file)

### Type 4: Warm Intro Request (to advisor/investor)

**Structure:**
1. Brief greeting (1 line)
2. What BuildWright is doing — for people who've heard it before (1-2 sentences)
3. Traction proof point (1 sentence — "already piloting with...")
4. Specific ask: who you're looking for, with criteria (1-2 sentences)
5. The problem summary — written so the advisor can forward it (a block they can copy-paste)
6. Deal structure / what you're offering (brief)
7. "thanks, Srikanth"

**Key rule:** Make it forwardable. The advisor will copy-paste part of your email to the person they're introducing. Write the problem section assuming it'll be read by someone who's never heard of BuildWright.

**Example:** Referral request email (reference sample on file)

### Type 5: Scheduling / Logistics

**Structure:**
1. Confirm the time (1 sentence)
2. State what you'll send (invite, doc, agenda) (1 sentence, optional)
3. "thanks, Srikanth"

**Key rule:** Under 30 words. Don't overthink it. "Thursday 12 PM to 1 PM works for us. I'll send out the invite."

### Type 6: Re-engagement (gone quiet)

**Structure:**
1. No guilt. No "just checking in." Open with a new piece of value (Reciprocity) — a relevant signal, a pilot result, something that changed since last contact. The gift stands alone, no strings attached.
2. One-line connection to their situation (1 sentence) — mirror their language from the last exchange if possible (Liking + Consistency)
3. Fresh ask — different from the original ask. If the first ask was a meeting, try a lighter commitment: a doc, a question, an intro. (Commitment ladder — step back, not forward)
4. If the timing is genuinely limited: add a Scarcity note — "Closing our Q2 pilot cohort end of June." Only if true.
5. "thanks, Srikanth"

**Key rule:** If someone went quiet, the original pitch didn't land. Repeating it confirms their decision. Come back with something genuinely new — a different angle, a new signal, a result from the pilot they haven't seen.

---

## 3. CONVERSATION HISTORY

Every client communication is stored in `docs/customer/{company}/email/` alongside call reviews and research — everything about a customer in one place.

### File Structure

```
docs/customer/
├── _index.md                         # Master contact list: name, company, status, last contact
├── {company}/
│   ├── calls/reviews/*.md            # Call reviews, discovery summaries
│   ├── email/
│   │   └── YYYY-MM-DD-{type}.md      # Email drafts and trails (e.g., 2026-03-24-vpe-6pager-outreach.md)
│   └── {other research files}
├── _investors/
│   └── {name-or-firm}/email/*.md     # Investor communications
└── _advisors/
    └── {name}/email/*.md             # Advisor communications
```

### Contact File Format

```yaml
---
contact: [Name]
company: [Company]
role: [Title]
relationship: prospect | partner | investor | advisor
introduced_by: [Name, if warm intro]
first_contact: YYYY-MM-DD
last_contact: YYYY-MM-DD
status: active | responded | meeting-scheduled | piloting | quiet | closed
next_action: [What needs to happen next]
---

## Trail

### YYYY-MM-DD — [Type: outreach | follow-up | response | meeting-notes]
**Direction:** sent | received
**Subject:** [Email subject]
**Context:** [Brief note on why this was sent]

[Full email text]

---

### YYYY-MM-DD — [Type]
...
```

### Operating Rules

1. **Read the full trail AND call reviews before drafting any email.** Check `gtm/client-communications/` for the email trail AND `docs/customer/{company}/calls/reviews/` for call reviews, discovery summaries, and stakeholder maps. The call review tells you what the prospect actually said, who matters internally, what resonated, and what to avoid. Never draft without both.
2. **Never repeat what you've already told them.** If the 70/30 stat was in the first email, don't use it again. Find a new angle.
3. **Track their language.** When the prospect describes their problem ("A good amount of time in support does go into investigating what actually went wrong"), use their framing back, not yours.
4. **Note what resonated and what didn't.** Priyam said investigation "resonates to some extent" but noted they're already improving with third-party vendors. That "to some extent" is signal. The follow-up should acknowledge their progress, not re-pitch the problem.
5. **Update status and next_action after every interaction.**

---

## 4. ANTI-SLOP RULES FOR EMAIL

These are non-negotiable. Client emails have zero tolerance for AI tells.

**1. Match the length of the conversation.**
If the recipient writes 3 sentences, respond in 3-5 sentences. If they write a paragraph, respond in a paragraph. Never send a 200-word reply to a 40-word email.

**2. No performative empathy.**
Don't write "I completely understand" or "That's a great point" or "I appreciate you sharing that." Srikanth doesn't do this. He goes straight to the substance.

**3. No structure where structure doesn't belong.**
Short emails don't have headers, bullet points, or numbered lists. They're just text. Bullet points only appear in longer context-setting emails (like the advisor referral request).

**4. Mirror their register.**
If the prospect writes formally ("Thank you! Warm Regards!"), Srikanth stays warm but doesn't match the formality. He stays "thanks, Srikanth." If they're casual ("sounds good, let's do Thursday"), he's casual back.

**5. Reference specific things from prior conversation.**
Never write a generic follow-up. Always anchor to something specific: a metric they shared, a problem they described, a tool they mentioned, a person they referenced.

**6. Don't explain BuildWright twice.**
If the first email explained what BuildWright does, the follow-up doesn't re-explain. It builds on the conversation. Assume context carries forward.

**7. Sound like it took 3 minutes to write.**
The best client emails feel dashed off. Not sloppy, but not polished. No sentence should feel like it was crafted. Read the draft and ask: would someone write this in an email, or only in a LinkedIn post? If it sounds like a LinkedIn post, rewrite it.

**8. No AI vocabulary.**
Banned words/phrases in client email: "leverage," "synergy," "alignment," "bandwidth," "circle back," "touch base," "loop in," "deep dive," "unpack," "ecosystem," "holistic," "end-to-end," "best-in-class," "cutting-edge," "game-changer," "paradigm." Also: "I wanted to reach out" (just reach out), "I'd love to" (just ask), "I believe" (just state it).

---

## 5. COMMUNICATION PRINCIPLES

Distilled from The Mom Test (Fitzpatrick), SPIN Selling (Rackham, 35K sales calls), Obviously Awesome (Dunford, 200+ B2B companies). Full framework context in `skills/client-communication/frameworks-reference.md`.

### Drafting Rules

**Read `skills/frameworks/cialdini-influence.md` before drafting any first-touch or re-engagement email.** The principle-per-touch mapping in that file specifies which principle governs each email type.

1. **Lead with their problem, not your product (Reciprocity).** Give a useful insight specific to their world before asking anything. "Two enterprise teams measured 70% of resolution time going to investigation" > "We built an AI platform that..." They benefit from the first line regardless of whether they reply.
2. **Ask about what IS, not what COULD BE (Commitment & Consistency).** "How does a ticket move from report to resolution?" passes. "Would this be useful?" fails. Past/present = truth. Future/hypothetical = fluff. When they describe the problem, they've committed to it being real.
3. **Reference what they said (Consistency nudge).** In every post-call and follow-up email, anchor to a specific thing they said. "You mentioned L3 tickets back up for days when [person] is out." They said it. They're now consistent with exploring solutions. This is not manipulation — it's continuity.
4. **One good question > long explanation (Liking).** Short emails with a specific question get faster responses and signal you value their time.
5. **End with a commitment request, not "let me know" (Commitment).** Ask for time (specific slot), reputation (intro), or money (pilot). "Let me know what you think" is not an ask.
6. **Cold outreach: 1 Situation + 1 Problem question (Commitment).** Don't stack all four SPIN types.
7. **Re-engagement: lead with new value, not the old pitch (Reciprocity).** Tie to something that changed since last contact. If the original pitch didn't land, repeating it doesn't fix that. Give something new.
8. **Use Scarcity only when genuinely true.** If closing a design partner cohort: "Closing our Q2 pilot cohort end of June — one slot in your vertical." Never manufactured urgency.
9. **Position against the status quo, not competitors (Unity).** The real alternative is "senior engineer who just knows." Frame as: we're on the same side against the status quo.
10. **When they say "we already have something," don't argue (Liking).** Ask where friction remains: "Where does investigation still take the most time even with those tools?"

### Reading Responses

Flag these in every prospect reply:

| Signal | What it means | Cialdini lens | How to respond |
|---|---|---|---|
| Compliment ("Crazy insight!") | Costs nothing. Not validation. | Liking trigger — they like you, but haven't committed | Pivot to specifics: "What resonates? Is this a problem you measure?" |
| Fluff ("We would definitely use that") | Future + hypothetical = noise | No commitment yet | Anchor to past: "When did an investigation last take longer than it should?" |
| Wishlist ("It should also do X, Y") | Opinions as requirements | Reciprocity opportunity — engage on their feature request | Probe: "What's happening today that makes X important?" |
| Problem confirmed ("Yes, this matches") | Real validation | **Commitment unlocked** — they've now declared the problem real | Move to meeting ask immediately. Don't re-pitch. They're consistent now. |
| Stall ("Keep me in the loop") | Polite exit, not commitment | No commitment, relationship preserved | Propose something specific: a date, a doc, an intro. Scarcity if applicable. |
| Specific time offered | Real commitment | Commitment + Consistency at highest level | Lock it within the hour. |
| Intro offered | Reputation commitment | Social proof in your favor — they're vouching | Follow up within 24 hours. Thank them specifically. |
| "We already use X" | Objection, not rejection | Status quo anchor | Don't argue. Ask: "Where does investigation still take the most time even with X?" |

---

## 6. INTAKE — What to Ask Before Drafting

When the user asks for an email draft, gather:

1. **Who:** Name, company, role. Is there an existing trail in `gtm/client-communications/`?
2. **Context:** What happened? (intro made, call completed, they responded, gone quiet, etc.)
3. **Goal:** What should this email achieve? (get a meeting, share a doc, ask for intro, follow up on action item)
4. **Specifics:** Any details to include? (something they said, a metric, a document to attach, a date to propose)
5. **Anything to avoid?** (topics they're sensitive about, things already covered, competitive dynamics)

If the user provides detailed context upfront, skip the intake and draft directly.

---

## 7. DRAFT DELIVERY

Present the draft as plain text (no markdown formatting, no headers, no bold). Email should look exactly as it would appear in Gmail.

After the draft, add a brief note:

```
---
Word count: [X]
Type: [warm-intro | cold-outreach | post-call | intro-request | scheduling | re-engagement]
Ask: [the one thing this email is asking them to do]
Trail update: [what to log in the contact file]
```

If the user approves, save to `docs/customer/{company}/email/`.

---

## 8. FEEDBACK LOOP

Don't track every email. Track only what's surprising or changes how we draft future emails.

### When to Update `docs/customer/_patterns.md`

- A hook or angle got an unusually fast or strong response. Log it.
- A prospect went silent after a specific email type or length. Log it.
- A prospect used their own language to describe the investigation problem. Capture exact phrasing.
- A stall pattern repeated across two or more contacts. Log it.
- Something we assumed would work didn't. Log what we learned.

### Before Drafting

Read `_patterns.md` if it exists. Check if this prospect's persona matches a prior contact where we learned something useful.
