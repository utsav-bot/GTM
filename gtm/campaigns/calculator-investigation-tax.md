# Investigation Tax Calculator — Page Spec

## Page Metadata

- **Page Type:** Dedicated tool page (/calculator)
- **Target Persona:** VP Engineering / Head of Support Engineering
- **Traffic Source:** Homepage CTA, Social, Direct
- **Primary CTA:** Book a Demo to Validate These Numbers
- **Source Docs:** gtm/sales_enablement/buildwright-solution-brief-saas.md (economics section), docs/product/product_hypothesis.md (70/30 evidence)

---

## Page Structure

### Header

- **Headline:** How much is investigation costing you?
- **Subhead:** Most engineering leaders can't answer this question. The cost hides inside headcount, SLA reports, and sprint velocity metrics. This calculator makes it visible.

---

### TTRCH Introduction (above the calculator)

**What is TTRCH?**

TTRCH — Time to Root Cause Hypothesis — measures how long it takes to go from "ticket opened" to "we understand what's wrong." It's the investigation phase that consumes most of your support engineering time. MTTR includes resolution. TTRCH isolates the bottleneck.

Your current TTRCH is approximately the "average investigation time per ticket" you enter below.

---

### Calculator Section

#### Layout

Two-panel layout:
- **Left panel:** Input controls (sliders + number inputs)
- **Right panel:** Live results (updates in real-time as inputs change)

#### Inputs (Left Panel)

| Input | Type | Default | Range | Label |
|---|---|---|---|---|
| Monthly ticket volume | Slider + number input | 500 | 50 – 5,000 | L1/L2/L3 tickets per month |
| Average investigation time | Slider + number input | 2 hours | 0.5 – 6 hours | Hours spent investigating per ticket (your current TTRCH) |
| Engineer hourly rate | Number input | $75 | $25 – $250 | Fully loaded cost per hour |
| Target automation rate | Slider + number input | 80% | 40% – 90% | Percentage of investigation automated by BuildWright |

**Helper text beneath inputs:**

- **Monthly ticket volume:** Count L1, L2, and L3 tickets that require engineering investigation. Exclude tickets resolved by documentation or self-service.
- **Average investigation time:** Time from ticket opened to root cause identified — not total resolution time. If you don't track this, 2 hours is the median across enterprise design partners.
- **Engineer hourly rate:** Fully loaded cost including salary, benefits, and overhead. US-based senior engineers typically range $60-$150/hour.
- **Target automation rate:** Percentage of tickets where BuildWright's automated diagnosis is sufficient for the engineer to proceed directly to fixing. 80% is the steady-state target at Month 3.

---

#### Outputs (Right Panel — live updating)

Display as a card/panel with clear visual hierarchy:

**Your Current Investigation Tax**

| Metric | Value | Formula |
|---|---|---|
| Current TTRCH | `{investigation_time}` hours | Direct input — this is the number BuildWright compresses |
| Monthly investigation hours | `{tickets × investigation_time}` | Volume × time per ticket |
| Annual investigation cost | `{monthly_hours × rate × 12}` | The hidden cost in your engineering budget |

**With BuildWright**

| Metric | Value | Formula |
|---|---|---|
| Monthly hours recovered | `{monthly_hours × automation_rate}` | Investigation hours automated |
| Annual savings | `{monthly_hours × automation_rate × rate × 12}` | Engineering time returned to building |
| FTE equivalent freed | `{annual_hours_saved ÷ 2,080}` | Full-time engineers redirected from investigation to features |

**Visual element:** A simple bar chart or gauge comparing "Current annual investigation cost" vs "With BuildWright" — making the gap visually obvious.

---

### Context Section (below calculator)

#### The Evidence

The 70/30 investigation-to-fix split is not speculation. It has been independently confirmed by:

- **Two enterprise design partners** — a VP of Engineering at a Fortune 500 fintech company and a Customer Success Sr. Director at a $300M+ contract lifecycle management company both measured investigation at approximately 70% of total resolution time across thousands of tickets per month.
- **Stripe's Developer Coefficient** — engineers spend 42% of their time (17.3 hours per week) on maintenance and debugging, the largest single category of engineering effort.
- **Cambridge University / Undo research** — 41% of developers cite bug reproduction as the #1 barrier to faster resolution. Average failure resolution: 13 hours.
- **Practitioner measurement** — an engineering manager tracking their team found only 15 of 48 minutes in mean time to resolution was actual debugging. The rest was context gathering and coordination.

#### The Formula

The math is straightforward. Plug in your own numbers:

> Monthly investigation cost = Tickets/month × Average investigation hours × Engineer hourly rate

Every enterprise has these numbers. Most have never put them together.

---

### Pre-filled Scenarios (optional section, below context)

Three clickable example scenarios that pre-fill the calculator to show different scales:

| Scenario | Tickets/mo | Avg Investigation | Rate | Annual Cost |
|---|---|---|---|---|
| **Growth-stage SaaS** (200 engineers) | 300 | 1.5 hours | $75 | $405,000 |
| **Mid-market SaaS** (500 engineers) | 1,000 | 2 hours | $75 | $1,800,000 |
| **Enterprise SaaS** (1,000+ engineers) | 3,000 | 2.5 hours | $85 | $7,650,000 |

Clicking a scenario fills the calculator inputs and updates the results panel.

---

### CTA Section (below results)

#### Primary CTA

**Book a Demo to Validate These Numbers**

We offer a 30-minute investigation cost assessment — no commitment, no procurement. We'll work through your actual ticket volume, integration landscape, and projected impact.

[Book a Demo] → Calendly or demo form

#### Lead Capture (lightweight)

**Email me this report**

[Email] [Company Name] [Send]

Sends a formatted summary of their calculator inputs and results to the provided email. Captures the lead with minimal friction.

---

### Footer Note

BuildWright is diagnosis-only. It investigates — it never executes changes to your databases, code, or configuration. You only pay when we save you money.

---

## Interaction Specifications (for developer agent)

### Calculator Behavior

- All outputs update in real-time as any input changes (no submit button for calculation)
- Sliders and number inputs are synced — changing one updates the other
- Numbers should be formatted with commas and currency symbols ($1,234,567)
- Hours should display one decimal place (1,000.0 hours)
- FTE equivalent should display one decimal place (2.4 FTEs)
- The visual chart/gauge should animate smoothly on value changes

### Responsive Design

- On desktop: side-by-side layout (inputs left, results right)
- On mobile: stacked layout (inputs on top, results below)
- Calculator should be the dominant element on the page — no competing visuals

### URL and Sharing

- Page URL: /calculator
- Support URL parameters for pre-filled values: /calculator?tickets=1000&time=2&rate=75&automation=80
- This enables sharing specific scenarios in emails and social posts

### Email Report (if implemented)

- Send a clean, formatted email with:
  - Their input values
  - All calculated outputs
  - The evidence section (70/30 sources)
  - CTA to book a demo
- Store the lead: email, company name, input values, calculated results, timestamp
- Do not require account creation

### Analytics Events (suggested)

- `calculator_viewed` — page load
- `calculator_input_changed` — any input modification (debounced)
- `calculator_scenario_selected` — clicked a pre-filled scenario
- `calculator_demo_clicked` — clicked Book a Demo CTA
- `calculator_email_submitted` — submitted email report form
