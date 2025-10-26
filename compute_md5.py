#!/usr/bin/env python3
# compute_md5.py — generate reproducibility checksum table
import hashlib
from pathlib import Path


def md5sum(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    workdir = Path("workdir")
    outputs = sorted(workdir.glob("output_*"))
    rows = []

    for outdir in outputs:
        for f in sorted(outdir.rglob("*")):
            if f.is_file():
                rows.append((f.relative_to(workdir), md5sum(f)))

    # Print markdown table
    print("| File | MD5 Checksum |")
    print("|------|---------------|")
    for rel, h in rows:
        print(f"| `{rel}` | `{h}` |")


if __name__ == "__main__":
    main()
