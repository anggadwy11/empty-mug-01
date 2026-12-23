"""Write the empty mug's 3 PM text message to /output/entry.txt.

One line, 135 characters: the mug guilt-trips its drinker for refilling
everyone else's cup, then begs for its own refill before the water bottle
wins again.
"""

import os

LINE = (
    "u up? it's 3pm, i'm empty, and you refilled everyone else's cup today. "
    "refill me before you betray us both with the water bottle again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
