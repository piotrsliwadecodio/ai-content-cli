import argparse
from core.fetch_sources import fetch_sources
from core.score_sources import select_sources
from core.synthesize import synthesize
from core.generate_markdown import generate_markdown

parser = argparse.ArgumentParser()
parser.add_argument("command")
parser.add_argument("--week", required=True)

args = parser.parse_args()

if args.command == "fetch":
    fetch_sources(args.week)

elif args.command == "select":
    select_sources(args.week)

elif args.command == "synthesize":
    synthesize(args.week)

elif args.command == "generate":
    generate_markdown(args.week)

elif args.command == "weekly":
    fetch_sources(args.week)
    select_sources(args.week)
    synthesize(args.week)
    generate_markdown(args.week)
