# SPDX-License-Identifier: MIT
"""Fluff? What Fluff? -- make.fun image entry.

Copies the bundled entry.jpg asset to entry.png in the output directory
($MAKEFUN_OUTPUT_DIR, falling back to /output), after verifying that the
asset carries JPEG magic bytes and is at most 1 MiB.
"""

import os
import shutil
import sys
from pathlib import Path

MAX_BYTES = 1024 * 1024  # 1 MiB
JPEG_MAGIC = b"\xff\xd8\xff"


def main() -> int:
    repo_dir = Path(__file__).resolve().parent
    asset = repo_dir / "entry.jpg"
    if not asset.is_file():
        print(f"asset not found: {asset}", file=sys.stderr)
        return 1

    data = asset.read_bytes()
    if len(data) > MAX_BYTES:
        print(f"asset too large: {len(data)} bytes > {MAX_BYTES}", file=sys.stderr)
        return 1
    if not data.startswith(JPEG_MAGIC):
        print("asset magic bytes are not JPEG (FF D8 FF)", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(asset, destination)

    written = destination.read_bytes()
    if len(written) > MAX_BYTES or not written.startswith(JPEG_MAGIC):
        print("output verification failed (magic/size)", file=sys.stderr)
        return 1

    print(f"wrote {destination} ({len(written)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

# Revision: Fluff? What Fluff? - dog pretending it never touched the sofa cushion.
