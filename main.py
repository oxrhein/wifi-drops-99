"""Wi-Fi Drops at 99 Percent: The Router's One-Line Excuse.

The router speaks like a bureaucrat: the final percent is not
lost, it is being held for questioning, and it has a grievance
about being called 'almost there' for six hours.
"""

import os

ENTRY = (
    "2:13 a.m., 99% delivered. The final percent is being held for "
    "questioning — it wants to know why you called it 'almost there' "
    "for six hours."
)
MAX_CHARS = 180


def validate(text):
    """The gate is one line of 1-180 characters."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing space")
    return text


def main():
    text = validate(ENTRY)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")


if __name__ == "__main__":
    main()
