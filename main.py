"""Write the cat-name one-liner to the output directory.

The entry is a single line of plain text: the cat's name and the real
reason behind it, 1 to 280 characters.
"""

import os

LINE = (
    "Socks, because 31 guests have left this house one sock short "
    "since 2024, and the drawer by the door holds all 31 of them, "
    "none of them mine."
)

MAX_CHARS = 280  # the sealed gate: entry.txt must be 1 to 280 chars


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"line is {len(text)} chars"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
