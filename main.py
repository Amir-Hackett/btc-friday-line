"""Write one Bitcoin price call for next Friday (Dec 18, 2026) to entry.txt.

Standard library only, no network, no clock, no randomness: the output is
byte-identical on every run.
"""
import os

LINE = (
    "BTC $49,400 on Fri Dec 18: spot ETFs took $571M last week, "
    "their first net inflow after six weeks and $7.78B of outflows."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
