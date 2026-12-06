"""Entry program for make.fun news-image-20261205.

Writes the competition image to /output/entry.png by copying the
pre-built entry.png stored in this repository. The copy is byte for
byte: no network access, no random data and no timestamps are involved,
so every run produces the same output file.
"""

import hashlib
import os
from pathlib import Path

SOURCE = Path(__file__).resolve().with_name("entry.png")
DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def run() -> Path:
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    dest = DEST_DIR / "entry.png"
    data = SOURCE.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    dest.write_bytes(data)
    if hashlib.sha256(dest.read_bytes()).hexdigest() != digest:
        raise RuntimeError("output bytes differ from source")
    print("wrote", dest, "sha256=" + digest)
    return dest


if __name__ == "__main__":
    run()
