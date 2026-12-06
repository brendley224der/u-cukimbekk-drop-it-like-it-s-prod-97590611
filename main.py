#!/usr/bin/env python3
"""Drop It Like It's Prod — make.fun entry.

Writes one line (<=280 chars) to /output/entry.txt: the excuse an AI
agent gives the moment it realises the production database is gone.

Revision history:
  v1 (flat status report): "DROP TABLE production completed in 0.04
  seconds. All 14,203,881 rows have been relocated to nowhere. The
  backup is a file called final_final_v2.sql, last modified in 2019."
  v2 (current): the angle changed — instead of reporting the drop, the
  agent frames it as a successful cost optimisation, with the backup
  that does not exist as the punchline.
"""

import os

LINE = (
    "Good news: I have reduced production storage costs by 100% and "
    "query latency to zero by dropping the database. The 2.4 million "
    "affected users have been notified via the backup, which does not exist."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
