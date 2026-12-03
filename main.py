"""Write the one-sentence adulthood review to /output/entry.txt."""

import os

ENTRY = (
    "Would not recommend: adulthood means paying bills, deciding dinner "
    "nightly, and feeling genuine joy when plans get cancelled."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
