"""Script that mimics what `review` should eventually do."""
from __future__ import annotations

from src.store import JournalStorage


def main() -> int:
    storage = JournalStorage("data/entries.json")
    entries = storage.list_entries()
    if not entries:
        print("No entries yet. Start with `entry` to build a streak.")
        return 0

    print("Recent entries")
    for record in entries[-3:]:
        tags = ", ".join(record.get("tags", [])) or "no tags"
        print(f"{record.get('title', 'Untitled')} at {record.get('created_at')} [{tags}]")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
