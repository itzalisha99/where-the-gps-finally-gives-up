"""Where the GPS Finally Gives Up.

Writes the one line a navigation device says out loud at the moment it
finally stops trying to place you, to /output/entry.txt.

The line: the device answers the driver's missed turn with its own
confession, then quits by handing the job back. Three short beats: the
missed turn, the stopped caring, the abdication. "You're the map" is the
moment it gives up — the driver becomes the navigation, which is the
surprise, and it is spoken in the device's own flat voice, not described
from outside. No stock "recalculating" wording.
"""

import os

LINE = "You missed the turn. I missed caring. From here on, you're the map."


def validate(text: str) -> None:
    """Mirror the bounty gate: 1-200 chars, UTF-8, one line, not blank."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > 200:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def main() -> None:
    validate(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
