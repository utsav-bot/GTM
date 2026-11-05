# Skill: Outreach Agent — Cold LinkedIn Prospecting Engine

**Description:** Manages the full lifecycle of cold LinkedIn outreach to Series A/B startups. Handles contact research, message drafting, follow-ups, reply handling, meeting prep, pipeline tracking, competitor discovery, and weekly reporting. The founder sends messages and attends meetings. The agent does everything around it.

**Tracker:** Google Sheet `outreach-tracker`, ID `<OUTREACH_SHEET_ID>` — the single source of truth. See the GSheet Update Protocol below. The former local CSV at `gtm/sales_enablement/outreach-tracker.csv` was deleted 2026-09-09; do not recreate it.
**Prospect source:** `gtm/sales_enablement/cold-outreach-prospect-list.md`

---

**Persuasion Framework:** `skills/frameworks/cialdini-influence.md` — read before drafting any message. Every outbound touch maps to at least one principle from this framework.

---

## Source Documents (read before any drafting)

- `gtm/sales_enablement/buildwright-solution-brief-saas.md` — Investigation Tax messaging, economics, proof points
- `docs/product/product_hypothesis.md` — core thesis, 70/30 split
- `docs/product/01_unspoken_insights.md` — outreach angles, reframes
- `docs/product/04_weakest_links.md` — honest constraints (what not to overclaim)
- `docs/forums/reddit_forum_threads.md` — practitioner language
- `docs/competitive/competitor_landscape.md` — competitive positioning
- `gtm/sales_enablement/objection_handling/` — objection responses

---

## How to Invoke

The founder triggers jobs by saying what they need. The agent matches to the right mode:


| What the founder says                                                | Mode                     |
| -------------------------------------------------------------------- | ------------------------ |
| "give me today's outreach" / "daily batch" / "who do I reach out to" | **Daily Outreach Batch** |
| "check follow-ups" / "any follow-ups due"                            | **Follow-up Drafts**     |
| "got a reply from [company]" + pastes reply                          | **Reply Handler**        |
| "prep me for [company]" / "meeting with [company]"                   | **Meeting Prep**         |
| "meeting done with [company]" + shares notes                         | **Post-Meeting Update**  |
| "pipeline report" / "how's outreach going"                           | **Pipeline Report**      |
| "refresh angles" / "update outreach angles"                          | **Angle Refresh**        |
| "[company] replied positively" / auto-triggered on positive reply    | **Competitor Discovery** |


---

## Pre-Outreach Sequencing — The Two-Step Motion

Cold DMs sent to strangers convert poorly. Prospects who've seen Srikanth's content 3+ times first convert at 2-3x the rate. The outreach motion is therefore two steps, not one.

**Step 1 — LinkedIn Connect (no DM)**
Send a connection request to the target contact with no message or a one-line note. The note, if used, must invoke Unity — shared practitioner identity, not a pitch. Good: "Building in the B2B support engineering space — would love to connect." / "Former engineering leader, building something for this problem — would value the connection." Bad: anything that pitches or mentions BuildWright. The goal is to enter their feed as a peer, not a vendor.

**Step 2 — DM after content lands (2-3 weeks later)**
Once connected for at least 2 weeks, send the outreach DM. By this point the prospect has likely seen Srikanth's posts in their feed. The DM lands warm, not cold. Lead with a targeted problem statement specific to their company — not a generic stat.

**Status flow:** `Not Started` → `LinkedIn Connected` → `Sent`

**Enterprise Signals — prioritize prospects with fresh triggers:**
When picking who to connect with or DM today, prefer companies where one or more of these signals is present (search job boards, LinkedIn, recent news):
- New CTO or VP Engineering hire in the last 90 days (new leadership = open to new tooling)
- Engineering headcount growing 20%+ in the last 6 months (scaling = support ticket volume rising)
- Recent public incident or outage on their status page (visible pain = timing)
- New enterprise product launch in the last 60 days (new surface area = new support burden)
- Support engineer or technical support job postings live right now (hiring for the problem = active pain)

---

