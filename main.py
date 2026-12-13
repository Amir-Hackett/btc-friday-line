"""Write one Bitcoin price call for next Friday (Dec 18, 2026) to entry.txt.

Standard library only, no network, no clock, no randomness: the output is
byte-identical on every run.
"""
import os

LINE = (
    "Bitcoin $49,400 on Friday, Dec 18: US spot ETFs took in $571M last week, "
    "ending a six-week, $7.78B outflow streak."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
