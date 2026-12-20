"""Entry: alarm clock text after the fifth snooze.

One line, under 140 characters, written to entry.txt in
the output directory. The clock stops nagging and becomes
a witness the future self appointed.
"""
import os

# Revised twice: 'witness' is colder than another
# wake-up joke; semicolon turn kept (90 chars).
TEXT = (
    "Five snoozes ago you had a plan; now I'm just the witness "
    "your future self asked me to be."
)


def check_line(line):
    # The turn comes at the semicolon: plan first, verdict
    # second, no generic ringing joke.
    assert line.startswith("Five snoozes ago")
    assert "witness" in line
    assert len(line.split()) >= 12
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT) < 140, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
