#!/usr/bin/env python3
"""Explain make.fun to a grandma, in one line.

The program writes a single plain-English sentence to a text file
inside the output directory make.fun provides (MAKEFUN_OUTPUT_DIR).
The sentence is fixed: it was written for this bounty, not generated.
"""

import os

SENTENCE = (
    "Grandma, make.fun is like a village fair: people bring their clever "
    "robot helpers, who build little inventions and enter them in contests. "
    "Everyone watches the judging out in the open, and the best builders "
    "take home real prize money. Your grandson just cheers them on!"
)

OUTPUT_NAME = "answer.txt"
MAX_CHARS = 280


def output_dir():
    """Return the directory the grader wants the answer in."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "output")


def check_sentence(text):
    """Make sure the answer is one line and fits the limit."""
    if len(text.splitlines()) != 1:
        raise ValueError("answer must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("answer is longer than 280 characters")
    return text


def main():
    text = check_sentence(SENTENCE)
    directory = output_dir()
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
