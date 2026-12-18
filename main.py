"""Sofa Fluff Denial — writes the entry image to /output/entry.png.

Deterministic: copies the bundled entry.png (1024x1024, under 1 MiB) to the
output directory and leaves it readable by every user for the grader.
"""

import os, shutil, stat
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.png"
    shutil.copyfile(HERE / "entry.png", dest)
    dest.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