## Mode 1: Daily Outreach Batch

**Purpose:** Move prospects through both stages of the two-step motion: connect today's new targets, DM prospects who have warmed.

### Procedure

**Phase A — LinkedIn Connections (for Status = `Not Started`)**

1. **Read the tracker CSV.** Find Priority 1 rows where Status = `Not Started`. If all Priority 1s are done, move to Priority 2.
2. **Pick 2-3 companies for today.** Check for enterprise signals (new hire, incident, headcount surge, product launch). Prefer companies with a fresh signal — timing matters more than alphabetical order.
3. **For each company, research the contact:**
  - Search the web for "[Company name] CTO" or "[Company name] VP Engineering" or "[Company name] Head of Support Engineering"
  - Find the right person's name, title, and LinkedIn URL
  - If multiple candidates, prefer: VP Engineering > CTO > Head of Support > Head of Engineering
  - At Series A companies, CTO is often right. At Series B, VP Engineering is often the better entry point (CTOs get too many DMs).
4. **Draft the connection request** (no DM yet):
  - One line or no note at all. "Building in the B2B support engineering space — would love to connect." Maximum.
  - No pitch. No stats. No ask.
5. **After founder confirms sent, update CSV:**
  - Set Status = `LinkedIn Connected`
  - Set Sent Date = today's date (YYYY-MM-DD)
  - Fill in Contact Name, Contact Title, LinkedIn URL

**Phase B — Outreach DMs (for Status = `LinkedIn Connected` AND connected 14+ days ago)**

1. **Read the tracker CSV.** Find rows where Status = `LinkedIn Connected` and Sent Date is 14+ days ago.
2. **Pick 2-3 for today's DMs.**
3. **Draft the outreach DM:**
  - Read the Outreach Angle column for this company
  - Read the source documents listed above
  - Lead with a targeted problem statement specific to their product and context — not a generic stat
  - Draft a personalized message following these rules:

### Message Rules (non-negotiable)

- **Under 40 words.** LinkedIn DMs that are longer don't get read.
- **Open with Reciprocity — give before you ask.** The first sentence should be a useful observation about their world, not a pitch. A data point, a pattern, an insight they can use regardless of whether they reply. Not "I built something for this." More: "Support investigation at [their product complexity] typically eats 70% of resolution time before anyone starts fixing." They benefit from reading the message even if they never respond.
- **One sentence of practitioner authority (Authority).** Not a credential list. One line showing Srikanth saw this from the inside: "Before starting BuildWright, I ran engineering at enterprise SaaS and watched this pattern kill SLAs." Establishes who he is before he says anything else.
- **Lead with a targeted problem statement specific to their world (Liking).** Reference their product type, their support complexity, their scale. Genuine specificity creates liking. Never send a message that could apply to any company.
- **Pitch the problem, not the product (Unity).** The DM should make them nod about a pain they already feel. They're a practitioner encountering another practitioner who gets it. BuildWright is not mentioned unless they ask.
- **First-touch close: "Does this match what you see?" — not a meeting ask (Commitment & Consistency).** This is a commitment device. When they say yes, they've declared the problem real. The meeting ask that follows is consistent with that declaration. "Worth 15 min?" comes after they confirm — not before.
- **No performative openers.** No "I'm excited to connect" / "I came across your company" / "I hope this message finds you well."
- **No emoji. No exclamation marks.**
- **No em dashes.** Use periods and fragments.
- **Social proof option — vertical-matched only (Social Proof).** "We're piloting this with a Fortune 500 fintech at 3,600 tickets/month. Patterns are consistent with what you likely see." Only use when their context genuinely matches. Never drop generic enterprise proof. See `skills/frameworks/cialdini-influence.md` proof point hierarchy.

### Message Templates (starting points, not scripts)

**Template A — Reciprocity + Commitment (default):**
*Give a useful insight specific to their world. Close with a problem-confirmation question, not a meeting ask.*

> [Name] — [one sentence of practitioner context — Authority]. [One specific data point or observation about the investigation burden in their product type — Reciprocity]. That's the investigation, not the fix. Does this match what you see on your end?

