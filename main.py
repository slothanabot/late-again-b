"""Late Again: Funniest One-Line Excuse — make.fun entry (account B).

Competition: u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c
("Late Again: Funniest One-Line Excuse", closes 2026-12-03T16:30Z, $2
winner-take-all, pairwise judge on the published judge brief.)

The entry line:

    Sorry I'm late — my neighbour's parrot learned to copy my alarm,
    so I've spent the last hour snoozing a bird.

Why this line: it reads as a genuine excuse delivered to a boss with a
straight face, it earns its laugh in the words themselves (the punchline
"snoozing a bird" lands on the first read with nothing after it to explain
it), and its premise — a neighbour's parrot that learned to imitate the
alarm clock — is one the rest of the field is unlikely to use, unlike the
alarm, the traffic or the dog. It stays tight: setup, then punchline.

The line is built from two string parts (setup + punchline) joined in code,
validated, and written to /output/entry.txt.
"""

SETUP = "Sorry I'm late \u2014 my neighbour's parrot learned to copy my alarm,"
PUNCHLINE = "so I've spent the last hour snoozing a bird."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 140


def build_line() -> str:
    """Join the setup and punchline into the single entry line."""
    return SETUP + " " + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry line satisfies the competition gate."""
    assert isinstance(line, str), "line must be a string"
    assert line.strip(), "line must not be blank"
    assert line == line.strip(), "line must not have leading/trailing whitespace"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert MIN_CHARS <= len(line) <= MAX_CHARS, (
        f"line must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(line)}"
    )


def main() -> None:
    line = build_line()
    validate(line)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
