"""Sharpest one-line BTC call for the make.fun bounty.

Writes the single price call the judge reads to the harness
output file.
"""

from pathlib import Path

PRICE_CALL = (
    "BTC closes Dec 11 at $51,640: Thu's 13:30 UTC Nov CPI "
    "(core 0.1% m/m vs 0.2% f/c) squeezes shorts through "
    "the $51,100 Fed-day high."
)
TARGET = Path("/output/entry.txt")


def main() -> None:
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    TARGET.write_text(PRICE_CALL + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
