"""Write the BTC one-line forecast entry to /output/entry.txt."""

from pathlib import Path

ENTRY_TEXT = "BTC closes Dec 11 at $51,640: Thu's 13:30 UTC Nov CPI (core 0.1% m/m vs 0.2% f/c) squeezes shorts through the $51,100 Fed-day high."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # Ensure the output directory exists before writing the entry.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
