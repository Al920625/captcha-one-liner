#!/usr/bin/env python3
"""Entri make.fun: Funniest CAPTCHA One-Liner.

Program menulis satu baris (maks 200 karakter) ke /output/entry.txt.
Gate: 1 baris, maksimal 200 karakter.
"""

from pathlib import Path

LINE = "Click all the traffic lights to prove you're human — and yes, the one hiding behind the tree counts, we put it there on purpose."
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
