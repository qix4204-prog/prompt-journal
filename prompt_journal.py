#!/usr/bin/env python3
"""Save and search prompts and AI experiment notes.

Examples:
    python3 prompt_journal.py add --title "Summarize" --prompt "Summarize this text:" --tags writing,summary
    python3 prompt_journal.py list
    python3 prompt_journal.py search summary
"""

import argparse
import json
from datetime import datetime
from pathlib import Path

DEFAULT_FILE = Path("prompts.json")


def load_entries(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return json.loads(path.read_text(encoding="utf-8"))


def save_entries(path: Path, entries: list[dict]) -> None:
    path.write_text(
        json.dumps(entries, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )


def add_entry(args: argparse.Namespace) -> None:
    path = Path(args.file)
    entries = load_entries(path)
    entries.append(
        {
            "title": args.title,
            "prompt": args.prompt,
            "tags": [tag.strip() for tag in args.tags.split(",") if tag.strip()],
            "created_at": datetime.now().isoformat(timespec="seconds"),
        }
    )
    save_entries(path, entries)
    print(f"Saved: {args.title}")


def print_entries(entries: list[dict]) -> None:
    if not entries:
        print("No entries found.")
        return
    for entry in entries:
        tags = ", ".join(entry.get("tags", []))
        print(f"- {entry['title']} [{tags}]")
        print(f"  {entry['prompt']}")


def list_entries(args: argparse.Namespace) -> None:
    print_entries(load_entries(Path(args.file)))


def search_entries(args: argparse.Namespace) -> None:
    keyword = args.keyword.lower()
    matches = []
    for entry in load_entries(Path(args.file)):
        text = " ".join(
            [entry.get("title", ""), entry.get("prompt", ""), " ".join(entry.get("tags", []))]
        ).lower()
        if keyword in text:
            matches.append(entry)
    print_entries(matches)


def main() -> None:
    parser = argparse.ArgumentParser(description="A simple prompt journal.")
    parser.add_argument("--file", default=str(DEFAULT_FILE), help="JSON data file")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add = subparsers.add_parser("add", help="Add a prompt")
    add.add_argument("--title", required=True)
    add.add_argument("--prompt", required=True)
    add.add_argument("--tags", default="")
    add.set_defaults(func=add_entry)

    list_parser = subparsers.add_parser("list", help="List saved prompts")
    list_parser.set_defaults(func=list_entries)

    search = subparsers.add_parser("search", help="Search saved prompts")
    search.add_argument("keyword")
    search.set_defaults(func=search_entries)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
