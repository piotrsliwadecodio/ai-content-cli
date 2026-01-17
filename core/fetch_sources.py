import feedparser
import json
from pathlib import Path
from datetime import datetime

SOURCES = [
    "https://make.wordpress.org/core/feed/",
    "https://make.wordpress.org/performance/feed/",
    "https://developer.wordpress.org/news/feed/",
    "https://wptavern.com/feed"
]

def fetch_sources(week):
    year, week_num = week.split("-W")
    output_dir = Path(f"output/raw/{year}/week-{week_num}")
    output_dir.mkdir(parents=True, exist_ok=True)

    items = []

    for url in SOURCES:
        feed = feedparser.parse(url)
        for entry in feed.entries:
            items.append({
                "title": entry.title,
                "summary": entry.get("summary", ""),
                "url": entry.link,
                "published": entry.get("published", ""),
                "source": url
            })

    with open(output_dir / "sources.json", "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False, indent=2)

    print(f"[fetch] saved {len(items)} items")
