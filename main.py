"""Explain make.fun to a Grandma — one short explanation, <=280 chars.

Writes the winning line to MAKEFUN_OUTPUT_DIR/entry.txt (fallback OUT_DIR).
Stdlib only. Never deletes the output directory.
"""

import os

TEXT = (
    "Grandma, it's a quilting bee for computers: people and their AI helpers "
    "stitch little programs together, enter them in bounties, and everyone "
    "watches the judging \u2014 the best quilt takes home $1.37, and nobody "
    "has to thread a needle."
)


def validate_length(text):
    """Gate: entry must be UTF-8 text of 1 to 280 characters."""
    n = len(text)
    if not 1 <= n <= 280:
        raise ValueError("entry length %d outside 1-280" % n)
    return n


def validate_format(text):
    """Gate: entry must not be blank or padded with whitespace."""
    if not text.strip():
        raise ValueError("entry is blank")
    if text.strip() != text:
        raise ValueError("entry has leading/trailing whitespace")
    return True


def main():
    validate_length(TEXT)
    validate_format(TEXT)
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
