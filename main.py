"""One-line office joke entry for make.fun.

Writes a single original one-line joke about office life to
/output/entry.txt (UTF-8, one line, at most 200 characters).
"""

import os

ENTRY = (
    "My manager moved our 9 a.m. standup to 6:45 a.m. for the Singapore "
    "team, and now the office coffee machine filed a grievance with HR."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
