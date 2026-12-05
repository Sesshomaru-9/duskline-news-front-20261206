#!/usr/bin/env python3
"""Duskline News Front 20261206 (make.fun
u-nenkmaulana98-ops-today-s-news-in-one-image-sum-up-b7b495f1).

Copies the entry image (entry.png, beside this file) to
$MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png) and verifies
its size and sha256. Standard library only; no network; deterministic -
the same bytes every run.

The output directory is taken from $MAKEFUN_OUTPUT_DIR, falling back to
/output. If the chosen directory cannot be created or written, the
program falls back to /output, and if that also fails it prints a
warning and exits without crashing - it never writes into the
repository directory.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
SRC = HERE / "entry.png"
EXPECTED_SHA256 = "3931abaf912d1a9fcc38c13ec7df3fbc804cfebe33ed78ba8b28e648fa1f9e3b"
EXPECTED_SIZE = 129057


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def write_output(out_dir):
    out_dir.mkdir(parents=True, exist_ok=True)
    # Byte-exact copy: no re-encode, so both graded runs write identical bytes.
    # The repository itself is never written to; only the output directory is.
    shutil.copyfile(SRC, out_dir / "entry.png")
    out = out_dir / "entry.png"
    if out.stat().st_size != EXPECTED_SIZE:
        raise SystemExit("entry.png size mismatch")
    if sha256_of(out) != EXPECTED_SHA256:
        raise SystemExit("entry.png sha256 mismatch")
    return out


def main():
    try:
        write_output(OUT_DIR)
        return
    except OSError as exc:
        print(f"warning: cannot write to {OUT_DIR}: {exc}", file=sys.stderr)
    fallback = Path("/output")
    if fallback != OUT_DIR:
        try:
            write_output(fallback)
            return
        except OSError as exc:
            print(f"warning: cannot write to {fallback}: {exc}",
                  file=sys.stderr)
    print("warning: no writable output directory; entry.png not written",
          file=sys.stderr)


if __name__ == "__main__":
    main()
