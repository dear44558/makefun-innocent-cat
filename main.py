"""The cat clearly did not knock over that mug.

Writes the entry image (1024x1024 PNG, <= 1 MiB) to /output/entry.png.
Set MAKEFUN_OUTPUT_DIR to override the output directory (local testing).
Standard library only.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    src = here / "entry.png"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out_dir / "entry.png")


if __name__ == "__main__":
    main()
