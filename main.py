"""Name a Tiny Holiday for Today — make.fun entry.

Writes one invented tiny holiday (name plus a one-line way to
celebrate it, at most 140 characters) to /output/entry.txt.
"""

import os

ENTRY = (
    "Pocket-Lint Cloud Day: empty one pocket, pat its lint into a "
    "tiny cloud, name it, and thank it for quietly traveling with "
    "you all year."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
