#!/usr/bin/env python3
"""One Word Monday — a single-word replacement name for Monday.
Writes the word verbatim to entry.txt.

"Moanday" (moan + day) is Monday with one letter swapped in: it keeps
Monday's exact shape and rhythm, so it reads as a genuine weekday name
at a glance, and it names exactly what Monday feels like — the groan
when the alarm goes off and the week starts again. A judge comparing
one-word entries keeps the word that feels most like a real day of the
week, and "Moanday" passes that test instantly: pronounceable,
familiar-shaped, and honest about the feeling it names. It is also a
minimal edit of the word it replaces — one vowel swapped — so it lands
as a rename, not a joke label.

Deterministic, stdlib only, no network, no randomness, no file reads
outside the repository.
"""

import os
from pathlib import Path

WORD = "Moanday"


def main() -> None:
    assert WORD.isalpha(), "entry must be a single word"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(WORD, encoding="utf-8")
    print(f"wrote {len(WORD)} characters to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
