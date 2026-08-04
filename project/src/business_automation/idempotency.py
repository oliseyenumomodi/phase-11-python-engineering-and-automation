from __future__ import annotations

from dataclasses import dataclass

@dataclass(frozen=True, slots=True)
class StoredResult:
    fingerprint: str
    response: dict[str, object]

class IdempotencyStore:
    def __init__(self) -> None:
        self._items: dict[str, StoredResult] = {}

    def resolve(self, key: str, fingerprint: str) -> dict[str, object] | None:
        stored = self._items.get(key)
        if stored is None:
            return None
        if stored.fingerprint != fingerprint:
            raise ValueError("Idempotency key was reused with different input.")
        return dict(stored.response)

    def save(self, key: str, fingerprint: str, response: dict[str, object]) -> dict[str, object]:
        self._items[key] = StoredResult(fingerprint, dict(response))
        return dict(response)
