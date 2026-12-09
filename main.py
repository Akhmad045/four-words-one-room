#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Entry for the make.fun bounty
https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50

Writes one line of direct speech, with one sentence of context before it,
to /output/entry.txt. The line is a sentence actually said out loud to a
room and immediately regretted: office gossip about the manager, cut off
mid-sentence by the dawning horror that he is standing right behind the
speaker. The regret is in the line itself ("oh God ... isn't he"), not
explained by the context, which only sets the room.

Python 3.13, standard library only. Deterministic: the same bytes every run.
"""

import os

ENTRY = (
    "At my desk, I was gossiping about my manager.\n"
    "He's the worst manager I've ever had \u2014 "
    "oh God, he's right behind me, isn't he."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
