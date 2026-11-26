"""News-image entry: copy the bundled front page to /output/entry.png.

Reads entry.png beside this file and writes it byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
The bundled image is a newspaper front page summing up the world news
of Friday 27 November 2026.
Standard library only; no network; deterministic: running it twice
writes identical bytes. After copying, the destination is verified
against the source with SHA-256 so a truncated write fails loudly
instead of submitting a corrupt image.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path


def sha256_of(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    destination = output_dir / "entry.png"
    shutil.copyfile(source, destination)
    if sha256_of(source) != sha256_of(destination):
        print("error: entry.png copy failed verification", file=sys.stderr)
        return 1
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
