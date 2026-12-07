# Instant House Help: Product Teardown and PRD

*Abdulla Ovais · December 2026*

Instant house-help apps are short of workers at peak times, not short of demand. In 220 recent Play Store reviews of a leading app, the most common complaints were all about supply: no slots, last-minute cancellations, and prepaid packs that expired unused. This PRD proposes a fallback flow that rescues bookings when no worker is free, and stops the app from selling packs it can't serve. (Here, a "Pro" means the trained worker the platform sends.)

## Contentsa

1. [Method](#method)
2. [Context: the instant house-help market](#context-the-instant-house-help-market)
3. [Booking flow map](#booking-flow-map)
4. [Friction points](#friction-points)
5. [Metrics](#metrics)
6. [PRD: Smart fallback when no Pro is free](#prd-smart-fallback-when-no-pro-is-free)
7. [Sources](#sources)

## Method

This is desk research, done in December 2026.

- **Market data:** funding and scale figures from news coverage and company filings, 2025–26 (see [Sources](#sources)).
- **Booking flow:** taken from app-store listings and from how users describe each step in their reviews.
- **Review analysis:** 220 Google Play reviews of Snabbit, dated 15 Sep – 6 Dec 2026, in Play's "Most relevant" order. 197 of them are rated 1–3 stars. Each low-star review was tagged with every complaint theme it mentions, by keyword ([`analysis/review_analysis.py`](../analysis/review_analysis.py)). One review can have several themes.
- **Limits:** the review sample leans negative, because "Most relevant" surfaces complaints. Baselines in the PRD are stated assumptions, not company data. Running the booking flow live and interviewing users would strengthen the findings.

## Context: the instant house-help market

Instant house help is a two-sided marketplace. Urban households book cleaning, dishwashing, laundry and meal prep. Trained, verified workers reach them in 10–15 minutes from hubs inside small micromarkets. Customers can usually book instantly, schedule ahead or set up a recurring plan. The category grew very fast in 2025–26 and is still losing money on each order.

| Signal | Public figure | Source |
| --- | --- | --- |
| Speed of growth | Urban Company's InstaHelp passed 50,000 daily bookings on 22 Feb 2026, under a year after its Mumbai pilot in Mar 2025 | [Entrackr](https://entrackr.com/news/urban-companys-instahelp-hits-50000-daily-bookings-11146984) |
| Scale now | InstaHelp passed 100,000 daily delivered orders in Aug 2026 | [Inc42](https://inc42.com/features/inside-the-economics-that-may-make-or-break-instant-home-services/) |
| Scale now | Snabbit went from 1 million monthly jobs (Mar 2026) to 1.5 million (Jun 2026) | [Entrepreneur India](https://india.entrepreneur.com/?p=97955) |
| Economics | Competition is shifting from acquiring customers to cutting burn and fixing unit economics | [Inc42](https://inc42.com/features/inside-the-economics-that-may-make-or-break-instant-home-services/) |
| Economics | InstaHelp's losses per order are narrowing, but steady-state unit economics are still unclear | [YourStory](https://yourstory.com/2026/02/instahelp-hits-50000-daily-bookings-business-model-still-being-written) |

**What this means for the teardown.** Demand clearly exists. The hard part is having a trained worker free in the right micromarket at the right moment, at a cost that makes money. The review analysis below supports this: supply failures dominate the complaints. So the best product bets either rescue demand that supply can't serve right now, or raise how much each worker gets done in an hour.

## Booking flow map

The journey has nine stages. Supply failures cluster at stages 4–7, after the customer has already committed and often paid. The "How it works" column comes from app-store listings. The last column comes from what reviewers describe.

| # | Stage | How it works | What breaks, per reviews |
| --- | --- | --- | --- |
| 1 | Open app, set location | App checks whether the micromarket is served | Users sign up, then learn their area isn't served; some say a place 100–130 m away is served but theirs isn't; the address auto-fills wrongly |
| 2 | Pick tasks and duration | Choose tasks; book by the hour (up to 4 hours) | Customers guess the duration; task and time don't map clearly (e.g. booked a cook, got a cleaner) |
| 3 | Buy a pack or pass (optional) | Intro offers such as 3 visits for a low price, valid 15–30 days | The most damaging step: packs are sold, then no slots open before they expire |
| 4 | Choose timing and find a slot | Instant, or scheduled up to a few days ahead; new slots release at set times (e.g. 5 am or 8 pm) | "Slots sold out" even right at release time; users refresh again and again |
| 5 | Pay | Prepaid in the app or from a wallet | Charged before supply is confirmed; refunds are slow |
| 6 | Pro assigned and tracked | Matched to a Pro, live ETA | Pro assigned only 10–15 min before; ETA slips; reassigned several times; cancelled at the last minute |
| 7 | Service starts | Customer shares an OTP; the timer starts | Timer sometimes starts before the Pro arrives; Pro leaves early or works slowly |
| 8 | Service happens | Pro works for the booked time; extensions capped at about 30 min | "Slow on purpose" complaints, because billing is by time; quality varies with training |
| 9 | Rate, rebook, support | Rating; "favourite expert" for rebooking; support by email and in-app chat | Pros pressure customers for 5 stars; the favourite feature rarely works; no phone support, slow chat |

## Friction points

Supply shortfalls drive the three biggest complaint themes. Unavailable slots and last-minute cancellations each appear in about a third of low-star reviews, and expired prepaid packs in another third.

![Complaint themes in 197 low-star reviews](../assets/complaint_themes.png)

**Review tally** (197 reviews rated 1–3 stars; a review can count under several themes)

| Complaint theme | Reviews | Share of low-star reviews | Typical complaint (paraphrased) |
| --- | --- | --- | --- |
| Customer support (no phone line, slow chat, refunds) | 76 | 39% | Only email or a chatbot; replies take 15–20 minutes; refunds stall |
| No slots available | 70 | 36% | "Slots sold out" even right when new slots release |
| Cancellation, no-show or lateness | 70 | 36% | Pro cancelled minutes before, or the ETA kept slipping |
| Prepaid pack or pass expired unused | 67 | 34% | Bought a 3-visit pack, could never book, then it expired |
| Price changes or misleading offers | 41 | 21% | A notification's price didn't match the checkout price; rates went up |
| Work quality or slow work | 38 | 19% | Pros work slowly to fill the booked time; uneven training |
| Pro behaviour (rating pressure, rudeness) | 32 | 16% | Pros watch the screen and ask for 5 stars |
| Service area or address problems | 27 | 14% | Area shown as served, then cancelled as "not serviceable" |
| Can't get the same Pro again | 8 | 4% | The favourite-expert option rarely books that person |

Counts come from keyword tagging, so treat them as approximate. Star mix of all 220 reviews: 170 one-star, 18 two-star, 9 three-star, 5 four-star, 18 five-star.

**Ranked friction points**

| Rank | Friction | Root cause | Who it hurts | Evidence |
| --- | --- | --- | --- | --- |
| 1 | No worker free when needed: sold-out slots, late cancellations, slipping ETAs | Peaks in demand meet a fixed number of Pros on shift in each micromarket | Customers (unmet need), platform (lost order, broken promise) | 36% slots, 36% cancellation or no-show |
| 2 | Packs sold that supply can't serve | Growth offers aren't linked to capacity in the buyer's micromarket | Customers (money lost), platform (trust; 34% of complaints) | 34% packs expired unused; many "scam" or "fraud" reviews |
| 3 | Time-based billing misaligns effort | Pay by the minute rewards working slowly; scope is never agreed | Customers (unfinished work), good Pros (bad ratings) | 19% quality or slow; complaints about limits on extending time |

Rebooking the same Pro is the next bet once supply is stable. It is a strong lever for a frequency business, and it is weak today: 4% of complaints, mostly about the favourite-expert feature failing.

## Metrics

North Star: **weekly bookings completed within the promised ETA**. Players in this category publicly report raw bookings per day. Adding "within the promised ETA" stops growth from being bought with late or failed visits, which would erode the 10-minute promise.

The North Star breaks down as: active households × bookings per household × share fulfilled on time. Supply sits under the last term.

```mermaid
flowchart TD
    NS["On-time completed bookings per week"]
    NS --> A["Active households"]
    NS --> B["Bookings per household"]
    NS --> C["Share fulfilled on time"]
    A --> A1["New households activated<br/>7-day repeat rate"]
    B --> B1["Low-rating rate<br/>Customer cancellations"]
    C --> C1["Fill rate within 10 min<br/>Median and p90 arrival time<br/>Pro and system cancellations"]
    S["Supply (the constraint)<br/>Pro utilisation<br/>Pro 30-day retention"] -- caps the fill rate --> C1
```

With Pros as the bottleneck, fill rate is the lever the PRD below goes after.

| Area | Input metric | Definition | Why it moves the North Star |
| --- | --- | --- | --- |
| Demand | New households activated | First completed booking in the week | Widens the base |
| Demand | 7-day repeat rate | % of first-time users who book again within 7 days | House help is a high-frequency need, so this captures habit forming |
| Demand | Bookings per active household per week | Completed bookings ÷ active households | Frequency is the business model |
| Fulfilment | Fill rate | % of instant requests matched to a Pro within 10 minutes | The core promise; the likely bottleneck |
| Fulfilment | Median and p90 time to arrival | Request → Pro at the door | p90 shows the bad experiences the median hides |
| Fulfilment | Cancellation rate | Split by who cancels: customer, Pro or system | Each split has a different fix |
| Quality | Low-rating rate | % of completed bookings rated 3 stars or below | Leading signal for churn |
| Supply | Pro utilisation | Busy minutes ÷ on-shift minutes | More output from the same supply |
| Supply | Pro 30-day retention | % of Pros active 30 days after onboarding | Supply is the constraint |

**Guardrails** (must not get worse): contribution margin per order, Pro earnings per hour, support tickets per 100 bookings.

## PRD: Smart fallback when no Pro is free

When an instant request can't be matched within 10 minutes, offer the customer the best realistic alternative on the spot instead of a failure or an open-ended wait. Goal: rescue demand that supply can't serve right now, without breaking trust in the promise.

### Problem

At peak hours some requests find no free Pro in the micromarket. The customer waits with no clear ETA, gets cancelled at the last minute, or can't find a slot at all. Prepaid packs make it worse: the money is already taken, so a failed booking feels like being cheated. In the review sample, 36% of low-star reviews cite missing slots, 36% cite cancellations or no-shows, and 34% cite packs that expired unused.

**Working assumption** (no public figure exists): about 15% of instant requests at peak can't be matched within 10 minutes.

### Users and jobs

- **Urgent customer** (guests arriving, help didn't turn up): needs it done before a deadline, and cares more about certainty than the exact minute.
- **Flexible customer** (routine cleaning): happy to shift by 30–60 minutes if told honestly.
- **Pro**: wants a steady flow of nearby jobs without long gaps or dead travel.
- **Ops / hub lead**: needs to see where demand isn't being met so shifts can be planned.

### Goals and non-goals

- Goal: raise the share of instant requests that end in a completed booking.
- Goal: give customers an honest ETA in every case, and never sell a pack the platform can't serve.
- Non-goal: hiring or onboarding more Pros (a separate supply workstream).
- Non-goal: surge pricing. It is cut from v1 because it risks trust in a new category.

### Proposed solution

If the matcher predicts no Pro within 10 minutes, the app shows a **fallback sheet** before payment, not after:

1. **Guaranteed slot:** "Next guaranteed arrival: 10:40". The customer can reserve it with one tap.
2. **Auto-book first free Pro:** join a queue with a live estimate and cancel free at any time. Payment is captured only when a Pro is assigned.
3. **Shorter job now:** if a Pro is free for 30 minutes but not 60, offer the most important tasks now and the rest later.
4. **Schedule for later** with the customer's usual Pro, if they have one.

The sheet shows options in order of predicted ETA. It never shows an option the system can't honour.

```mermaid
flowchart LR
    R["Instant request"] --> P{"Pro predicted<br/>within 10 min?"}
    P -- yes --> N["Normal booking"]
    P -- no --> F["Fallback sheet<br/>(before payment)"]
    F --> G["Guaranteed later slot"]
    F --> Q["Auto-book queue<br/>(pay when assigned)"]
    F --> S["Shorter job now"]
    F --> U["Schedule with usual Pro"]
```

### Requirements

| Priority | Requirement |
| --- | --- |
| P0 | ETA prediction per micromarket from Pros on shift, jobs in progress and travel time |
| P0 | Fallback sheet with a guaranteed slot and an auto-book queue, shown before payment |
| P0 | Free cancellation while queued; no charge until a Pro is assigned |
| P0 | Capacity-aware pack sales: hide or pause pack offers in a micromarket when predicted free slots over the pack's validity are below a threshold |
| P0 | Auto-extend a pack's validity, or refund it, when the platform cancels or no slot was offered |
| P0 | Events logged (sheet shown, option chosen, outcome) for the ops dashboard |
| P1 | "Shorter job now" option with task prioritisation |
| P1 | Ops heatmap of unmatched demand by micromarket and hour, to guide shift planning |
| P2 | Push alert when a Pro frees up earlier than predicted |

### Success metrics

- **Primary:** % of instant requests in a no-match state that end in a completed booking within 2 hours (rescue rate).
- **Secondary:** 7-day repeat rate of customers who hit the fallback, compared with those who never hit it.
- **Secondary:** customer cancellations after a no-match.
- **Guardrails:** overall p90 arrival time, Pro idle minutes per shift, low-rating rate, contribution margin per order.

**Targets for the 2-week test** (assumptions to revisit once the baseline is measured):

| Metric | Assumed baseline | Target |
| --- | --- | --- |
| Rescue rate (no-match requests completed within 2 h) | ~0% (today they fail or are cancelled) | ≥ 30% |
| Packs expiring with unused visits | Unknown; measure first | − 50% |
| Customer cancellations after a no-match | Measure first | − 25% |
| p90 arrival time, Pro idle minutes, margin per order | Current level | No worse than ±5% |

### Launch plan

A/B test in 2–3 high-demand micromarkets for 2 weeks, randomised by customer. Ship to all markets only if the rescue rate improves and no guardrail gets worse.

### Risks and open questions

- Wrong ETAs would break trust faster than no option at all. Start with cautious estimates.
- The queue could make peak load worse. Cap the queue length per micromarket.
- Open: does the "shorter job now" option reduce the order value enough to hurt margin?
- Open: should a customer's usual Pro get first offer of queued jobs from that customer?

## Sources

- [Entrackr: Urban Company's InstaHelp hits 50,000 daily bookings (Feb 2026)](https://entrackr.com/news/urban-companys-instahelp-hits-50000-daily-bookings-11146984)
- [YourStory: InstaHelp hits 50,000 daily bookings, but the business model is still being written (Feb 2026)](https://yourstory.com/2026/02/instahelp-hits-50000-daily-bookings-business-model-still-being-written)
- [Inc42: Inside the economics that may make or break instant home services (2026)](https://inc42.com/features/inside-the-economics-that-may-make-or-break-instant-home-services/)
- [Entrepreneur India: The 10-Minute Disruptor, on Snabbit (Jul 2026)](https://india.entrepreneur.com/?p=97955)
- [Entrepreneur India: Deep pockets, more burn: India's instant househelp market heats up (May 2026)](https://india.entrepreneur.com/business-news/deep-pockets-more-burn-indias-instant-househelp-market-heats-up)
- [Google Play: Snabbit app listing and reviews (reviews dated 15 Sep – 6 Dec 2026, read 7 Dec 2026)](https://play.google.com/store/apps/details?id=com.snabbit.customer&hl=en_IN)
