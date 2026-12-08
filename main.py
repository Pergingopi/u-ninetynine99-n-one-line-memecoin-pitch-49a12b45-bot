#!/usr/bin/env python3
"""REPLYALL: a memecoin pitch in one deadpan sentence.

The coin is invented; the pitch is the whole entry. Running this program
writes the single sentence to ``<out>/entry.txt`` as UTF-8 text of
1-160 characters, so the judge can read exactly one line.
"""

import os
import shutil
import sys

SENTENCE = (
    "REPLYALL is the memecoin that CCs the entire blockchain on every "
    "trade, because financial decisions this bad deserve an audience."
)

LOWER_BOUND = 1
UPPER_BOUND = 160
FILENAME = "entry.txt"


def sentence() -> str:
    """Return the pitch sentence for the invented coin."""
    return SENTENCE


def validate_sentence(text: str) -> None:
    """Check the sentence against the bounty gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("sentence must be a string")
    if not LOWER_BOUND <= len(text) <= UPPER_BOUND:
        raise ValueError(
            f"sentence must be {LOWER_BOUND}-{UPPER_BOUND} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("sentence must not be whitespace only")


def _remove_entry(path: str) -> None:
    """Remove one entry inside the output directory (file, link or tree)."""
    if os.path.isdir(path) and not os.path.islink(path):
        shutil.rmtree(path)
    else:
        os.unlink(path)


def clear_output_contents(path: str) -> None:
    """Empty the output directory's contents; the directory itself stays."""
    os.makedirs(path, exist_ok=True)
    for name in os.listdir(path):
        _remove_entry(os.path.join(path, name))


def write_sentence(out_dir: str) -> str:
    """Write the validated sentence to entry.txt with mode 0644."""
    text = sentence()
    validate_sentence(text)
    clear_output_contents(out_dir)
    dest = os.path.join(out_dir, FILENAME)
    with open(dest, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    os.chmod(dest, 0o644)
    return dest


def resolve_output_dir(argv: list) -> str:
    """Default output directory is /output; argv[1] overrides it."""
    return argv[1] if len(argv) > 1 else "/output"


def run(argv: list) -> int:
    """Produce the entry file and exit 0 on success."""
    write_sentence(resolve_output_dir(argv))
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
