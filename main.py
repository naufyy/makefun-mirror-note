"""Bathroom-mirror note entry: writes one short note to /output/entry.txt.

The note is a single line (94 chars), inside the competition's 1-140
character gate, written verbatim so the graded file is byte-identical
to the judged text.
"""

import os

TEXT = "If you can read this, the shower was too hot again. The mirror forgives you. I do too, mostly."

OUTPUT_PATH = "/output/entry.txt"


def main():
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
