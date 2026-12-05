#!/usr/bin/env python3
"""news-image-20261205 entrypoint.

Copies the pre-rendered collage entry.png (which sits next to this file)
into the directory named by MAKEFUN_OUTPUT_DIR, or ./out when unset.
The image itself is static, so repeated runs produce identical bytes.
"""

import os
import shutil
import sys
from pathlib import Path

SOURCE_NAME = "entry.png"


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / SOURCE_NAME
    if not source.is_file():
        print(f"missing input image: {source}", file=sys.stderr)
        return 1
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    target_dir.mkdir(parents=True, exist_ok=True)
    dest = target_dir / SOURCE_NAME
    shutil.copyfile(source, dest)
    # The collage is a fixed asset: the copy must be byte-identical to it.
    if dest.stat().st_size != source.stat().st_size:
        print("copy size mismatch, aborting", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({dest.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
