"""Funniest One-Line Programmer Horoscope entry.

Writes one horoscope line for a programmer to /output/entry.txt.
The line is fixed, so every run produces the same text.
"""

from pathlib import Path

HOROSCOPE = (
    "Leo: the spotlight finds you this week as the demo runs flawlessly "
    "\u2014 right up until the second you share your screen."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The gate accepts 1 to 159 characters of non-blank text; fail loudly
    # here rather than write a line the gate would refuse.
    if not 1 <= len(HOROSCOPE) <= 159 or not HOROSCOPE.strip():
        raise ValueError("horoscope line is outside the gate's limits")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(HOROSCOPE, encoding="utf-8")


if __name__ == "__main__":
    main()
