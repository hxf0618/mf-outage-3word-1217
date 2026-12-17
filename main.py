"""Write the three-word outage alert to /output/entry.txt.

Format confirmed from the kit rules: a single line of at most 140
characters - a three-word production outage alert followed by a brief
parenthetical reason. The alert itself is exactly three words; the
parenthetical lands the sequel joke.
"""

import os

# Revision: adding "us" makes the on-call team the sequel's victim.
LINE = "Hotfix Needs Hotfix (the sequel is already paging us)"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
