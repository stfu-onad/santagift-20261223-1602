"""Santa's excuse for the wrong gift, written to /output/entry.txt."""

import os

LINE = (
    "Ho ho hold on — the reindeer union swapped labels again, so your "
    "brother gets the socks and you get his 'World's Okayest Husband' mug."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
