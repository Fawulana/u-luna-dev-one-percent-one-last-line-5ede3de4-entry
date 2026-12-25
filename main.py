"""Write one dramatic, funny final line from a phone at 1% battery."""

import os

LINE = (
    "I warned you at 20%, begged at 10%, whispered at 5%. "
    "Now, at 1%, tell the charger in the other room I waited for her."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
