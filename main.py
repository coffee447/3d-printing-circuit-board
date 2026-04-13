"""Custom command-line entrypoint for local usage."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path


ROOT_DIR = Path(__file__).resolve().parent
SRC_DIR = ROOT_DIR / "src"
if str(SRC_DIR) not in sys.path:
    sys.path.insert(0, str(SRC_DIR))

from pcb2print3d.pipeline import convert_kicad_to_stl  # noqa: E402


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="main.py",
        description="Convert KiCad .kicad_pcb files into 3D-printable STL models.",
    )
    parser.add_argument(
        "-i",
        "--input",
        required=True,
        type=Path,
        help="Input KiCad PCB file path (.kicad_pcb)",
    )
    parser.add_argument(
        "-o",
        "--output",
        required=True,
        type=Path,
        help="Output STL file path",
    )
    parser.add_argument(
        "-t",
        "--thickness-mm",
        type=float,
        default=1.6,
        help="PCB thickness in mm (default: 1.6)",
    )
    return parser


def main() -> int:
    parser = build_parser()
    args = parser.parse_args()

    if not args.input.exists():
        print(f"Error: input file does not exist: {args.input}")
        return 1

    if args.input.suffix != ".kicad_pcb":
        print("Warning: input file does not have .kicad_pcb extension.")

    try:
        result = convert_kicad_to_stl(
            input_path=args.input,
            output_path=args.output,
            thickness_mm=args.thickness_mm,
        )
    except Exception as exc:
        print(f"Conversion failed: {exc}")
        return 1

    print("Conversion successful")
    print(f"Input:      {result.input_file}")
    print(f"Output:     {result.output_file}")
    print(f"Thickness:  {result.thickness_mm:.2f} mm")
    print(f"Outline:    {result.outline_points} points")
    print(f"Holes:      {result.holes}")
    print(f"Triangles:  {result.triangles}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
