#!/usr/bin/env python3
# Minimal Blender CLI round-trip: STL -> PLY -> STL
from pathlib import Path
import subprocess, sys, platform, argparse

# Internal defaults — not exposed as CLI args
BLENDER = {
    "3.6": {
        "bin": Path("./blender-3.6.21-linux-x64/blender"),
        "script": "blender36_convert_single.py",
    },
    "4.4": {
        "bin": Path("./blender-4.4.3-linux-x64/blender"),
        "script": "blender44_convert_single.py",
    },
}

def print_versions(ver: str):
    print(f"Python:   {platform.python_version()} ({platform.python_implementation()})")
    print(f"OS:       {platform.platform()}")
    print(f"Blender:  {ver}")
    print(f"Binary:   {BLENDER[ver]['bin'].resolve()}")
    print(f"Script:   {BLENDER[ver]['script']}")

def convert_one(src: Path, ver: str, inp: Path, out: Path):
    rel = src.relative_to(inp)
    dst = out / rel.parent
    dst.mkdir(parents=True, exist_ok=True)
    cfg = BLENDER[ver]
    cmd = [
        str(cfg["bin"]),
        "--background",
        "--python", cfg["script"],
        "--",
        str(src),
        str(dst)
    ]
    result = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if result.returncode != 0:
        raise RuntimeError(f"Blender {ver} returned {result.returncode}")

def main():
    p = argparse.ArgumentParser(description="Minimal Blender round-trip (STL→PLY→STL).")
    p.add_argument("--ver", choices=["3.6", "4.4"], required=True, help="Blender version to use (3.6 or 4.4)")
    p.add_argument("--workdir", type=Path, default=Path("."), help="Base directory containing workdir/input and workdir/output")
    p.add_argument("--versions", action="store_true", help="Print environment info and exit")
    args = p.parse_args()

    if args.versions:
        print_versions(args.ver)
        return 0

    inp, out = args.workdir / "workdir" / "input", args.workdir / "workdir" / ("output_blender_" + str(args.ver))
    if not inp.is_dir():
        print(f"[ERR] Missing input directory: {inp}", file=sys.stderr)
        return 2
    out.mkdir(parents=True, exist_ok=True)

    fails = 0
    for src in sorted(inp.rglob("*.stl")):
        try:
            convert_one(src, args.ver, inp, out)
        except Exception as e:
            rel = src.relative_to(inp).as_posix()
            print(f"workdir/input/{rel} :: CONVERT :: {e}", file=sys.stderr)
            fails += 1
    return 1 if fails else 0

if __name__ == "__main__":
    sys.exit(main())