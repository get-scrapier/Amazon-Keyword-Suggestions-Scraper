"""The one endpoint this package wraps: ``amazon-keyword-suggestion``.

It is a single record, so ``next_cursor`` is always null.

``ITEMS_KEY`` is the envelope key holding the record, taken from a live
response rather than from a schema.
"""
from __future__ import annotations

from typing import NamedTuple, Tuple

__all__ = [
    "Endpoint",
    "ENDPOINT",
    "SLUG",
    "ITEMS_KEY",
    "TERMINAL_JOB_STATUSES",
    "BULK_INPUT_KEY",
    "LOCATION_VALUES",
]


class Endpoint(NamedTuple):
    """Where to send, what to read back, and how long the server allows."""

    slug: str
    items_key: str
    timeout_sec: int
    paginated: bool


#: ``amazon-keyword-suggestion`` - Amazon Keyword Suggestions.
ENDPOINT = Endpoint(
    slug="amazon-keyword-suggestion",
    items_key="result",
    timeout_sec=90,
    paginated=False,
)

#: Convenience aliases.
SLUG = ENDPOINT.slug
ITEMS_KEY = ENDPOINT.items_key

#: Statuses a v1 job never leaves.
TERMINAL_JOB_STATUSES = frozenset({"completed", "failed", "partial"})

#: What the array of inputs is called on the v1 job form.
BULK_INPUT_KEY = "queries"

# ── accepted values, so you can validate before spending a request ────

#: ``location`` - Which Amazon marketplace to read, by country name. Defaults to the United States.
LOCATION_VALUES: Tuple[str, ...] = (
    "United States", "Australia", "Belgium", "Brazil", "Canada", "France",
    "Germany", "India", "Italy", "Japan", "Mexico", "Netherlands",
    "Poland", "Saudi Arabia", "Singapore", "Spain", "Sweden",
    "United Arab Emirates", "Turkiye", "Egypt", "United Kingdom",
)
