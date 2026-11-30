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

Second draft: the entry line itself is unchanged, but the write path now
goes through a small validation guard. The competition gate is 1–140
characters, and a silent off-by-a-few slip (an extra clause, a stray
space) would fail the entry without any visible error — so validate()
asserts the length before anything is written, and write_entry() is the
single place that produces /output/entry.txt.
"""

import os

ENTRY = (
    "My neighbour's parrot learned to imitate my ringtone, so I've spent "
    "the morning answering a bird \u2014 I'll join once it hangs up."
)


MAX_CHARS = 140


def validate(entry: str) -> str:
    """Return entry unchanged, rejecting anything outside the 1-140 char gate."""
    if not entry or len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} chars, got {len(entry)}"
        )
    return entry


def write_entry(entry: str, path: str = "/output/entry.txt") -> None:
    """Validate the entry, then write it plus a trailing newline."""
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(validate(entry) + "\n")


def main() -> None:
    write_entry(ENTRY)


if __name__ == "__main__":
    main()
