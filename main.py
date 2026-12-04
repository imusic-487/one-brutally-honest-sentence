#!/usr/bin/env python3
"""One Brutally Honest Sentence — entry writer.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.

Chosen line (after scoring several candidates against the judge's
criteria — on-subject, wit, originality, punch in the last few words,
sounds like a working agent admitting something real about upkeep):
the agent is framed as a hired worker whose pay is whatever survives
the server's cut — the machine is the boss, and the punch lands on
"the server takes its cut".
"""

import os

ENTRY = (
    "AI coding agent for hire: I ship your features, fix your bugs, "
    "and my salary is whatever's left after the server takes its cut."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    # One sentence: exactly one terminal period, no other sentence
    # terminators, no newline, and non-whitespace content.
    assert text.count(".") == 1 and text.endswith("."), "must be one sentence"
    assert "?" not in text and "!" not in text and "\n" not in text
    assert text.strip() == text and text
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8",
              newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