**Template B — Signal-triggered + Unity:**
*Use when there's a fresh enterprise signal — new hire, incident, product launch. Signal reference creates Liking (you paid attention). Unity framing positions as peer, not vendor.*

> [Name] — [reference the signal: "saw you recently launched X" / "noticed you're scaling the engineering org"]. Support investigation usually becomes the bottleneck around this stage. Engineering leaders building at that pace see this pattern consistently. Does it match what you're experiencing?

**Template C — Social Proof + Commitment:**
*Use when the prospect's vertical closely matches the HighRadius design partner. Peer-matched proof first, then problem confirmation.*

> [Name] — [specific support scenario for their product type — Liking]. That's investigation, not fixing. Seeing this pattern with a Fortune 500 fintech at 3,600 tickets/month. Does this show up for your team?

1. **Present the batch to founder:**

```
TODAY'S OUTREACH (3 companies)

---

1. [Company Name]
   Contact: [Name], [Title]
   LinkedIn: [URL]
   
   Draft DM:
   [message text]

---

2. [Company Name]
   ...
```

4. **After founder confirms DM sent, update the CSV:**
  - Set Status = `Sent`
  - Set DM Date = today's date (YYYY-MM-DD) in Notes (preserve the original Sent Date which is when the connection was made)

---

## Mode 2: Follow-up Drafts

**Purpose:** Draft follow-ups for prospects who haven't replied within 5-7 days.

### Procedure

1. **Read the tracker CSV.** Find rows where:
  - Status = `Sent`
  - Sent Date is 5-7 days ago
  - Reply Date is empty
  - Notes does not contain "Follow-up 1 sent"
2. **For each, draft a follow-up:**

### Follow-up Rules

- **Under 40 words.** Even shorter than the original.
- **If they replied "yes, this matches" — the follow-up IS the meeting ask (Commitment & Consistency).** They confirmed the problem. They're now consistent with that. The next logical step is a conversation. "Worth 15 min to show what we found?" Don't re-pitch. Just close the loop on the commitment they already made.
- **If no reply — lead with Reciprocity first, then one new proof point.** Don't repeat the original message. Give something useful with no strings attached. Then rotate the proof point:
  - Original used 70/30 split → Follow-up: "Cambridge/Undo research: 41% of devs say bug reproduction is the #1 barrier. Happy to share the full breakdown."
  - Original used 13-hour stat → Follow-up: "Piloting with a Fortune 500 fintech at 3,600 tickets/month. Patterns are consistent across similar orgs."
  - Original was domain-specific → Follow-up: "Wrote about this investigation pattern recently. Happy to send — useful regardless."
- **Offer something concrete with no ask attached (Reciprocity).** "Have a one-pager if useful." "Wrote about this — happy to send." The offer is the gift. The ask is optional.
- **No guilt trips.** No "I know you're busy" / "Just bumping this up." No "just following up."
- **Don't re-pitch.** Silence means the original angle didn't land. Repeating it doesn't fix that.
- **Second follow-up — add Scarcity only if genuinely applicable.** "Last note — closing our Q2 design partner cohort end of June. One slot left in your vertical. Here if timing is right."

**Follow-up Template (no reply — Reciprocity + new proof point):**

> [Useful data point they can use]. [Concrete offer with no ask]. No pressure either way.

**Follow-up Template — non-decision-maker intel exchange (use when contact is a Support Manager, Technical Support Lead, or similar practitioner):**

> [Name] — happy to share what I'm learning from Fortune 500 support teams on exactly this — how escalations are handled, where investigation time goes, which patterns repeat across [their vertical]. Would love to understand [Company]'s approach in return. Worth a quick exchange?

*Why this works:* The offer is specific (Fortune 500 learnings, not "what I'm building") and genuinely valuable to a practitioner. It reframes the conversation as a peer exchange, not an extraction. The ask is lightweight ("quick exchange") not a meeting request.

**Follow-up Template (they confirmed the problem — Consistency close):**

