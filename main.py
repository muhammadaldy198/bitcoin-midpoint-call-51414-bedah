import os

ENTRY = (
    "$51,414 at 21:00 WIB, 5 Dec 2026. Broke $49,500 to Kraken $49,309 "
    "low, Fear 6, $716M ETF out; midpoint of $49,309-$53,518 is $51,414, "
    "near $51,916 median. Wrong below $49,309, $48,000 opens."
)


# One number, one case: range midpoint corroborated by the market median.
def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
