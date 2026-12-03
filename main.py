"""Sell Sunscreen to a Vampire entry for @berkahmuse-2.

Angle: real estate. The vampire's crypt has just been listed as
"sun-drenched" and the viewing is at noon, so sunscreen stops
being a beach product and becomes the only way to attend his own
eviction in person.

Deterministic: a constant line, no input, no network, no
randomness. main() checks the gate (1-199 characters, one
non-blank line) before writing.
"""

import os
import sys
from pathlib import Path

PITCH = (
    "Vampire, buy the SPF 50 sunscreen: your landlord just listed your "
    "crypt as 'sun-drenched,' and the viewing is at noon."
)
MAX_CHARS = 199


def main() -> int:
    if not 1 <= len(PITCH) <= MAX_CHARS or not PITCH.strip():
        print(f"entry fails the gate: {len(PITCH)} chars", file=sys.stderr)
        return 1
    if "\n" in PITCH or "\r" in PITCH or PITCH != PITCH.strip():
        print("entry must be one unpadded line", file=sys.stderr)
        return 1
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_bytes(PITCH.encode("utf-8"))
    if target.read_bytes() != PITCH.encode("utf-8"):
        print("entry.txt bytes differ from the entry", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