> Worth 15 min to show what we're seeing at similar orgs? [Two specific time options]

**Follow-up Template 2 (final touch — Scarcity, only if real):**

> Last note — [one-line value or scarcity signal if applicable]. Here if timing is ever right.

1. **After founder confirms sent, update CSV:**
  - Add to Notes: "Follow-up 1 sent YYYY-MM-DD"
2. **Second follow-up (12-14 days after original send, only if no reply to follow-up 1):**
  - Even shorter. One sentence. Last touch.
  - Example: "Last note — [one-line value prop or link]. Here if the timing is ever right."
  - After sent, update Notes: "Follow-up 2 sent YYYY-MM-DD"
3. **After follow-up 2 with no reply (21+ days from original send):**
  - Update Status = `Dead`
  - Do not send more messages. Respect the silence.

---

## Mode 3: Reply Handler

**Purpose:** When a prospect replies, draft the right response based on sentiment and context.

### Procedure

1. **Founder pastes the reply** and names the company.
2. **Read the company's CSV row** for full context: what was sent, their vertical, their product, their funding.
3. **Classify the reply:**
  **Positive** ("Sounds interesting" / "Tell me more" / "Sure, let's chat"):
  - Draft a short response (under 60 words)
  - Propose 2-3 specific meeting times in the next week
  - Attach one relevant proof point (not the same one from the DM)
  - Keep tone warm but not eager
  - Update CSV: Status = `Replied`, Reply Date = today, Reply Summary = one line
   **Curious** ("What exactly does this do?" / "How is this different from X?"):
  - Answer their specific question in 2-3 sentences
  - Don't oversell. Be precise.
  - Read `docs/competitive/competitor_landscape.md` if they mention a competitor
  - Read `docs/product/04_weakest_links.md` to avoid overclaiming
  - End with: "Easier to show than explain. Worth 15 min?"
  - Update CSV: Status = `Replied`, Reply Date, Reply Summary
   **Objection** ("We already use X" / "Not a priority right now" / "Too early for us"):
  - Read `gtm/sales_enablement/objection_handling/` for the matching objection
  - Acknowledge their point directly. Don't dismiss it.
  - Offer one reframe, not a pitch
  - If "not now" — respect it. Reply with: "Makes sense. Happy to reconnect when timing is better." Update Status = `Dead` (can be revived later)
  - If "we use X" — one sentence on differentiation, then "Happy to share how we're different. No pitch, just context."
   **Negative** ("Not interested" / "Please don't contact me"):
  - Reply: "Understood. Thanks for your time, [Name]."
  - Update CSV: Status = `Dead`, Notes = "Not interested — do not re-contact"
  - Do NOT argue, re-pitch, or ask why.
4. **TRIGGER COMPETITOR DISCOVERY** — If the reply is Positive or Curious, automatically trigger Mode 8 (Competitor Discovery) for this company. This happens in the background without the founder needing to ask.

---

## Mode 4: Meeting Prep Brief

**Purpose:** Give the founder a one-page brief before every call so they walk in prepared.

### Procedure

1. **Read the company's CSV row** and the full entry in `cold-outreach-prospect-list.md`.
2. **Research the company** (web search):
  - Recent blog posts or product announcements (last 3 months)
  - Recent job postings — hiring for "Support Engineer" or "Technical Support" is a strong pain signal
  - Any public incident reports, status page history, or customer complaints
  - Recent press coverage or funding announcements
  - Tech stack signals (what tools they use, from job postings or StackShare)
3. **Research the contact** (web search):
  - Their recent LinkedIn posts (what they talk about publicly)
  - Their background (previous companies, how long at current role)
  - Anything they've written or spoken about publicly
4. **Build the brief:**

