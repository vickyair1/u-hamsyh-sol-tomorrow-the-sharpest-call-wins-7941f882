#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins.

Writes one two-sentence SOL price call to /output/entry.txt: a tight
range for tomorrow's close, the flow/level thesis behind it, and the
4h-close level that invalidates it. Deterministic, standard library
only, no network.
"""

import os
import re

ENTRY = (
    "SOL closes tomorrow at $64.50-$66.00: BTC's $716M ETF outflow and "
    "zero SOL ETF flow leave no bid after the $69.90 rejection, and "
    "thin Saturday liquidity drifts it toward the $62.31 flush low. "
    "A 4h close above $69.90 invalidates the call."
)
MAX_CHARS = 300


def sentence_count(text: str) -> int:
    """Count sentence terminators, ignoring decimal points in prices."""
    return len(re.findall(r"(?<!\d)[.!?](?!\d)", text))


def validate_entry(entry: str) -> None:
    """Fail loudly if the text would miss this bounty's sealed gate."""
    # Gate: UTF-8 text of 1 to 300 characters, not only whitespace.
    # Brief: one or two sentences carrying a concrete SOL price call
    # for tomorrow, a market thesis and an invalidation level.
    assert 1 <= len(entry) <= MAX_CHARS, "entry must be 1-300 characters"
    assert entry.strip() == entry and entry.strip(), "entry must be clean text"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert 1 <= sentence_count(entry) <= 2, "entry must be one or two sentences"
    assert "SOL" in entry and "tomorrow" in entry, "entry must call SOL tomorrow"
    assert entry.count("$") >= 3, "entry needs forecast, level and invalidation"
    entry.encode("utf-8")


def main() -> None:
    validate_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
