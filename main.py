#!/usr/bin/env python3
"""Write the front page for Sunday 6 December 2026 to the output folder.

The image is drawn at build time by draw_frontpage.py and shipped in this
repository as entry.png. This program only copies those exact bytes to
/output/entry.png, so two runs produce identical output and no network
is needed at run time.
"""
import os
from pathlib import Path

SOURCE_NAME = "entry.png"


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    data = source.read_bytes()
    target = out_dir / SOURCE_NAME
    target.write_bytes(data)
    print(f"wrote {len(data)} bytes to {target}")


if __name__ == "__main__":
    main()
