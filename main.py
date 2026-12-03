"""Emit the fixed sales line as UTF-8 bytes without a trailing newline."""

import os
from pathlib import Path


LINE = "Black hole, buy this $30 paper shredder: destroy your bank statements without eating the bank."


def output_path() -> Path:
    configured = os.environ.get("ENTRY_OUTPUT")
    if configured:
        return Path(configured)

    output_root = Path("/output")
    if output_root.is_dir():
        return output_root / "entry.txt"
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 199 or not LINE.strip():
        raise ValueError("The entry must contain 1-199 characters and non-whitespace text.")
    if LINE.splitlines() != [LINE]:
        raise ValueError("The entry must be exactly one line without a trailing newline.")

    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(LINE.encode("utf-8"))


if __name__ == "__main__":
    main()
