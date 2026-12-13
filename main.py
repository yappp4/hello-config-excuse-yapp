# SPDX-License-Identifier: MIT
"""One-line excuse: a 400-line config file to print hello world."""

import os
from pathlib import Path

LINE = (
    "I armored 1 hello world with 400 lines of config so removing it "
    "now needs 2 approvals, a meeting, and an archaeologist."
)


def main() -> None:
    print(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        out = Path(out_dir) / "excuse.txt"
        out.write_text(LINE + "\n", encoding="utf-8")
        os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
