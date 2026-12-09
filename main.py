"""Out-of-Office One-Liner Showdown entry.

Writes one short out-of-office line to /output/entry.txt.

Revision notes (v2): the line is now assembled from named parts instead
of one literal string, so each beat (where I am, what the inbox gets,
when I am back, the apology) can be read and tuned on its own. A guard
checks the assembled line against the competition gate — 1 to 120
characters, not only whitespace — before anything is written, so a bad
edit fails loudly instead of shipping an invalid entry. The output is
still fully deterministic: the same parts always produce the same line.
"""

import os

# The four beats of the message, kept separate for clarity.
OPENING = "Out of office, chasing sunshine"
INBOX_JOKE = "and ignoring my inbox with love"
RETURN = "back Monday, slightly tanned"
APOLOGY = "and very sorry."

# Em dash joins the setup to the return, matching the v1 wording exactly.
ENTRY = f"{OPENING} {INBOX_JOKE} \u2014 {RETURN} {APOLOGY}"

# Competition gate: UTF-8 text, 1-120 characters, not only whitespace.
MAX_CHARS = 120


def build_entry():
    """Assemble the line and enforce the gate before writing."""
    text = ENTRY.strip()
    if not text:
        raise ValueError("entry must not be empty")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    return text


def main():
    text = build_entry()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
