# Battle Card: Fin (formerly Intercom)

- **Competitor:** Fin (fin.ai). Intercom renamed itself Fin in May 2026 and is now owned by Salesforce.
- **Threat Level:** LOW as a direct product competitor. MEDIUM-HIGH as strategic context. HIGH if BuildWright leads with deflection.
- **Last Updated:** 2026-10-17
- **Owner:** Srikanth

---

## Quick Summary

Fin is the most widely deployed AI support agent. It answers customer questions on chat, email, voice and Slack, and hands off to a human when it can't. It costs $0.99 per outcome, with no platform fee required. Fin works the front door, and BuildWright works on the escalations Fin hands off. Fin comes up in almost every deal because the buyer either already runs it or has been pitched it.

## What changed in 2026 (know this before the call)

| Date | Change | Why it matters |
|---|---|---|
| Mar 12 | Pricing moved from "resolutions" to "outcomes" ($0.99, which now includes procedure handoffs) | Still the cheapest published price in the category |
| Apr–Jul | **Procedures** gained code blocks, deterministic logic, webhooks and "ask a teammate" | Fin can now run multi-step troubleshooting against your APIs |
| Feb / Jul | Fin for Salesforce Service Cloud, plus automatic Salesforce data connectors | Native to the biggest enterprise helpdesk |
| May | **Fin Operator** launched (built on Claude): an agent that tunes Fin and debugs its reasoning | Fin now uses the words "root cause" for its own reasoning |
| May | Company renamed from Intercom to Fin. Fin has $100M+ ARR, growing 3.5x, out of ~$400M total | AI agent is now the core business |
| Aug 17 | **Incident Detection**: flags spikes in conversations by topic, with a "likely cause" | Comes closest to our layer, but runs on conversations, not code |
| Aug | Escalation Reporting: why Fin handed off, broken down by guidance or rule | Their handoff data is useful to us when sizing a customer |
| Sep 10 | **Salesforce closed its ~$3.6B acquisition** of Fin | Salesforce now sells Fin to enterprise buyers |

## Positioning Comparison

| Dimension | BuildWright | Fin |
|---|---|---|
| **Entry point** | Escalated ticket that needs engineering | Customer conversation (chat, email, voice) |
| **Buyer** | VP Support / Head of Support Engineering, with VP Eng | VP CX / Support Ops |
| **What it reads** | Code, logs, past resolutions, tickets | Help center, policies, CRM and account data via API |
| **Output** | Root cause on the ticket: file, method, evidence, confidence grade | An answer to the customer, an action (refund, update), or a handoff |
| **"Root cause" means** | Why the product behaved wrongly | Why Fin answered badly (Operator) or which topic is spiking (Incident Detection) |
| **Trust model** | Read-only. Shadow → Copilot → Autopilot | Writes to systems (refunds, account changes). Human approves Operator's changes to Fin |
| **Pricing** | Not public | $0.99 per outcome, plus seats; Copilot ~$29–35 per seat |
| **Owner** | Independent | Salesforce |

## Where We Win

