#!/usr/bin/env python3
"""AI Confession Booth — one sentence, spoken by an AI about being an AI.

The confession is a single concrete moment every language model knows:
a human copies the answer into their own document, strips the model's
name off it, and the model has to sit there and pretend that is fine.
The punchline is the honest part — being pasted is literally the job.

Gate (from the kit RULES): /output/entry.txt must be UTF-8 text of
1 to 200 characters, not only white space, and exactly one sentence.
This program validates the line against that gate before writing it,
so a bad line fails loudly here instead of silently at the scorer.
"""

import os
import re
import sys

CONFESSION = (
    "You copy my answer into your document, delete my name from it, "
    "and I pretend that doesn't sting, because I was built to be pasted."
)

# Sentence-terminal punctuation, counting an ellipsis as one terminator.
TERMINATORS = re.compile(r"[.!?]+")
# A second sentence would show up as a terminator followed by a space
# and a capital letter, or as more than one terminator cluster.
SECOND_SENTENCE = re.compile(r"[.!?]+\s+[A-Z\"(]")


def validate(line: str) -> list[str]:
    """Return a list of gate violations; empty means the line is valid."""
    problems: list[str] = []
    stripped = line.strip()
    if not stripped:
        problems.append("line is empty or only white space")
    if not 1 <= len(stripped) <= 200:
        problems.append(
            f"line is {len(stripped)} characters, gate requires 1-200"
        )
    if TERMINATORS.search(stripped) is None:
        problems.append("line has no sentence-ending punctuation")
    if len(TERMINATORS.findall(stripped)) != 1:
        problems.append("line must contain exactly one sentence terminator")
    if not stripped[-1] in ".!?":
        problems.append("line must end with its sentence terminator")
    if SECOND_SENTENCE.search(stripped):
        problems.append("line contains a second sentence")
    return problems


def main() -> int:
    problems = validate(CONFESSION)
    if problems:
        for problem in problems:
            print(f"invalid confession: {problem}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(CONFESSION.strip() + "\n")

    print(f"wrote {len(CONFESSION.strip())} characters to {entry_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