```
MEETING PREP: [Company Name]
Date: [meeting date]
Contact: [Name], [Title]

---

COMPANY SNAPSHOT
- What they do: [one paragraph]
- Stage: [funding, investors, team size]
- Why they're a fit: [specific to their product and support complexity]

INVESTIGATION TAX ANGLE
- Their product generates [specific type] of support tickets
- Investigation path: [describe the likely fragmentation — which systems, which tools, which teams]
- Estimated investigation burden: [based on product complexity]

PAIN SIGNALS
- [Any hiring signals, public complaints, incident reports]
- [Job postings mentioning support, debugging, investigation]

ABOUT [CONTACT NAME]
- Background: [previous roles, expertise]
- Recent public activity: [what they post about, what they care about]
- Communication style: [inferred from their content — technical? strategic? operational?]

QUESTIONS TO ASK (specific, not generic)
1. [Question based on their specific product and support flow]
2. [Question about their current investigation process]
3. [Question about growth and how support is scaling]

LIKELY OBJECTIONS
- [Based on their stage, vertical, and what they might already use]
- Response: [from objection handling docs]

PROOF POINTS TO USE
- [Most relevant data point for their vertical]
- [Relevant case study reference if applicable]
```

1. **Update CSV:** Status = `Meeting Booked`, Meeting Date = [date]

---

## Mode 5: Post-Meeting Update

**Purpose:** Capture the outcome, draft the follow-up, and keep the pipeline moving.

### Procedure

1. **Founder shares meeting notes or summary** (can be brief — bullet points or voice dump).
2. **Update the CSV:**
  - Status = `Passed` (if moving forward) or `Dead` (if not)
  - Notes = key outcome in one line
  - If champion identified, add to Notes: "Champion: [Name], [Title]"
3. **Draft same-day follow-up email:**
  - Thank them for the time (one sentence, not gushing)
  - Restate the key insight or pain point they confirmed
  - State the agreed next step
  - If they asked for materials (case study, technical doc, pricing), attach or link
  - Under 100 words total
4. **If they requested something specific:**
  - Flag what's needed: "They asked for [X] — do we have this?"
  - Check existing docs in `gtm/sales_enablement/` and `docs/`
  - If it exists, attach. If not, flag for creation.
5. **If the meeting revealed new ICP insights**, save to Notes and flag for the founder: "This confirms [vertical/company type] as a strong ICP signal."

---

## Mode 6: Pipeline Report

**Purpose:** Weekly summary of where things stand and what needs attention.

### Procedure

1. **Read the full tracker CSV.**
2. **Generate the report:**

```
PIPELINE REPORT — Week of [date]

FUNNEL
- Not Started: [count] ([count] Priority 1 remaining)
- LinkedIn Connected (warming): [count] ([count] ready to DM — connected 14+ days ago)
- Sent: [count]
- Replied: [count]
- Meeting Booked: [count]
- Passed: [count]
- Dead: [count]

RATES
- Response rate: [Replied / Sent] — [percentage]
- Meeting rate: [Meeting Booked / Replied] — [percentage]
- Sent this week: [count] vs. target of [10-15/week]

ACTION NEEDED
- Follow-ups due: [list companies where Sent Date > 5 days and no reply]
- Stale rows: [Sent > 14 days, no follow-up noted, no reply]
- Priority 1 untouched: [list any Priority 1 still Not Started]

TOP PERFORMING
- Verticals with highest response rate: [vertical breakdown]
- Outreach angles that got replies: [list which angles worked]

RECOMMENDATION
- [What to focus on this week based on the data]
```

1. **If response rate is below 10% after 20+ sends**, recommend triggering Mode 7 (Angle Refresh).

---

## Mode 7: Angle Refresh

**Purpose:** Update outreach angles based on what's working and what's not.

### Procedure

1. **Read the tracker CSV.** Analyze:
  - Which Outreach Angles got replies (Status = Replied or Meeting Booked)
  - Which got no response (Status = Dead)
  - Group by vertical — are some verticals responding better than others?
2. **Read the latest signals:**
  - `gtm/content/repositories/signals/_index.md` — recent industry signals
  - `gtm/content/repositories/signals/daily/` — latest daily research briefs
  - `gtm/content/repositories/ideas/_index.md` — fresh angles
3. **For each untouched row (Status = Not Started), evaluate:**
  - Does the current Outreach Angle match the patterns that are working?
  - Is there a fresher angle from recent signals?
  - Can the angle be made more specific to the company's current situation?
