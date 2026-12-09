"""Deterministic one-line prediction for Solana's lowest price.

The call is anchored to the levels SOL was actually trading at when this
entry was built (9 Dec 2026): spot near $59, a 24-hour range of
$58.54-$61.14, down about 15% on the week, with a $56.49 wick low
printed on 6 Dec. The predicted low sits below the repeatedly tested
$58.54 floor and halfway toward that wick: a stop-flush through triple
support, not a capitulation to the wick itself. No network, clock, or
randomness is used, so every run writes the identical line.
"""

from pathlib import Path

# Spot and range observed at build time, kept as named constants so the
# arithmetic behind the call is auditable rather than a magic number.
SPOT_USD = 59.28
RANGE_LOW_USD = 58.54
RANGE_HIGH_USD = 61.14
WICK_LOW_USD = 56.49  # 6 Dec intraday wick
WEEKLY_CHANGE_PCT = -15

# A flush through the $58.54 floor that retraces half the distance to
# the 6 Dec wick: (58.54 + 56.49) / 2 = 57.515, rounded down a touch
# for the overshoot a stop cascade adds.
PREDICTED_LOW_USD = round((RANGE_LOW_USD + WICK_LOW_USD) / 2 - 0.10, 2)


def entry_line() -> str:
    """Return the single prediction line, within the 180-character gate."""
    line = (
        f"${PREDICTED_LOW_USD:.2f} — SOL's next-24h low, no bounce first: "
        f"rejected at ${RANGE_HIGH_USD:.2f}, down {abs(WEEKLY_CHANGE_PCT)}% "
        f"on the week, it cracks the ${RANGE_LOW_USD:.2f} triple floor and "
        f"stops flush halfway to Dec 6's ${WICK_LOW_USD:.2f} wick."
    )
    assert 1 <= len(line) <= 180, len(line)
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry_line() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
