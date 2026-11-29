"""Tiny helpers for parsing expense amounts from pasted text."""

from __future__ import annotations

import re

CURRENCY_RE = re.compile(r"^\s*(-?)\s*\$?\s*(\d[\d,]*)(?:\.(\d{1,2}))?\s*$")


def parse_amount(raw: str) -> float:
    """Return the numeric value of a currency string such as '$1,234.56'.

    Raises ValueError when the input is not a recognised amount.
    """
    match = CURRENCY_RE.match(raw)
    if not match:
        raise ValueError(f"not a valid amount: {raw!r}")
    sign, whole, cents = match.groups()
    value = float(whole.replace(",", ""))
    if cents:
        value += float(f"0.{cents}")
    if sign:
        value = -value
    return round(value, 2)
