"""Write one text message from a mom who just learned to text.

The line is fixed and deterministic: no network, no randomness, no input.
It is written to /output/entry.txt (OUTPUT_PATH may override the location
for local testing; the competition run uses the default).
"""

import os
from pathlib import Path

LINE = (
    "Honey, I can see the three dots. Stop typing and deleting "
    "and just tell me you're getting divorced."
)


def main() -> None:
    output = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
