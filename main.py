"""Your houseplant writes your performance review -- remake entry.

The original appraisal rated the manager on survival: holidays
weathered, yellowing filed, promotion pending sunlight. This one
changes the instrument. It is a 360 review, and the plant speaks
as the manager's only direct report, which is the whole joke: the
peers can afford to say he means well, because the peers are not
the ones who got watered twice in a year, both times by accident,
once with coffee. The coffee lands last on purpose -- it is the
detail no appraisal form has a box for.
"""

import os
import sys

MAX_CHARS = 200

REVIEW = (
    "360 review: peers say he means well; I, his only direct "
    "report, note water arrived twice all year, both by "
    "accident, and once it was coffee."
)

# Beats in filing order: the instrument, the peers' soft verdict,
# the plant's standing to contradict it, the watering record, and
# the coffee. If an edit drops one, the review stops being funny
# before it stops being valid, so each beat is checked by name.
BEATS = (
    "360 review",
    "peers say he means well",
    "only direct report",
    "twice all year",
    "once it was coffee",
)


def check(text):
    if "\n" in text or "\r" in text:
        raise ValueError("the review is one line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"length {len(text)} outside 1..{MAX_CHARS}")
    if text != text.strip():
        raise ValueError("no leading or trailing whitespace")
    if not text.isascii():
        raise ValueError("plain ASCII, so byte and char counts agree")
    cursor = -1
    for beat in BEATS:
        at = text.find(beat)
        if at < 0:
            raise ValueError(f"missing beat: {beat!r}")
        if at < cursor:
            raise ValueError(f"beat out of order: {beat!r}")
        cursor = at
    return text


def emit(line, folder):
    """Write entry.txt via a staging file, then read it back.

    The harness judges whatever sits in the output folder, so the
    file must never be visible half-written: write beside it under
    a temporary name, rename over the target, and verify the bytes
    that landed are exactly the line plus one newline.
    """
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    staging = target + ".tmp"
    with open(staging, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    os.replace(staging, target)
    with open(target, encoding="utf-8") as fh:
        if fh.read() != line + "\n":
            raise ValueError("entry.txt read-back mismatch")
    return target


def main():
    line = check(REVIEW)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = emit(line, folder)
    print(f"wrote {len(line)} chars to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
