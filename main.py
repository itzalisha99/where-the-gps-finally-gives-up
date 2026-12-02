"""Where the GPS Finally Gives Up.

A navigation device reaches the end of its patience and says so out
loud. The program writes that one spoken line to /output/entry.txt.

The line itself is the device talking, not a description of it: it
answers the driver's missed turn with a confession of its own, then
quits the job entirely by handing the map back to the driver. Three
short beats carry it — the missed turn, the stopped caring, the
abdication — and the last beat is the laugh, because the driver has
just become the navigation. The voice stays flat and deadpan, the way
a sat-nav sounds, with none of the stock "recalculating" wording.
"""

import os

LINE = "You missed the turn. I missed caring. From here on, you're the map."

MAX_CHARS = 200


def validate(text: str) -> None:
    """Check the line against the bounty gate before anything is written."""
    if not text.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if len(text) > MAX_CHARS:
        raise ValueError("entry must be at most 200 characters")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")


def resolve_output_dir() -> str:
    """Return the output directory, creating it, and refuse a file in its place."""
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not os.path.isdir(out_dir):
        raise ValueError("OUTPUT_DIR is not a directory: %r" % out_dir)
    return out_dir


def verify_written(path: str) -> None:
    """Read the entry back and confirm it is exactly the line we meant to write."""
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the line")


def main() -> None:
    validate(LINE)
    out_dir = resolve_output_dir()
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    verify_written(path)


if __name__ == "__main__":
    main()
