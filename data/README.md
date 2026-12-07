# Data dictionary: `review_theme_tags.csv`

220 Google Play reviews of a leading instant house-help app (Snabbit), dated 2026-09-15 to 2026-12-06, read on 2026-12-07 in Play's "Most relevant" order.

Review text is **not** included. Only the date, the star rating and the theme flags are kept.

| Column | Type | Meaning |
| --- | --- | --- |
| `review_id` | int | Position in the order the reviews were read (1 = first) |
| `date` | date | Date the review was posted |
| `stars` | int 1–5 | Star rating |
| `no_slots` | 0/1 | Couldn't find an available slot |
| `pack_expired` | 0/1 | Prepaid pack, pass, wallet or offer couldn't be used before it expired |
| `cancel_noshow_late` | 0/1 | Booking cancelled, worker didn't come, or arrived late |
| `work_quality` | 0/1 | Slow work, poor cleaning, or a training issue |
| `support` | 0/1 | Customer support, chat or refund problems |
| `price` | 0/1 | Price changes, extra charges or misleading offers |
| `pro_behaviour` | 0/1 | Rudeness, pressure for ratings, or a theft concern |
| `service_area` | 0/1 | Location, address or serviceability problems |
| `same_pro` | 0/1 | Couldn't rebook the same or favourite worker |

Theme flags are set only for reviews rated 1–3 stars; 4–5 star reviews are all 0. The keyword rules are in [`analysis/review_analysis.py`](../analysis/review_analysis.py).
