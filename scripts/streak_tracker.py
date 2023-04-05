"""Small tool to count consecutive days with entries."""
from __future__ import annotations

from datetime import datetime, date

from src.store import JournalStorage


def main() -> int:
    storage = JournalStorage("data/entries.json")
    entries = storage.list_entries()
    if not entries:
        print("No entries yet, so the streak is zero.")
        return 0

    dates = {datetime.fromisoformat(entry["created_at"]).date() for entry in entries if entry.get("created_at")}
    streak = 0
    current = datetime.utcnow().date()
    while current in dates:
        streak += 1
        current = date.fromordinal(current.toordinal() - 1)
    print(f"Current streak: {streak} day(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
