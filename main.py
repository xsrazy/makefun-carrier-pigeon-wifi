#!/usr/bin/env python3
"""Wi-Fi Dies, One Sentence: The Funny Backup Plan (make.fun entry).

Writes a single funny backup-plan sentence to entry.txt.

Why this line won the hybrid duel (10 assistant candidates vs 8 GPT+
candidates, head-to-head judging): it is the most literal backup plan
for a dead Wi-Fi connection, and the joke works in two layers - a
carrier pigeon sent to tech support, then returning with a smaller
pigeon asking for a service rating. It was the most original of the
18 candidates, with the punchline landing on the final word, beating
strong runners-up about a cat documentary and touching grass, whose
themes were more generic. At 132 characters it sits comfortably
inside the 1-240 character gate.

Revision note: after re-reading the final line on its own, I kept the
wording exactly as judged and instead hardened the writer around it.
The write path is now a small validated helper, so the length gate is
enforced in code rather than only asserted in this docstring, and a
future edit that breaks the 1-240 rule fails loudly instead of
silently writing an invalid entry.
"""

import os
import stat

LINE = (
    "When the Wi-Fi dies, I send a carrier pigeon to tech support "
    "and expect it back with a smaller pigeon asking me to rate the service."
)

MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_line(line: str) -> str:
    """Return ``line`` unchanged if it passes the 1-240 character gate."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(
            f"entry line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    return line


def write_entry(output_dir: str, line: str = LINE) -> str:
    """Validate and write ``line`` to ``<output_dir>/entry.txt``.

    The file is UTF-8 with no trailing newline and mode 0644.
    Returns the path written.
    """
    validate_line(line)
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    return path


def main() -> None:
    write_entry(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


if __name__ == "__main__":
    main()