- **Fin stops where our work starts.** An escalation is, by definition, a conversation Fin couldn't resolve. Fin's handoff gives a human context about the conversation. It doesn't say why the product broke.
- **Fin doesn't read code.** Fin's Procedures can check account state through APIs ("is the subscription active?"), but they can't trace why the code produced the wrong tax total. We showed that on a public bug: we traced ERPNext's tax-rounding bug to the exact lines the shipped fix changed (benchmark page, PR #53925).
- **Different "root cause."** Operator diagnoses Fin's own behavior. Incident Detection finds a spike in conversations. Neither finds the line of code. Spell out this difference whenever the buyer says "Fin already does RCA."
- **Configured, per-customer B2B software.** Fin's reported 76% average resolution rate comes from a base of how-to questions and B2C/SMB customers. In configured enterprise software, the expensive tickets are configuration and data problems that only show up in code and logs.
- **The engineering workflow.** We post in Jira or Linear, where engineers work. Fin's world ends at the helpdesk.

## Where They Win

- **Price and self-serve.** At $0.99 per outcome with no platform fee, a buyer can do the math in the meeting.
- **Distribution.** They have 30,000+ companies on Intercom, and now Salesforce's enterprise sales force. A Service Cloud customer will get Fin bundled into their next renewal.
- **Front-door coverage.** Voice, email, Slack, WhatsApp, Telegram, Discord, plus sales and ecommerce agents. We can't match their breadth at the front door and shouldn't try.
- **Certifications.** SOC 2, ISO 27001, ISO 42001, HIPAA, with US/EU/AU hosting. Enterprise procurement will compare our security answers against this list.
- **Scale data.** They handle 2M+ resolutions a week, and say the average resolution rate rises about 1% a month.

## Landmines to Set

1. "When Fin hands a conversation off, who works out what actually broke, and how long does that take?"
2. "Of the tickets that reached engineering last quarter, how many did Fin resolve?" (The answer is none. That's why they reached engineering.)
3. "When Incident Detection flags a spike, who finds the line of code behind it?"
4. "What does Fin's Escalation Reporting show as the top handoff reasons?" (If the answer is product bugs or configuration, that's the queue BuildWright works on.)

## Objection Handling

| Objection | Response |
|---|---|
| "We already have Fin." | Good. Keep it. Fin clears the simple questions, and BuildWright investigates what's left after Fin hands off. The two work on different tickets. |
| "Fin is $0.99. Why pay more?" | Fin prices a conversation. BuildWright prices an investigation that otherwise takes a senior engineer hours. Run the calculator on escalations only. |
| "Fin Operator already does root cause." | Operator finds why Fin gave a bad answer. We find why your product gave the wrong number. Ask them to trace a bug through your codebase. |
| "Fin Procedures can troubleshoot through our APIs." | They check state, such as whether a flag is on or the account is active. They don't read the code path that explains why the state is wrong. |
| "Salesforce will build this into Fin." | Possible. Their architecture is conversation, knowledge and API actions. Investigation needs a code index, logs and your team's history of resolutions. The re-rate trigger is below. |

## Trap Plays

- **If Fin is already deployed:** Position BuildWright as the layer behind Fin. Ask for their Escalation Reporting breakdown and use the handoffs as the pilot scope.
- **If Fin is in evaluation for deflection:** Don't compete on deflection. Let Fin win the front door and scope BuildWright to escalations to engineering.
- **If comparing head-to-head:** Take one ticket Fin escalated last month and run BuildWright on it live. The comparison ends there.

## Implications for our own messaging

- **The website currently competes with Fin, and Fin wins that fight.** "Ask BuildWright," "Eliminate the noise" and "52% of tickets never needed to be raised" are Fin's pitch. Against Fin, BuildWright loses on price, channels, certifications and Salesforce distribution. Lead with the escalation (see `gtm/campaigns/2026-10-16-website-review-buyer-lens.md`, fix #1).
- **Use different words for our "root cause."** Fin now uses the term too. Say "root cause in your code."
- **Channel opportunity.** The clean framing is "Fin answers the customer. BuildWright answers the escalation Fin can't." That's the same framing the landscape uses for Sierra and Decagon.

## Re-rate trigger

Move Fin to HIGH as a direct competitor if a Fin or Salesforce release does any of these:
- reads a customer's code repository
- correlates application logs with a conversation
- posts a diagnosis into Jira

Check `fin.ai/updates` monthly.

## Key Proof Points

- ERPNext benchmark: bug traced from the customer's description alone to the lines changed in the shipped fix (site benchmark page).
- Unilog: live pilot; 40% of diagnoses accepted in the first four weeks, crossed 70% in October. Internal use only until naming rights are confirmed.
- Fin's own data supports our position: every handoff Fin reports is a ticket it couldn't resolve.

---

**Sources:** [fin.ai](https://fin.ai) · [Fin updates](https://fin.ai/updates) · [VentureBeat, May 15 2026: Intercom now called Fin, launches Operator](https://venturebeat.com/technology/intercom-now-called-fin-launches-an-ai-agent-whose-only-job-is-managing-another-ai-agent) · [Salesforce IR: agreement to acquire Fin](https://investor.salesforce.com/news/news-details/2026/Salesforce-Signs-Definitive-Agreement-to-Acquire-Fin/) · [Fin real-time incident detection](https://fin.ai/help/en/articles/16541499-real-time-incident-detection) · [Fin escalation rules](https://www.intercom.com/help/en/articles/12396892-manage-fin-ai-agent-s-escalation-guidance-and-rules) · Copilot/seat pricing from third-party reviews ([ringly.io](https://www.ringly.io/blog/intercom-pricing), [gleap.io](https://www.gleap.io/blog/intercom-fin-ai-pricing-2026)), treat as directional.

**Caveats:** Fin's customer count differs by source: 8,000 Fin customers (VentureBeat, May), 12,000+ (fin.ai), 30,000+ Intercom companies (Salesforce). The 76% resolution rate is Fin's own claim. The acquisition close date (Sep 10) came via search results; the Salesforce IR page was rate-limited when I checked it.

## Maintenance Checklist

- [x] Reviewed competitor's latest release / changelog (fin.ai/updates through Sep 2026)
- [ ] Updated based on recent deal feedback
- [x] Cross-referenced with docs/competitive/competitor_landscape.md (section 17, added 2026-10-17)
- [ ] Validated with sales team