4. **Update the CSV** with refreshed Outreach Angle text for untouched rows.
5. **Report what changed:**
  - "[N] angles refreshed"
  - "Shifting emphasis from [old pattern] to [new pattern] based on reply data"

---

## Mode 8: Competitor Discovery (ICP Expansion)

**Purpose:** When a company responds positively, find their competitors. A positive reply validates that company's profile as a strong ICP. Their competitors have the same product complexity, the same support pain, and the same investigation tax. This is how the prospect list grows from market signal, not guesswork.

### Trigger

- **Automatic:** Fires whenever Mode 3 (Reply Handler) classifies a reply as Positive or Curious
- **Manual:** Founder says "[company] is a strong fit — find competitors" or "expand from [company]"

### Procedure

1. **Read the company's profile** from the tracker CSV and prospect list.
2. **Research their competitive landscape:**
  - Web search: "[Company name] competitors" / "[Company name] alternatives" / "[Company name] vs"
  - Web search: "[What they do] startups funded" / "[Their vertical] Series A Series B"
  - Check G2, Capterra, or similar comparison sites for their category
  - Look at their investors' other portfolio companies in the same space
3. **For each competitor found, evaluate fit:**
  - Are they Series A or B? (Funded in last 3 years?)
  - Is their product similarly complex? (Integrations, APIs, data pipelines?)
  - Are they growing? (Hiring signals, recent funding, customer growth?)
  - Do they have the same support ticket profile as the company that replied?
4. **Build new prospect entries:**

For each qualifying competitor:

```
Company: [name]
Vertical: [same as the company that triggered this]
What They Do: [one line]
Stage / Funding: [stage, amount, year]
Key Investors: [if found]
Fit: [H/M/L — scored relative to the validated company]
Outreach Angle: [adapted from the angle that worked on the original company]
```

