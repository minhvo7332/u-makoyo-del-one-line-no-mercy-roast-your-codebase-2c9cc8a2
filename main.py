"""One Line, No Mercy: Roast Your Codebase.

Entry: a single brutally honest roast of a messy codebase, written to
/output/entry.txt. The roast is one line, one sentence, under 180
characters: a god-function setup with a counted consequence as the punch.
"""

import os

# The roast. Two beats: a 12,400-line god function nobody dares touch,
# then the reversal -- the one engineer who understood it retired and now
# bills the team $350 an hour to read his own code back to them.
ROAST = (
    "A function called handleStuff is 12,400 lines long, and the only "
    "engineer who understood it retired in 2018 and now charges $350 an "
    "hour to read his own code back to us."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 180


def main() -> None:
    line = ROAST.strip()
    if not line:
        raise SystemExit("roast is empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(f"roast is {len(line)} chars, over the 180 limit")
    if "\n" in line:
        raise SystemExit("roast must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("roast must be exactly one sentence")
    if "  " in line:
        raise SystemExit("roast has a double space")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
