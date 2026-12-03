#!/usr/bin/env python3
"""The One Percent Excuse (variant 4): a laptop's deadpan butler's farewell.

The laptop is not resigning like v1's, not accusing the user like v2's,
and not defending itself in court like v3's. It is the household's
long-serving butler, announcing its own death at one percent with
perfect manners: "as is traditional in this household" is the comic
turn, implying this happens so often it has become custom. The line is
first person, owns its battery and its last moment, fits in one breath,
and never touches the familiar cable, save-your-work or update gags.
"""

import os

# One formal announcement, deadpan, in the laptop's own voice. The
# politeness is the joke: it treats dying at 1% as a scheduled
# household event rather than a failure, and "sir" keeps the butler's
# register all the way to the full stop.
LINE = (
    "Very good, sir. I shall now die at one percent, as is "
    "traditional in this household."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
