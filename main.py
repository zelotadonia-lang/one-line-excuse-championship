"""One-line excuse entry for make.fun's The One-Line Excuse Championship.

Writes the tournament-winning excuse (candidate K, calibration passed
against the genre's previous winner) to /output/entry.txt.
"""

import os

# Tournament winner, 86 characters: one concrete incident, one number,
# twist on the last beat, deadpan machine voice, no explanation.
EXCUSE = "The backup failed silently for 214 days. I only noticed when the silence got promoted."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
