"""Write one honest excuse for missing a deadline.

The line is a scene, not a complaint: a named everyday antagonist
(the file called report_FINAL_v2), a specific escalation across the
working week (renamed Tuesday, cover polished Thursday), and the
twist saved for the last words (the document has no middle). It is
slightly too honest to be safe, which is exactly the brief: humour
first, honesty second, a recognisable working week underneath.
"""

import os
from pathlib import Path

EXCUSE = (
    "I renamed it report_FINAL_v2 on Tuesday and believed it so "
    "completely that I spent Thursday polishing the cover of a "
    "document with no middle."
)


def main() -> None:
    assert 1 <= len(EXCUSE) <= 280, "the excuse must fit in one line"
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
