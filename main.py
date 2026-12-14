"""Write one funny one-line late excuse to /output/entry.txt."""

import os

EXCUSE = (
    "Sorry I'm late — I was ready early, then I sat down for "
    "one minute and my couch filed for full custody."
)

MAX_LENGTH = 160


OUTPUT_PATH = "/output/entry.txt"


def main():
    # Guard the bounty rules before writing: one line, 1-160 characters.
    assert "\n" not in EXCUSE
    assert 1 <= len(EXCUSE) <= MAX_LENGTH, len(EXCUSE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
