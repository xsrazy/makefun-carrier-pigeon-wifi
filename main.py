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
"""

import os
import stat

LINE = (
    "When the Wi-Fi dies, I send a carrier pigeon to tech support "
    "and expect it back with a smaller pigeon asking me to rate the service."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
