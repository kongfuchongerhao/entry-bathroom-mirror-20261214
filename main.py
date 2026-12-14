"""The note on the bathroom mirror.

Written the way a real person writes one at 7am: short sentences,
no pep-talk poster language, one concrete promise (dinner at
seven) and a last line that only makes sense in front of a mirror.
"""

import os
from pathlib import Path

NOTE = (
    "Hey, whatever today throws at you, dinner's at seven and "
    "I'm on your side of it. Fix the hair. Keep the face."
)

MAX_CHARS = 140  # gate: entry.txt must be 1..140 characters


def validate(note: str) -> str:
    if "\n" in note or not note.strip():
        raise ValueError("a mirror note is one line, not a letter")
    if not 1 <= len(note) <= MAX_CHARS:
        raise ValueError(f"{len(note)} chars, gate allows 1..{MAX_CHARS}")
    return note


def main() -> None:
    note = validate(NOTE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(note + "\n", encoding="utf-8")
    print(note)
    print(f"wrote {target} ({len(note)} chars, {len(note.encode())} bytes, gate {MAX_CHARS})")


if __name__ == "__main__":
    main()
