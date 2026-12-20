#!/usr/bin/env python3
"""Write one line: a Wi-Fi router finally confesses.

Second pass, tightened for the judge's brief: the line now lands in
one breath.  It is assembled from three beats -- the nightly crime,
the very specific grudge of a router that streamed hundreds of
movie nights without ever being asked what it wanted to watch, and
the deadpan payoff that it finally picked an ending itself -- then
checked against the bounty's form (a single line of 1 to 280
characters) before it is written, deterministically and with no
network access, to ``/output/entry.txt`` as UTF-8 text.
``MAKEFUN_OUTPUT_DIR`` may point the output at another directory
for a local run.
"""

import os
import sys

# The crime, confessed flatly: the worst moment, every single night.
CRIME = "I cut out at the twist every night on purpose"

# The grudge only this router could hold: it streamed every one of
# those movie nights and was never once treated as a viewer.
GRUDGE = (
    "400 movie nights, and you never once asked "
    "what I wanted to watch"
)

# The payoff, delivered deadpan: denied a choice of film, it took
# the one choice left to it and chose how the night ends.
PAYOFF = "so I picked the ending"


def confession() -> str:
    """Join the three beats into the router's one line."""
    return f"{CRIME}: {GRUDGE} — {PAYOFF}."


def check(line: str) -> str:
    """Refuse anything that is not one short line of text.

    The gate takes UTF-8 text of 1 to 280 characters that is not
    only white space; the brief wants one sentence, read in two
    seconds, so stray padding, tabs and line breaks all fail here
    rather than reaching the judge.
    """
    if not line.strip():
        raise ValueError("the confession is empty")
    if line != line.strip():
        raise ValueError("the confession must not be padded")
    if any(char in line for char in "\n\r\t"):
        raise ValueError("the confession must be a single line")
    if not 1 <= len(line) <= 280:
        raise ValueError(
            f"the confession is {len(line)} characters, outside 1 to 280"
        )
    return line


def main() -> int:
    text = check(confession()) + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
