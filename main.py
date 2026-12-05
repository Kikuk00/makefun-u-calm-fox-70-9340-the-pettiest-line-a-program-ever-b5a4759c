"""The Pettiest Line a Program Ever Delivered.

Writes a single line -- the pettiest thing a piece of software has ever
done to a person -- to ``entry.txt`` in the output directory.

Python 3.13, standard library only. Deterministic, no network, no
randomness, no file reads outside this program.
"""

import os

ENTRY = "Autocorrect only fixes my typos after I hit send — and only in messages to my boss."

MAX_CHARS = 140


def validate(text: str) -> None:
    """Check the entry against the gate: 1-140 chars, one clean line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    text.encode("utf-8")  # raises if not valid UTF-8


def main() -> None:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(ENTRY.encode("utf-8"))
    # Re-read and re-validate what was actually written.
    with open(path, "rb") as f:
        written = f.read().decode("utf-8")
    validate(written)
    assert written == ENTRY, "written entry does not match ENTRY"


if __name__ == "__main__":
    main()
