"""Write one text message from a mom who just learned to text.

The line is fixed and deterministic: no network, no randomness, no input.
It is written to /output/entry.txt (OUTPUT_PATH may override the location
for local testing; the competition run uses the default).

Why this line: the typing indicator (\"the three dots\") is a detail only
someone who has just learned to text would notice and narrate out loud,
so it proves the premise instead of stating it. The repeated typing and
deleting builds suspense about what her child is hiding, and the twist
lands on the very last word -- \"divorced\" -- so the message stays sweet
and maternal right up until it suddenly is not.
"""

import os
from pathlib import Path

LINE = (
    "Honey, I can see the three dots. Stop typing and deleting "
    "and just tell me you're getting divorced."
)


def main() -> None:
    # Competition gate: the entry must be 1-120 characters. Fail closed
    # rather than writing an entry that would be rejected on length.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(LINE)}")
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
