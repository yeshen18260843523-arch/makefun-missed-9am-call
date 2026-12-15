"""Missed the 9 AM Call — the best one-line excuse, no clichés.

No alarm clock, no traffic.  The failure here is stranger and more
modern: attending the meeting mentally, nodding along to an imaginary
agenda, and only noticing at 9:04 that the laptop never opened.
"""

import os

CALL_TIME = "9 a.m."
NOTICED_AT = "9:04"


def draft_excuse():
    """Apology first, then the timeline that makes it believable."""
    return (
        f"Sorry I missed the {CALL_TIME} call — I was on it in my "
        "head, nodding along, and only realised at "
        f"{NOTICED_AT} that my laptop was still closed."
    )


def review(excuse):
    """One line, both timestamps present, clichés banned."""
    if "\n" in excuse:
        raise ValueError("the excuse is a single line")
    if not excuse.startswith("Sorry I missed"):
        raise ValueError("lead with the apology")
    for stamp in (CALL_TIME, NOTICED_AT):
        if stamp not in excuse:
            raise ValueError(f"timeline needs {stamp}")
    lowered = excuse.lower()
    for cliche in ("alarm", "traffic", "overslept", "train", "wifi"):
        if cliche in lowered:
            raise ValueError(f"'{cliche}' is exactly what we are avoiding")
    # The reveal must come last: a closed laptop, full stop.  If the
    # ending drifts, the four-minute timeline loses its punchline.
    if not excuse.endswith("still closed."):
        raise ValueError("end on the closed laptop")
    if excuse.index(CALL_TIME) > excuse.index(NOTICED_AT):
        raise ValueError("the call time must precede the realisation")
    return excuse


def post_it(excuse):
    """Save to /output/entry.txt, or ./entry.txt if needed."""
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(excuse)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(excuse)


if __name__ == "__main__":
    line = review(draft_excuse())
    post_it(line)
    print(f"{line}\n({len(line)} chars; four minutes late to noticing)")
