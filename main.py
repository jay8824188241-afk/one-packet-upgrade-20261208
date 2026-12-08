"""One Packet, One Genius Upgrade entry writer.

The single upgrade: a spoonful of XO sauce. Its dried seafood and
chilli give a plain packet broth the layered, savoury depth of a
restaurant bowl, and any home cook can buy a jar tonight.
"""

import sys
from pathlib import Path

ENTRY = (
    "Stir in a spoonful of XO sauce and let its dried scallop, shrimp "
    "and chilli bloom in the steaming broth, coating each springy "
    "strand with briny, smoky, restaurant depth."
)

MAX_CHARS = 180


def check_gate(text: str) -> None:
    """Fail loudly if the entry would not pass the sealed gate."""
    if not text.strip():
        raise ValueError("entry is blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, gate allows {MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    check_gate(ENTRY)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
