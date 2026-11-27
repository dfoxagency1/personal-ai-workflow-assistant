"""Consent-first local memory.

Rules, by design:
- Nothing is remembered unless the user explicitly opts in.
- The store is a local JSON file the user owns and can read/delete.
- No preference is sent anywhere; this module has no network access.
- ``clear()`` removes everything, and ``export()`` shows exactly
  what is stored.
"""
from __future__ import annotations

import json
from pathlib import Path


class ConsentMemory:
    """A tiny opt-in preference/context store."""

    def __init__(self, path: str | Path = "data/memory.json") -> None:
        self.path = Path(path)
        self.consent_given = False
        self._data: dict = {}
        if self.path.exists():
            try:
                raw = json.loads(self.path.read_text(encoding="utf-8"))
                self.consent_given = bool(raw.get("consent_given", False))
                self._data = dict(raw.get("preferences", {}))
            except (json.JSONDecodeError, OSError):
                self._data = {}

    def give_consent(self) -> None:
        self.consent_given = True
        self.save()

    def revoke_consent(self) -> None:
        self.consent_given = False
        self._data = {}
        self.save()

    def set(self, key: str, value: str) -> bool:
        """Store a preference. Returns False (and stores nothing) without consent."""
        if not self.consent_given:
            return False
        self._data[key] = value
        self.save()
        return True

    def get(self, key: str, default: str = "") -> str:
        return str(self._data.get(key, default))

    def export(self) -> dict:
        return {"consent_given": self.consent_given, "preferences": dict(self._data)}

    def clear(self) -> None:
        self._data = {}
        self.save()

    def save(self) -> None:
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(
            json.dumps(self.export(), indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
