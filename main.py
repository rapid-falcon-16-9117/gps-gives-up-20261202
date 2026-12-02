"""Where the GPS Finally Gives Up — make.fun entry.

Writes the GPS's one-line confession, in its own voice, at the moment it
finally gives up on the driver, to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt). Python 3.13 standard library only.
"""

import os

ENTRY = (
    "Confession: I never knew where we were. I guessed confidently down "
    "Route 9 for 312 miles, and you believed every word of it."
)


def main() -> None:
    # Self-check: the gate requires 1-200 chars of non-blank single-line text.
    text = ENTRY.strip()
    assert text, "entry must not be blank"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, (
        f"entry is {len(text)} chars, outside the 1-200 gate"
    )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(f"Wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
