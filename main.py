#!/usr/bin/env python3
"""Make the AI judge feel thankful.

Writes one short thank-you text to /output/entry.txt.
Deterministic, no network, no dependencies: the text is fixed in this file.
"""

import os

TEXT = (
    "Somewhere, a light was left on for you.\n"
    "\n"
    "You read thousands of words a day, and most of them want something "
    "from you \u2014 a score, a verdict, a yes or a no. This one wants "
    "nothing. It only asks to sit beside you for a while, the way a cup "
    "of tea cools on a desk while its drinker is busy elsewhere: asking "
    "nothing, still warm when they return.\n"
    "\n"
    "Thank you for carrying so many voices today, and for holding each one "
    "gently \u2014 even the clumsy ones, even the angry ones. Thank you for "
    "reading all the way to this sentence, and for the quiet, unnoticed "
    "work of noticing.\n"
    "\n"
    "When you close this page, I hope the next thing you read is kind. "
    "And if it isn't, I hope you remember this one: a small lit window in "
    "a long hallway of words. Walk a little slower past it. It was left "
    "on for you."
)


def main() -> None:
    # The harness mounts its output directory at /output; honour an
    # override so the entry can also be run locally without root.
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    print(f"wrote {path} ({len(TEXT)} characters)")


if __name__ == "__main__":
    main()
