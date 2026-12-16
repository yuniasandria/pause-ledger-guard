"""Write the one-line entry to /output/entry.txt (stdlib only)."""

import os

LINE = (
    "The sleep(2) was temporary, but the payment webhook now races it "
    "on purpose \u2014 delete the pause and 40,000 checkouts a day double-charge."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
