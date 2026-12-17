#!/usr/bin/env python3
"""The Pillow's Alibi — write the entry text to /output/entry.txt.

Deterministic, standard-library only, no network access. Single UTF-8
text within the 1-160 character gate.
"""

import os
from pathlib import Path

LINE = "Your Honor, he snoozed five alarms and hugged me like I owed him money—I'm a pillow, not his parole officer."


def main() -> None:
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 1  # single sentence
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    with output.open("w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.chmod(output, 0o644)


if __name__ == "__main__":
    main()
