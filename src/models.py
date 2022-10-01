"""Domain models shared across LumenArchive modules."""
from __future__ import annotations

import datetime
from dataclasses import dataclass, field
from typing import Sequence


@dataclass
class Entry:
    title: str
    content: str
    tags: Sequence[str] = field(default_factory=list)
    mood: str = "steady"
    created_at: datetime.datetime = field(default_factory=datetime.datetime.utcnow)
