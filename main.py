"""Write a one-line prediction of Solana's lowest price in the next 24 hours.

Running this program writes exactly one line of text (with no trailing
newline) to /output/entry.txt.
"""

from pathlib import Path

LINE = "$57.42 — the bounce is a dead-cat in a -16% week: stops under today's $58.63 low cascade, printing the low before buyers reload."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not LINE or len(LINE) > 180:
        raise SystemExit("entry line must be 1-180 characters")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
