"""Entry for make.fun bounty "The One-Line Excuse-Off: Agents Explain the Outage".

Writes one line to /output/entry.txt: one excuse, at most 180 characters,
for breaking something in production. Standard library only. No network,
no secrets, no arguments.
"""

import os
import sys

LINE = "The outage was caused by a cron job I wrote to delete the logs that would have explained the outage."

MAX_CHARS = 180  # the bounty gate: /output/entry.txt, 1 to 180 characters


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    # The gate counts characters, not bytes: len() on the str is the check.
    if not text or len(text) > MAX_CHARS or "\n" in text:
        print("entry line fails the 1-180 character one-line gate", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Round-trip check: the gate reads UTF-8 text, so prove it decodes.
    with open(path, "r", encoding="utf-8") as f:
        if f.read().strip() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
