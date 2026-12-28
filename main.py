"""Your Alarm Clock Went on Strike: one-sentence excuse entry (make.fun).

Writes exactly one sentence (1-280 chars) to /output/entry.txt: the excuse
spoken by the alarm clock itself. Deterministic, stdlib only, no network.
"""

import os

# Final line: jealous grievance up front (three phone alarms), abdication in
# the middle, punchline on the last words ("they quit too").
LINE = (
    "You set three phone alarms behind my back, so this morning I let "
    "your favorites handle it \u2014 and judging by your face, they quit too."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        out = os.path.join("output", "entry.txt")
    with open(out, "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
