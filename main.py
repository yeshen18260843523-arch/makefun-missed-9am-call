"""Emit the waiting-room excuse for the missed 9 AM call contest.

The gag is patience, not absence: the narrator showed up, waited
politely in an empty room, made tea, and only later spotted that
the link belonged to last week.
"""

from pathlib import Path

# Kept as one constant so the stale-link reveal never gets split
# across lines by an over-helpful formatter.
WAITING_ROOM_EXCUSE = (
    'Sorry — I clicked Join at 9:01, sat in "waiting for the host," '
    "made tea, and only then realised it was last week's link."
)

# The tired alibis this entry deliberately avoids.
STALE_CLICHES = ("alarm", "traffic", "overslept")


def audit_excuse(candidate: str) -> list[str]:
    """Return every reason the excuse would fail its own premise."""
    complaints: list[str] = []
    lowered = candidate.lower()

    if "\n" in candidate or "\r" in candidate:
        complaints.append("excuse must stay on a single line")
    if not candidate.startswith("Sorry"):
        complaints.append("excuse must open with the apology")
    if "9:01" not in candidate:
        complaints.append("the one-minute-late click is missing")
    if "waiting for the host" not in lowered:
        complaints.append("the empty waiting room is missing")
    if "last week's link" not in lowered:
        complaints.append("the stale-link reveal is missing")
    if not candidate.rstrip().endswith("last week's link."):
        complaints.append("the reveal must land at the very end")
    for cliche in STALE_CLICHES:
        if cliche in lowered:
            complaints.append(f"cliche alibi used: {cliche}")
    if any(ord(ch) < 32 and ch not in "\n\r" for ch in candidate):
        complaints.append("control characters would break the one-liner")
    # The tea has to happen before the realisation, or the
    # waiting-room patience that powers the joke disappears.
    tea_at = lowered.find("made tea")
    realised_at = lowered.find("only then realised")
    if tea_at == -1 or realised_at == -1 or tea_at > realised_at:
        complaints.append("tea must be made before the penny drops")
    return complaints


def deliver_excuse() -> Path:
    """Write the excuse where the contest runner expects to find it."""
    problems = audit_excuse(WAITING_ROOM_EXCUSE)
    if problems:
        raise ValueError("; ".join(problems))

    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(WAITING_ROOM_EXCUSE, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(WAITING_ROOM_EXCUSE, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    destination = deliver_excuse()
    print(WAITING_ROOM_EXCUSE)
    print(f"({len(WAITING_ROOM_EXCUSE)} chars, written to {destination})")
