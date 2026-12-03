#!/usr/bin/env python3
"""Write the competition entry: one line, a late-for-work excuse.

Deterministic: no network, no randomness, no clock. The text is a
constant written to $OUTPUT_DIR/entry.txt (default /output).
"""

import os
import stat

ENTRY = (
    "Sorry I'm late \u2014 my cat walked across my laptop and resigned "
    "for me, so I spent the morning un-firing myself."
)


def main() -> None:
    # Gate self-check: UTF-8 text, 1-120 characters, not only whitespace,
    # exactly one line.
    text = ENTRY
    assert text == text.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(text) <= 120, f"entry length {len(text)} outside 1-120"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text.strip(), "entry must not be only whitespace"
    data = text.encode("utf-8")

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Write-back verification: the file on disk must be byte-identical
    # to the entry, so a truncated or re-encoded write fails loudly
    # here instead of silently submitting a corrupted excuse.
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise AssertionError(
            f"entry.txt mismatch: wrote {len(data)} bytes, read back {len(written)}"
        )
    if written.decode("utf-8") != text:
        raise AssertionError("entry.txt does not round-trip as UTF-8 text")


if __name__ == "__main__":
    main()
