"""One sentence that makes a stranger smile.

Writes the entry to /output/entry.txt (program/v1 harness).
"""

import os

ENTRY = "You look like someone who just found money in an old coat pocket \u2014 keep that smile, stranger, you're making the whole street richer."


def validate_entry(text):
    assert 1 <= len(text) <= 280, f"entry must be 1-280 chars, got {len(text)}"
    assert text.count(".") == 1 and text.endswith("."), "entry must be one sentence"
    assert "http" not in text and "0x" not in text, "no links or wallet addresses"
    return text


def main():
    text = validate_entry(ENTRY.strip())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
