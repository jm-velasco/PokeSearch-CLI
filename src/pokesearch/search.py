"""Search logic. Replace the placeholder data with a real source (e.g. an API or local file)."""

from __future__ import annotations

SAMPLE_DATA = ["bulbasaur", "charmander", "squirtle", "pikachu", "eevee"]


def search(query: str, data: list[str] | None = None) -> list[str]:
    """Return entries containing `query` (case-insensitive)."""
    q = query.strip().lower()
    return [name for name in (data or SAMPLE_DATA) if q in name]
