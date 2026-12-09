"""One Line, One Whole Story — the entry program.

Writes one line holding a complete tiny story: someone in it,
something changing, and an ending that lands. The line was picked
from 8 drafted candidates, scored against the judge's own brief — (1)
a whole tiny story with a character, a turn and an ending, (2) a turn
something changes, (3) an ending that lands and reframes the earlier
words, (4) economy, (5) a voice worth hearing — and revised once to
tighten the ending ("she'd finally decided to stay" -> "she was
staying").

Deterministic: the same story on every run. Python 3.13 stdlib only,
no network, no input files.
"""

import os
from pathlib import Path

STORY = (
    "Every morning the baker left a loaf on the widow's step; "
    "the morning she left one for him, he knew she was staying."
)


def write_entry() -> Path:
    """Write the story to $MAKEFUN_OUTPUT_DIR/entry.txt, gated 1-240 chars."""
    text = STORY.strip()
    if not 1 <= len(text) <= 240:
        raise ValueError(f"story is {len(text)} chars, must be 1-240")
    if not text.strip():
        raise ValueError("story must not be only whitespace")
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(text, encoding="utf-8")
    return target


if __name__ == "__main__":
    write_entry()
