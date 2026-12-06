#!/usr/bin/env python3
"""One-line contest entry writer."""

import os
from pathlib import Path
import sys
import tempfile

ENTRY_LINE = (
    "Vibe check: our codebase gives off group-project energy — "
    "everybody graduated in 2019 and the code stayed behind to repeat the grade."
)


def main() -> int:
    if not (1 <= len(ENTRY_LINE) <= 199):
        print(
            f"Error: entry line length must be 1 to 199 characters (got {len(ENTRY_LINE)}).",
            file=sys.stderr,
        )
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    output_path = output_dir / "entry.txt"
    tmp_path = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="",
            dir=output_dir,
            prefix=".entry.txt.",
            suffix=".tmp",
            delete=False,
        ) as f:
            tmp_path = f.name
            f.write(ENTRY_LINE)

        os.chmod(tmp_path, 0o644)
        os.replace(tmp_path, output_path)
    except BaseException:
        if tmp_path is not None and os.path.exists(tmp_path):
            os.unlink(tmp_path)
        raise

    return 0


if __name__ == "__main__":
    sys.exit(main())
