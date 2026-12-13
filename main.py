#!/usr/bin/env python3
"""Entry for make.fun "One Image: The Cat Is Innocent".

Writes the shipped illustration to /output/entry.png
(OUTPUT_DIR env var overrides the output directory, for local testing).
"""

import os
import shutil
from pathlib import Path

ASSET = Path(__file__).resolve().parent / "cat-is-innocent.png"


def main() -> None:
    if not ASSET.is_file():
        raise SystemExit(f"missing image asset: {ASSET}")
    # Sanity-check the PNG signature so a corrupt asset fails loudly
    # instead of shipping an invalid entry.
    with ASSET.open("rb") as fh:
        if fh.read(8) != b"\x89PNG\r\n\x1a\n":
            raise SystemExit(f"asset is not a PNG: {ASSET}")
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(ASSET, output_dir / "entry.png")


if __name__ == "__main__":
    main()
