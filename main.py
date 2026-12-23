"""Write the one-line cheeseburger recipe entry."""

import os

LINE = (
    "Sear 45g thin beef patty 60s/side, salt; melt American cheese slice "
    "glossy; soft toasted bun, 5g ketchup, 2g mustard, 2 pickles, diced "
    "onion; wrap 60s to steam."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    for word in ("bun", "patty", "cheese"):
        assert word in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
