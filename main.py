#!/usr/bin/env python3
"""One Star, Five Stars for the Food -- entry program.

Writes a single one-sentence, one-star review of Earth, in the voice
of an alien tourist who still compliments the food, to entry.txt in
the output directory.

The sentence is fixed and deterministic: the same text is written on
every run, so repeated runs produce byte-identical output.
"""

import os

ENTRY = (
    "One star: the gravity is rude, the locals queue for everything, "
    "and my translator gave up on small talk \u2014 but the street "
    "noodles fed all three of my stomachs, so I would crash-land again."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    # Create the output directory if missing; never delete it.
    os.makedirs(output_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 200, "entry must be 1-200 characters"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
