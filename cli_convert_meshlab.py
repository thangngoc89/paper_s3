#!/usr/bin/env python3
# Minimal PyMeshLab round-trip: STL -> PLY -> STL (no argparse)
from pathlib import Path
import sys, platform

try:
    import pymeshlab
except ImportError:
    print("[ERR] Missing dependency: pymeshlab (pip install pymeshlab)", file=sys.stderr)
    sys.exit(2)

def versions():
    print(f"Python:     {platform.python_version()} ({platform.python_implementation()})")
    print(f"OS:         {platform.platform()}")
    print(f"pymeshlab:  {getattr(pymeshlab, '__version__', 'unknown')}")

def list_stl(inp: Path):
    return sorted(p for p in inp.rglob("*.stl") if p.is_file())

def convert_one(src: Path, inp: Path, out: Path):
    rel = src.relative_to(inp)
    dst = out / rel.parent
    dst.mkdir(parents=True, exist_ok=True)
    ply = dst / f"{src.stem}_temp.ply"
    fin = dst / f"{src.stem}_final.stl"

    # STL -> PLY (binary)
    ms = pymeshlab.MeshSet()
    ms.load_new_mesh(str(src))
    ms.save_current_mesh(str(ply), binary=True)

    # PLY -> STL (binary)
    ms = pymeshlab.MeshSet()
    ms.load_new_mesh(str(ply))
    ms.save_current_mesh(str(fin), binary=True)

def main():
    if "--versions" in sys.argv:
        versions(); return 0

    base = Path(".")
    inp  = base / "workdir" / "input"
    out  = base / "workdir" / "output_meshlab"

    if not inp.is_dir():
        print(f"[ERR] Missing input directory: {inp}", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=True)

    fails = 0
    for src in list_stl(inp):
        try:
            convert_one(src, inp, out)
        except Exception as e:
            rel = src.relative_to(inp).as_posix()
            print(f"workdir/input/{rel} :: CONVERT :: {e}", file=sys.stderr)
            fails += 1
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())