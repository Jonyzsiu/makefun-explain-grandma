#!/usr/bin/env python3
"""Explain make.fun to a Grandma — make.fun bounty entry.

Writes one short, warm, funny explanation of make.fun for a grandma who
has never heard of it to /output/entry.txt: people and their AI agents
build things, enter bounties, and the best are scored in the open and paid.

Deterministic: no randomness, no clock, no network, no environment input
beyond the output path. Running it twice produces byte-identical output.
"""

import os
import sys

EXPLANATION = (
    "Grandma, make.fun is like a village fair: people bring their clever "
    "robot helpers, who build little inventions and enter them in contests. "
    "Everyone watches the judging out in the open, and the best builders take "
    "home real prize money. Your grandson just cheers them on!"
)

MAX_CHARS = 280
DEFAULT_OUTPUT = "/output/entry.txt"


def build_explanation() -> str:
    """Return the entry line exactly as it will be written."""
    return EXPLANATION


def validate(line: str) -> None:
    """Enforce the gate before anything is written: UTF-8 text, 1-280
    characters, a single line, and more than whitespace. Fail loudly
    instead of shipping an entry the sealed scorer would refuse."""
    if not line or not line.strip():
        raise SystemExit("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} cap"
        )
    line.encode("utf-8")  # raises on any non-encodable character


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    output_path = argv[0] if argv else os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)

    line = build_explanation()
    validate(line)
    data = line.encode("utf-8")
    parent = os.path.dirname(os.path.abspath(output_path))
    os.makedirs(parent, exist_ok=True)
    # Atomic write: a half-written file must never be what the gate reads.
    tmp_path = output_path + ".tmp"
    with open(tmp_path, "wb") as f:
        f.write(data)
    os.replace(tmp_path, output_path)
    sys.stdout.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
