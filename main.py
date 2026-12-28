"""Your Alarm Clock Went on Strike: one-sentence excuse entry (make.fun).

Writes exactly one sentence (1-280 chars) to /output/entry.txt: the excuse
spoken by the alarm clock itself. Deterministic, stdlib only, no network.
"""

import os

# Final line (v2): malicious-compliance grievance in one scene (tape over
# the speaker), punchline on the single last word ("mime").
LINE = (
    "You taped over my speaker so the neighbors wouldn't complain, so "
    "this morning I did my whole shift in mime."
)


def main() -> None:
    # Gate: exactly one sentence, 1-280 chars, no embedded newline.
    assert 1 <= len(LINE) <= 280, len(LINE)
    assert LINE.endswith(".") and LINE.count(".") == 1, LINE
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
