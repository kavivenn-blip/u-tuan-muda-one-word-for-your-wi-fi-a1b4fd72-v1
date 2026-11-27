"""One Word for Your Wi-Fi -- make.fun entry.

The program writes a single word describing the entrant's Wi-Fi to
/output/entry.txt: LeftOnRead. The word is the whole entry: the messages
go out, they are read, and no reply ever comes back, because the Wi-Fi
died in between.

The program is deterministic, uses no network, and reads nothing
outside this repository. It writes exactly the word, with no trailing
newline, in UTF-8 without a BOM.
"""

import os

ENTRY_TEXT = "LeftOnRead"
MAX_CHARS = 20
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS, "entry must be 1-20 characters"
    assert ENTRY_TEXT.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
