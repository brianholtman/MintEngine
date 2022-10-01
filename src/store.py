"""Entry storage helpers for LumenArchive."""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from src.models import Entry


class JournalStorage:
    """A quick JSON-backed archive for LumenArchive."""

    def __init__(self, storage_path: Path | str):
        self.storage_path = Path(storage_path)
        self.storage_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.storage_path.exists():
            self.storage_path.write_text("[]")

    def append_entry(self, entry: Entry) -> None:
        entries = self._read_entries()
        entries.append(self._serialize(entry))
        self.storage_path.write_text(json.dumps(entries, indent=2))

    def list_entries(self) -> list[dict]:
        return self._read_entries()

    def _read_entries(self) -> list[dict]:
        raw = self.storage_path.read_text()
        if not raw.strip():
            return []
        data = json.loads(raw)
        return data if isinstance(data, list) else []

    @staticmethod
    def _serialize(entry: Entry) -> dict:
        payload = asdict(entry)
        payload["created_at"] = entry.created_at.isoformat()
        return payload
