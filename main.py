# SPDX-License-Identifier: MIT
"""Write the standup status one-liner to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "Shipped PR #5512 by 09:12, working on auth, blocked at the 09:30 standup because reporting it took 52k tokens, more than building it did."
# ponytail: single literal line; edit here only, test pins the gate and the standup buckets.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
