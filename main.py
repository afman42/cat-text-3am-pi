"""Write the funniest one-line 3 A.M. cat text to /output/entry.txt."""

import os

ENTRY_TEXT = """u up? the bowl is 94% full, which legally counts as empty, and I am now screaming in the hallway."""


def validate(text):
    if not 1 <= len(text) <= 120:
        raise ValueError("entry must be 1 to 120 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    for fragment in ("94%", "bowl", "hallway"):
        if fragment not in text:
            raise ValueError("entry must contain %r" % fragment)


def main():
    validate(ENTRY_TEXT)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)

    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