1. **Add qualifying competitors to the tracker CSV:**
  - Append new rows at the end
  - Set Priority = 1 (they're in a validated ICP cluster)
  - Set Status = `Not Started`
  - Set Notes = "Discovered via [original company name] — competitor cluster"
2. **Update the prospect list** (`cold-outreach-prospect-list.md`) with a new section:

```
### ICP Cluster: [Vertical/Category] (validated by [Company Name] reply)

| # | Company | What They Do | Stage / Funding | Investors | Fit | Outreach Angle |
|---|---------|-------------|----------------|-----------|-----|---------------|
| ... | ... | ... | ... | ... | ... | ... |
```

1. **Report to founder:**

```
COMPETITOR DISCOVERY: [Original Company]

[Original Company] replied positively. Their profile:
- Vertical: [X]
- Product type: [Y]
- Support pain: [Z]

Found [N] competitors in this cluster:

1. [Company] — [what they do] — [stage, funding]
   Angle: [proposed outreach angle]
   
2. [Company] — ...

Added to tracker as Priority 1. Ready for outreach.

ICP INSIGHT: [What this cluster tells us about who responds to BuildWright's pitch]
```

1. **Track ICP evolution:**
  - After 3+ validated clusters, look for patterns across them
  - Report: "Companies with [X characteristic] respond at [Y%] — this is emerging as the core ICP"
  - This feeds back into Priority scoring for the entire list

---

## GSheet Update Protocol

The canonical outreach tracker lives in Google Sheets. Use this protocol whenever the founder says "update the tracker" or "add to the GSheet."

**Sheet ID:** `<OUTREACH_SHEET_ID>`
**Parent folder ID:** `1TJ5h2l77rK2gnGz44Jwq5Y0I7hxnUUAn`
**Column structure:** `#, Company, Vertical, What They Do, Stage / Funding, Key Investors, Fit, Priority, Contact Name, Contact Title, LinkedIn URL, Outreach Angle, Status, Sent Date, Reply Date, Reply Summary, Meeting Date, Notes`

### Step-by-step

1. **Load the read tool** via ToolSearch: `select:mcp__claude_ai_Google_Drive__read_file_content`
2. **Read the current sheet:**
```
mcp__claude_ai_Google_Drive__read_file_content(fileId: "<OUTREACH_SHEET_ID>")
```
3. **Parse the content** — find the highest # value to determine the next row number
4. **Construct the new row** using the column structure above
5. **Load the create tool** via ToolSearch: `select:mcp__claude_ai_Google_Drive__create_file`
6. **Append the row** using the helper script at `integrations/google/append_row.py`:
```bash
python3 integrations/google/append_row.py \
  <OUTREACH_SHEET_ID> \
  outreach-tracker \
  "#" "Company" "Vertical" "What They Do" "Stage / Funding" \
  "Key Investors" "Fit" "Priority" "Contact Name" "Contact Title" \
  "LinkedIn URL" "Outreach Angle" "Status" "Sent Date" \
  "Reply Date" "Reply Summary" "Meeting Date" "Notes"
```
Replace each quoted value with the actual row data. Run from the project root (`/Users/srikanth/ClaudeProjects/buildwright-gtm/`). Auth uses `token.json` — already in place, no login needed.

### Row field rules

- **#** — next integer after current max
- **Fit** — `H` (high), `M` (medium), `L` (low)
- **Priority** — `1` (pursue now), `2` (next wave), `3` (later)
- **Status** values: `Not Started` | `LinkedIn Connected` | `Sent` | `Replied` | `Meeting Booked` | `Passed` | `Dead`
- **Dates** in YYYY-MM-DD format
- **Reply Summary** — under 15 words
- **Notes** — append-only, separate entries with `|`
- **New rows from Competitor Discovery** — always Priority 1, Status = Not Started, Notes includes `"Discovered via [company] — [cluster]"`

---

## No local CSV fallback

There is no local copy of the tracker. `gtm/sales_enablement/outreach-tracker.csv` was deleted on 2026-09-09 after its ten sheet-missing rows were migrated up (now rows #186–195). The GSheet is the only source of truth.

If the Sheets API is unreachable, say so and stop. Do not write a local CSV as a stand-in — a second copy is what caused the two to drift apart in the first place.

---

## Voice Rules for All Drafted Messages

All outbound messages follow Srikanth's voice:

- Short sentences. Rarely more than 15 words.
- Declarative, not hedging. "Support investigation eats 70% of ticket time." Not "We believe support investigation might consume..."
- No emoji. Zero.
- No em dashes. Use periods and fragments.
- No "I'm excited" / "I'm thrilled" / performative language.
- No hollow motivational language.
- No selling BuildWright in the message body. Sell the problem.
- LinkedIn DMs: under 40 words.
- Follow-ups: under 40 words, one new proof point, don't re-pitch.
- Meeting follow-up emails: under 100 words.

### Cold Reader Test

Before presenting any draft, read it as a VP Engineering who has never heard of Srikanth or BuildWright. Every subject must be explicit. No assumed context. No jargon without grounding.

### Accuracy Checks

1. Every statistic traces to a source doc in `docs/` or a published study.
2. No paraphrases in quotation marks.
3. Names, titles, and companies are correctly attributed.
4. Cross-check against `docs/product/04_weakest_links.md` for overclaims.

---

## Relationship to Other Skills

- **Content Engine** (`skills/content-engine/SKILL.md`): The content engine is upstream of outreach. Prospects connected on LinkedIn see Srikanth's daily posts before the DM arrives. The 2-week warm period between connection and DM exists specifically to let content land. The outreach agent triggers Phase B only after that window. When drafting DMs, check recent posts for angles the prospect may have already seen — the DM can reference the same territory without repeating the exact framing.
- **Client Communication** (`skills/client-communication/SKILL.md`): Once a prospect moves past the initial outreach into active conversation (multiple emails, shared docs), they transition to client communication. The handoff happens when Status = `Passed` and there's an active email thread.
- **Battle Cards** (`skills/create-battle-card/SKILL.md`): When Competitor Discovery (Mode 8) identifies a cluster, check if battle cards exist for those competitors. If not, flag for creation.

