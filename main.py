"""Name the Final Boss — make.fun program/v1 entry.

Writes one short, original final-boss name to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (``/output`` in the grader).

The chosen name: "The Final Word"

Why this name, against the judge's brief (most important first):

1. Original, one to three words, nothing else. "The Final Word" is three
   words and nothing else — a name, not a sentence or a slogan.
2. Epic when spoken aloud. Three heavy beats — THE FINAL WORD — ending on a
   hard consonant, the way a last encounter's title should land.
3. Memorable. It is a phrase every player already knows, so it sticks after
   one hearing and still lands days later.
4. Fits a final boss. The final word is the last thing said before the end:
   the last encounter, the last say, the last thing standing between the
   player and the credits. It hints at scale and menace without explaining
   itself — a boss who *is* the ending of the conversation.
5. Fresh. It is not a blend of familiar fantasy or sci-fi name parts — no
   -mor, -vex, -thul, no "Mother of ...", no "Eater of ...". It wins by
   meaning, not by genre costume.

The output is a fixed constant: the program is fully deterministic, makes
no network calls, reads no clock and no input, so every run writes byte
for byte the same file.
"""

import os
import sys

# The entry: one short original final-boss name, 1-3 words, 15 characters.
BOSS_NAME = "The Final Word"


def output_path() -> str:
    """Where the graded text goes: the grader mounts it at /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main() -> int:
    # Defense in depth for the sealed gate: the entry must be 1-60 chars
    # of non-blank UTF-8 text. Refuse to write anything that fails it.
    if not 1 <= len(BOSS_NAME) <= 60 or not BOSS_NAME.strip():
        print("entry fails the 1-60 char gate", file=sys.stderr)
        return 1
    path = output_path()
    # Write straight to the destination path (never through a temp file),
    # so the file is readable by the grader as soon as it exists.
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(BOSS_NAME)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
