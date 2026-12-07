"""Review theme analysis for the instant house-help teardown.

Two modes:

  1. Tag raw reviews (you supply the CSV; review text is not stored in this repo):
       python analysis/review_analysis.py tag raw_reviews.csv data/review_theme_tags.csv
     raw_reviews.csv needs the columns: review_id, date, stars, text

  2. Summarise the tagged data and redraw the chart:
       python analysis/review_analysis.py summary data/review_theme_tags.csv

Tagging is keyword-based and multi-label: one review can count under several
themes. Only reviews rated 1-3 stars are tagged. Counts are approximate.
"""

import csv
import re
import sys
from collections import Counter

# Theme -> keyword pattern. The same rules produced data/review_theme_tags.csv.
THEMES = {
    "no_slots": r"slot|sold out|not available|unavailable|no availab|availability",
    "pack_expired": r"pack|pass|wallet|expir|validity|voucher|offer",
    "cancel_noshow_late": r"cancel|no one came|nobody|didn.?t (come|arrive)|did not (come|arrive)"
                          r"|not arrive|no.?show|late|waited|wait",
    "work_quality": r"slow|train|quality|half|not clean|properly|skill|unfinished|time ?pass"
                    r"|kill time|waste time",
    "support": r"customer care|support|chat|helpline|no (contact|number)|refund",
    "price": r"price|rate|charg|hike|expensive|costly|gst|double|₹|rs\.?\s?\d",
    "pro_behaviour": r"rude|argu|behav|stole|theft|rating|5.?star|phone",
    "service_area": r"location|address|servic(e)?able|not live|area",
    "same_pro": r"favou?rite|same (expert|maid|help|person)|change (the )?(expert|help|maid)|regular",
}

LABELS = {
    "support": "Customer support (no phone line, slow chat, refunds)",
    "no_slots": "No slots available",
    "cancel_noshow_late": "Cancellation, no-show or lateness",
    "pack_expired": "Prepaid pack or pass expired unused",
    "price": "Price changes or misleading offers",
    "work_quality": "Work quality or slow work",
    "pro_behaviour": "Pro behaviour (rating pressure, rudeness)",
    "service_area": "Service area or address problems",
    "same_pro": "Can't get the same Pro again",
}

PATTERNS = {k: re.compile(v, re.IGNORECASE) for k, v in THEMES.items()}


def tag(raw_path, out_path):
    with open(raw_path, newline="", encoding="utf-8") as f:
        reviews = list(csv.DictReader(f))
    with open(out_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["review_id", "date", "stars", *THEMES])
        for r in reviews:
            low = int(r["stars"]) <= 3
            flags = [int(low and bool(p.search(r["text"]))) for p in PATTERNS.values()]
            w.writerow([r["review_id"], r["date"], r["stars"], *flags])
    print(f"Tagged {len(reviews)} reviews -> {out_path}")


def summary(tags_path, chart_path="assets/complaint_themes.png"):
    with open(tags_path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    stars = Counter(r["stars"] for r in rows)
    low = [r for r in rows if int(r["stars"]) <= 3]
    counts = {k: sum(int(r[k]) for r in low) for k in THEMES}
    ranked = sorted(counts.items(), key=lambda kv: kv[1], reverse=True)

    dates = sorted(r["date"] for r in rows)
    print(f"Reviews: {len(rows)} ({dates[0]} to {dates[-1]}); rated 1-3 stars: {len(low)}")
    print("Star mix:", {s: stars[s] for s in sorted(stars)})
    print(f"\n{'Theme':<55}{'Reviews':>8}{'Share':>8}")
    for k, n in ranked:
        print(f"{LABELS[k]:<55}{n:>8}{n / len(low):>8.0%}")

    try:
        import matplotlib.pyplot as plt
    except ImportError:
        print("\nmatplotlib not installed; skipping the chart.")
        return

    ink, quiet, bar, grid = "#191919", "#666666", "#257de0", "#e5e5e5"
    names = [LABELS[k] for k, _ in ranked][::-1]
    shares = [n / len(low) * 100 for _, n in ranked][::-1]

    fig, ax = plt.subplots(figsize=(9, 5), dpi=200)
    supply = {"no_slots", "cancel_noshow_late", "pack_expired"}
    colors = [bar if k in supply else "#b3b3b3" for k, _ in ranked][::-1]
    bars = ax.barh(names, shares, color=colors, height=0.62)
    for b, (_, n), s in zip(bars, ranked[::-1], shares):
        ax.text(b.get_width() + 0.8, b.get_y() + b.get_height() / 2,
                f"{s:.0f}%  ({n})", va="center", fontsize=9, color=ink)
    ax.set_xlim(0, 50)
    ax.xaxis.grid(True, color=grid, linewidth=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right", "left"):
        ax.spines[side].set_visible(False)
    ax.spines["bottom"].set_color(grid)
    ax.tick_params(axis="y", length=0, labelsize=9.5, colors=ink)
    ax.tick_params(axis="x", colors=quiet, labelsize=8.5)
    ax.set_xlabel("Share of low-star reviews (%)", color=quiet, fontsize=9)
    fig.tight_layout(rect=(0, 0, 1, 0.88))
    fig.text(0.02, 0.96, "Three of the top four complaints are supply failures (blue)",
             ha="left", fontsize=13, fontweight="bold", color=ink)
    fig.text(0.02, 0.915, f"{len(low)} Play Store reviews rated 1-3 stars, {dates[0]} to {dates[-1]}. "
             "A review can count under several themes.", ha="left", fontsize=9, color=quiet)
    fig.savefig(chart_path, facecolor="white")
    print(f"\nChart saved -> {chart_path}")


if __name__ == "__main__":
    if len(sys.argv) >= 4 and sys.argv[1] == "tag":
        tag(sys.argv[2], sys.argv[3])
    elif len(sys.argv) >= 3 and sys.argv[1] == "summary":
        summary(sys.argv[2])
    else:
        print(__doc__)
