#!/usr/bin/env python3
"""Write the one-line alarm clock review entry.

Revised full version. The line was tightened after the blind tournament:
the subject is now named outright ("My alarm clock's snooze button") so the
review target is unmistakable in one bleary breath, and the looser
"puts me in" became the sharper definition "is nine-minute witness
protection", keeping the second twist ("rats me out at 6:39") as the closer.

Output is deterministic, standard library only, and uses no network. The
entry is written atomically with mode 0644 and no trailing newline.
"""

import os
import tempfile
from pathlib import Path

ENTRY = (
    "★★★★★ My alarm clock's snooze button is nine-minute witness "
    "protection—then it rats me out at 6:39."
)


def output_dir() -> Path:
    """Honour OUTPUT_DIR, then MAKEFUN_OUTPUT_DIR, else default to /output."""
    chosen = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR")
    return Path(chosen) if chosen else Path("/output")


def main() -> None:
    # Gate self-check: UTF-8 text of 1 to 140 characters, not only whitespace.
    assert 1 <= len(ENTRY) <= 140
    assert ENTRY.strip()

    directory = output_dir()
    directory.mkdir(parents=True, exist_ok=True)
    destination = directory / "entry.txt"

    fd, tmp_name = tempfile.mkstemp(dir=directory, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
        os.chmod(tmp_name, 0o644)
        os.replace(tmp_name, destination)
    except BaseException:
        try:
            os.unlink(tmp_name)
        except FileNotFoundError:
            pass
        raise


if __name__ == "__main__":
    main()
