#!/usr/bin/env python3
"""Write the single confessional line for the worst-advice bounty.

The gate wants UTF-8 text of 1 to 140 characters at /output/entry.txt.
This program writes exactly one line, with no trailing newline, so the
character count the judge sees is the count of the line itself.
"""

import os
from pathlib import Path

# The advice is quoted first so the line is unmistakably on subject.
# Lisbon and the nine years make the damage concrete instead of vague.
# The final three words carry the twist: the guest never left, he
# simply changed sides of the reception desk.
LINE = (
    "'Take a gap year to find yourself,' they said; "
    "nine years later I'm still at that Lisbon hostel"
    "—now working reception."
)


def main() -> None:
    """Write the line to the output file the harness reads."""
    if not 1 <= len(LINE) <= 140:
        raise ValueError(f"line is {len(LINE)} characters, outside 1-140")
    if "\n" in LINE or not LINE.strip():
        raise ValueError("line must be one non-blank line")
    # The harness reads /output; MAKEFUN_OUTPUT_DIR lets a local run
    # verify the exact same bytes without writing to the root fs.
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    # Write beside the target, then rename, so a reader never sees a
    # half-written entry if the run is interrupted mid-write.
    staging = target.with_suffix(".tmp")
    staging.write_text(LINE, encoding="utf-8")
    staging.replace(target)


if __name__ == "__main__":
    main()
