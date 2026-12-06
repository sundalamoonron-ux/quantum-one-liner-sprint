"""Quantum One-Liner Sprint — entry.

Writes one funny line, spoken by a quantum computer, to /output/entry.txt.
Gate: UTF-8 text, 1-280 characters, not only whitespace.
Verified locally: the line is 124 characters, one line, no trailing newline.
"""

import os

LINE = (
    "I asked the quantum computer for one clear answer. "
    "It gave me every answer at once, "
    "then charged me for the one I looked at."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "line must be 1-280 characters"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
