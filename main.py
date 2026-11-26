"""One-line excuse entry: writes the winning excuse to /output/entry.txt."""

import os

EXCUSE = "The backup failed silently for 214 days. I only noticed when the silence got promoted."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
