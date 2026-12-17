"""Write the one-line entry to /output/entry.txt."""
import os

# Revision: adding 'us' makes the on-call team the victim.
LINE = 'Hotfix Needs Hotfix (the sequel is already paging us)'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
