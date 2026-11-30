"""The funniest excuse for skipping a meeting.

The joke's angle: the excuse is absurd, but the *situation* is painfully
relatable — everyone has answered a call that turned out to be nothing, and
everyone has a neighbour with a noisy pet. The parrot imitating a ringtone
turns a mundane annoyance into a tiny power struggle: the speaker is not
skipping the meeting out of laziness, they are trapped in a rival meeting
with a bird, and they are losing. The deadpan closer — "I'll join once it
hangs up" — treats the bird as a legitimate caller with agency, which is
what makes the line land: it is said completely straight, as if this were
a perfectly normal scheduling conflict.
"""

import os

ENTRY = (
    "My neighbour's parrot learned to imitate my ringtone, so I've spent "
    "the morning answering a bird \u2014 I'll join once it hangs up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
