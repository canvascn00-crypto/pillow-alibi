"""Write the pillow's one-line alibi to /output/entry.txt.

The entry is a single funny line in which the pillow defends itself
against being blamed for its owner's lateness. It must stay within
the 160-character gate for this bounty.
"""

import os
from pathlib import Path

TEXT = (
    "Your Honor, he snoozed five alarms and hugged me like I owed him "
    "money—I'm a pillow, not his parole officer."
)
MAX_CHARS = 160  # platform gate for this bounty


def main() -> None:
    assert len(TEXT) <= MAX_CHARS, f"entry is {len(TEXT)} chars, gate is {MAX_CHARS}"
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
