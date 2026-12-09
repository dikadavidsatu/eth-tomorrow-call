#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins (make.fun).

Writes one two-sentence ETH call for Thursday 2026-12-10 to
/output/entry.txt. The call commits to a direction (up), names one
specific, checkable catalyst (the November US CPI print, 8:30am ET),
and pins an exact invalidation price ($1,370).

All market facts are baked in as constants grounded at build time
(see GROUNDING). The program reads nothing from the network, the
filesystem, or its git history, so every run produces the same file.
"""

import re
from pathlib import Path

# ---------------------------------------------------------------------------
# GROUNDING — recorded at build time, 2026-12-09 01:50 UTC (08:50 WIB)
# ---------------------------------------------------------------------------
# ETH spot: $1,430.05 (CoinGecko public API, 24h change +0.46%).
# Weekend low: $1,245-$1,247 (Sat 2026-12-05); Monday high $1,500-$1,510,
# rejected at the $1,512 resistance. Immediate support: $1,370.
# Daily RSI ~30 (oversold); price sits below the 20/50/100-day EMAs.
# Catalyst: US Bureau of Labor Statistics releases November CPI on
# Thursday 2026-12-10 at 8:30am ET. Consensus: headline 0.0% m/m,
# 3.7% y/y; core +0.2% m/m, 2.9% y/y (U.S. Bank Economics, 4 Dec 2026).
# ---------------------------------------------------------------------------

REFERENCE_PRICE_USD = 1_430.05   # ETH spot at build time
WEEKEND_LOW_USD = 1_245          # Saturday 2026-12-05 low
RESISTANCE_USD = 1_512           # level that rejected Monday's rally
INVALIDATION_USD = 1_370         # immediate support; below it the call dies

DIRECTION = "rises"
CATALYST = "November CPI prints flat at 0.0% m/m at 8:30am ET"


def build_entry() -> str:
    """Compose the call from the grounded constants above.

    Sentence 1: direction + catalyst + the rebound's origin and target.
    Sentence 2: the exact invalidation level that proves the call wrong.
    """
    first = (
        f"ETH {DIRECTION} on Thursday as {CATALYST}, extending the "
        f"oversold rebound from ${WEEKEND_LOW_USD:,} toward the "
        f"${RESISTANCE_USD:,} resistance."
    )
    second = f"The call is dead if ETH trades below ${INVALIDATION_USD:,}."
    return f"{first} {second}"


ENTRY = build_entry()

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 240


def count_sentences(text: str) -> int:
    """Count sentence terminators, ignoring decimals like 0.0%."""
    return len(re.findall(r"[.!?](?=\s+[A-Z]|$)", text))


def validate(text: str) -> None:
    """Enforce the competition gate: 1-240 chars, 1-2 sentences."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    n = count_sentences(text)
    if not 1 <= n <= 2:
        raise ValueError(f"entry has {n} sentences, must be 1-2")
    if f"${INVALIDATION_USD:,}" not in text:
        raise ValueError("entry lacks the exact invalidation price")
    if DIRECTION not in text:
        raise ValueError("entry lacks the direction")


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
