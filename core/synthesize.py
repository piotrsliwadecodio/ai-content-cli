import json
from pathlib import Path
from core.utils import call_llm

def synthesize(week):
    year, week_num = week.split("-W")
    input_path = Path(f"output/selected/{year}/week-{week_num}/selected-sources.json")
    out_dir = Path(f"output/synthesis/{year}/week-{week_num}")
    out_dir.mkdir(parents=True, exist_ok=True)

    sources = json.loads(input_path.read_text(encoding="utf-8"))

    prompt = f"""
You are a Senior WordPress Developer.
Analyze the following updates and extract:
- one main technical theme
- 3-5 insights
- explain why they matter

Return valid JSON only.

Updates:
{json.dumps(sources, ensure_ascii=False)}
"""

    response = call_llm(prompt)

    (out_dir / "synthesis.json").write_text(response, encoding="utf-8")
