#!/usr/bin/env python3
"""Late Again: Funniest One-Line Excuse — deterministic entry writer."""
import os

LINE = "My smart lock updated at 3 a.m. and now thinks my fingerprint is a guest — I had to knock the PIN in Morse code to get out."

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
