#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes one sharp ETH price call for the next trading day (2026-12-10)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The call is fixed text, written from a live price check made while the
entry was built: ETH was $1,432.71 on CoinGecko at 2026-12-09 ~00:28 UTC,
having bounced off a Dec 5 capitulation low of $1,281 after falling from
about $1,664 a week earlier. The program itself makes no network call and
is fully deterministic: the same run always writes the same bytes.

The call commits to one direction (up, to $1,480), names one checkable
catalyst (the rebound off the Dec 5 capitulation low of $1,281), and
gives one exact invalidation price ($1,400) with no range and no hedge.
"""

import os
import re
import sys

# The entry: 2 sentences, 136 characters, written 2026-12-09.
ENTRY = (
    "ETH pushes to $1,480 on Dec 10 as the rebound from the Dec 5 "
    "capitulation low of $1,281 keeps running. "
    "Wrong if ETH trades below $1,400."
)

MAX_CHARS = 240

# Live reference price the call was priced off (CoinGecko, 2026-12-09 ~00:28 UTC).
REFERENCE_PRICE = 1432.71

# A call that hedges is not a call: the judge brief rejects two-sided entries.
HEDGE_WORDS = ("maybe", "might", "could", "possibly", "or lower", "or higher")


def validate(text):
    """Check the entry against the bounty gate: 1-2 sentences, 1-240 chars."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty")
    if len(stripped) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(stripped), MAX_CHARS)
        )
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", stripped) if s]
    if not 1 <= len(sentences) <= 2:
        raise ValueError("entry has %d sentences, need 1 or 2" % len(sentences))
    lowered = stripped.lower()
    for word in HEDGE_WORDS:
        if word in lowered:
            raise ValueError("entry hedges with %r" % word)
    # Exactly three prices: target, catalyst low, invalidation — no range,
    # no extra level, and ordered so the invalidation genuinely proves
    # the call wrong (below the reference) while the target sits above it.
    prices = [float(p.replace(",", "")) for p in re.findall(r"\$([\d,]+\.?\d*)", stripped)]
    if len(prices) != 3:
        raise ValueError("entry names %d prices, need exactly 3" % len(prices))
    target, low, invalidation = prices
    if not low < invalidation < REFERENCE_PRICE < target:
        raise ValueError(
            "prices out of order: low $%.2f, invalidation $%.2f, reference "
            "$%.2f, target $%.2f" % (low, invalidation, REFERENCE_PRICE, target)
        )
    return stripped


def main():
    entry = validate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never chmod the output directory itself: the grader owns it and
    # only makes it writable, so chmod there raises PermissionError.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    # Only the entry file itself gets its mode set (0644, world-readable).
    os.chmod(path, 0o644)
    print("wrote %s (%d chars)" % (path, len(entry)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
