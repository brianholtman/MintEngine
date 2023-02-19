"""Simple entry point for LumenArchive CLI."""
from __future__ import annotations

import argparse
from typing import Sequence

from src.models import Entry
from src.store import JournalStorage


def record_entry(args: argparse.Namespace) -> int:
    entry = Entry(
        title=args.title or "Untitled session",
        content=args.content or "",
        tags=[tag.strip() for tag in (args.tags or []).split(",") if tag.strip()],
        mood=args.mood,
    )

    storage = JournalStorage("data/entries.json")
    storage.append_entry(entry)
    print("Entry recorded:")
    print(entry)
    print(f"Archived entry to {storage.storage_path}")
    return 0


def review_summary(_: argparse.Namespace) -> int:
    storage = JournalStorage("data/entries.json")
    entries = storage.list_entries()
    print(f"Reviewing {len(entries)} entries from the archive.")
    for record in entries[-3:]:
        tags = ", ".join(record.get("tags", [])) or "no tags"
        print(f"- {record.get('title', 'untitled')} @ {record.get('created_at')} ({tags})")
    return 0


def export_journal(_: argparse.Namespace) -> int:
    print("Export lands in markdown or plain text once the backend is ready.")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="LumenArchive keeps micro-journals tidy.")

    subparsers = parser.add_subparsers(dest="command")

    entry_parser = subparsers.add_parser("entry", help="Log a new journal entry.")
    entry_parser.add_argument("-t", "--title", help="Short title for the session.")
    entry_parser.add_argument("-c", "--content", help="Detailed notes or bullet list.")
    entry_parser.add_argument("-m", "--mood", default="steady", help="Mood keyword for the session.")
    entry_parser.add_argument("--tags", help="Comma-separated tags to catalog the log.")
    entry_parser.set_defaults(func=record_entry)

    subparsers.add_parser("review", help="List recent entries for a quick scan.").set_defaults(func=review_summary)
    subparsers.add_parser("export", help="Dump archive to markdown.").set_defaults(func=export_journal)

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    if not hasattr(args, "func"):
        parser.print_help()
        return 1
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
