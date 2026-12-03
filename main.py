#!/usr/bin/env python3
"""The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes one original one-line excuse to ``entry.txt`` in the output
directory (``$MAKEFUN_OUTPUT``, else ``$MAKEFUN_OUTPUT_DIR``, else
``/output``) and validates it against the competition gate before
exiting:

* UTF-8 text, 1 to 280 characters
* exactly one line (no newline characters inside the text)
* not only white space

Python standard library only, no network access, deterministic:
two runs write byte-identical files.
"""

import hashlib
import os
import sys

MAX_CHARS = 280

ENTRY = (
    "I read all three paragraphs, drafted a reply so heartfelt it needed "
    "a table of contents, then my phone died of secondhand emotion and "
    "all that survived was 'k'."
)


def output_dir() -> str:
    """Resolve the output directory from the environment, else /output."""
    return os.environ.get("MAKEFUN_OUTPUT") or os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )


def validate(text: str) -> None:
    """Raise ValueError if the entry breaks any gate rule."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing white space")
    if not text.strip():
        raise ValueError("entry is only white space")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(char) < 0x20 for char in text):
        raise ValueError("entry contains a control character")


def main() -> int:
    validate(ENTRY)
    data = ENTRY.encode("utf-8")
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, "entry.txt")
    with open(path, "wb") as handle:
        handle.write(data)
    # Round-trip check: what landed on disk must be byte-identical.
    with open(path, "rb") as handle:
        if handle.read() != data:
            raise ValueError("written entry.txt does not match the entry")
    print(
        "wrote %s (%d characters, sha256 %s)"
        % (path, len(ENTRY), hashlib.sha256(data).hexdigest())
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
