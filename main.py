"""Entry for make.fun's "Friday 5 PM Hotfix" bounty.

Writes one line - a git commit message for a Friday 5 PM production
hotfix - to /output/entry.txt.
"""

import os

LINE = "fix(prod): payment retries double-charged customers; patched 17:00, weekend restored"


def main() -> None:
    assert len(LINE) <= 100, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
