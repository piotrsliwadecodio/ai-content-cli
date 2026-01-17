from pathlib import Path
from core.utils import call_llm

def generate_markdown(week):
    year, week_num = week.split("-W")
    synthesis_path = Path(f"output/synthesis/{year}/week-{week_num}/synthesis.json")
    out_dir = Path(f"output/drafts/{year}/week-{week_num}")
    out_dir.mkdir(parents=True, exist_ok=True)

    synthesis = synthesis_path.read_text(encoding="utf-8")

    prompt = f"""
Write a Markdown article for a WordPress developer blog.
Use the following synthesis:
{synthesis}
"""

    article = call_llm(prompt)

    (out_dir / "weekly-wordpress-digest.md").write_text(article, encoding="utf-8")
