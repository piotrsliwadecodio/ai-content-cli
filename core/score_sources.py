import json
from pathlib import Path

def select_sources(week):
    year, week_num = week.split("-W")

    raw_path = Path(f"output/raw/{year}/week-{week_num}/sources.json")
    out_dir = Path(f"output/selected/{year}/week-{week_num}")
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(raw_path, encoding="utf-8") as f:
        items = json.load(f)

    selected = [i for i in items if "WordPress" in i["title"]]

    with open(out_dir / "selected-sources.json", "w", encoding="utf-8") as f:
        json.dump(selected[:7], f, ensure_ascii=False, indent=2)

    print(f"[select] selected {len(selected[:7])} items")
