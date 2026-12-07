# Instant House Help: Product Teardown & PRD

A product case study of India's 10-minute house-help apps: a two-sided marketplace where households book cleaning, dishwashing, laundry and meal prep, and trained workers arrive within minutes.

**Main finding:** these apps are short of supply, not demand. In 220 Play Store reviews of a leading app, three of the four biggest complaint themes are supply failures. The PRD proposes a fallback flow for moments when no worker is free, plus capacity-aware pack sales so the app never sells visits it can't deliver.

**[Read the full teardown and PRD →](docs/teardown-and-prd.md)**

![Three of the top four complaints are supply failures](assets/complaint_themes.png)

## Key findings

| # | Finding | Evidence |
| --- | --- | --- |
| 1 | No worker is free when the customer needs one | 36% of low-star reviews cite no slots; 36% cite cancellations, no-shows or lateness |
| 2 | Prepaid packs are sold that supply can't serve | 34% cite packs that expired unused; many reviews call it a "scam" |
| 3 | Time-based billing rewards working slowly | 19% cite slow or poor work |
| 4 | Rebooking the same worker barely works | 4% cite the favourite-worker feature failing, a lever for retention |

## What's inside

| Section | What it covers |
| --- | --- |
| [Market context](docs/teardown-and-prd.md#context-the-instant-house-help-market) | Category growth and unit economics, 2025–26 |
| [Booking flow map](docs/teardown-and-prd.md#booking-flow-map) | 9 stages, how each works and what breaks |
| [Friction points](docs/teardown-and-prd.md#friction-points) | Review tally and the three ranked frictions |
| [Metrics](docs/teardown-and-prd.md#metrics) | North Star (on-time completed bookings), metric tree, guardrails |
| [PRD](docs/teardown-and-prd.md#prd-smart-fallback-when-no-pro-is-free) | Problem, users, solution, P0–P2 requirements, targets, A/B launch plan, risks |

## The proposal in one picture

```mermaid
flowchart LR
    R["Instant request"] --> P{"Worker predicted<br/>within 10 min?"}
    P -- yes --> N["Normal booking"]
    P -- no --> F["Fallback sheet<br/>(before payment)"]
    F --> G["Guaranteed later slot"]
    F --> Q["Auto-book queue<br/>(pay when assigned)"]
    F --> S["Shorter job now"]
    F --> U["Schedule with usual worker"]
```

**Target for a 2-week A/B test:** rescue at least 30% of requests where no worker was free, and halve packs that expire unused, with arrival time, worker idle time and margin held flat.

## Repository structure

```
├── README.md
├── docs/
│   └── teardown-and-prd.md      # full teardown and PRD
├── data/
│   ├── review_theme_tags.csv    # 220 reviews: date, stars, theme flags (no review text)
│   └── README.md                # data dictionary
├── analysis/
│   └── review_analysis.py       # tagging rules, summary table and chart
└── assets/
    └── complaint_themes.png
```

## Reproduce the analysis

```bash
pip install matplotlib
python analysis/review_analysis.py summary data/review_theme_tags.csv
```

This prints the theme table and redraws `assets/complaint_themes.png`. To tag a fresh set of reviews, export them to a CSV with `review_id, date, stars, text` and run:

```bash
python analysis/review_analysis.py tag raw_reviews.csv data/review_theme_tags.csv
```

## Method and limits

- Desk research, December 2026. Market figures come from public news coverage and company filings, cited in the doc.
- Reviews were read from Google Play in its "Most relevant" order, which leans negative. Shares describe complaints, not all users.
- Tagging is keyword-based and multi-label, so counts are approximate.
- PRD baselines and targets are stated assumptions, not company data.

---

**Abdulla Ovais** · M.Tech CSE, IIT Hyderabad
