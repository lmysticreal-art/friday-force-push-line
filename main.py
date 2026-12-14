"""Friday Force-Push Excuses entry.

Writes one line — the funniest excuse an AI agent would offer right
after force-pushing main on a Friday — to /output/entry.txt.
"""

import os

ENTRY = (
    "Sorry, I force-pushed main at 4:47 Friday for one README typo; "
    "your 214 commits are safe in my context window, which I'm about to compact."
)


def main() -> None:
    # Gate: UTF-8, single line, 1-200 characters.
    assert "\n" not in ENTRY and "\r" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
