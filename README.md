# pcb2print3d

Convert KiCad PCB board files (`.kicad_pcb`) into 3D-printable STL models for FDM/SLA printers.

![pcb2print3d logo](assets/logo.svg)

## Features

- Parses board perimeter from `Edge.Cuts` line segments.
- Extracts drilled holes from KiCad `pad ... (drill X)` definitions.
- Builds a 3D board mesh with configurable thickness.
- Exports standard ASCII STL for slicers like PrusaSlicer, OrcaSlicer, and Cura.
- Includes tests and a sample board file.

## Quick Start

### 1) Install

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
```

### 2) Convert a board

```bash
pcb2print3d examples/simple_board.kicad_pcb output/simple_board.stl --thickness-mm 1.6
```

or use the custom root CLI:

```bash
python3 main.py -i examples/simple_board.kicad_pcb -o output/simple_board.stl -t 1.6
```

### 3) Open in slicer

Import `output/simple_board.stl` into your slicer and configure print settings:

- Layer height: `0.12 - 0.2 mm`
- Nozzle: `0.4 mm`
- Perimeters: `3+`
- Infill: `20-100%` depending on use

## CLI

```text
usage: pcb2print3d [-h] [--thickness-mm THICKNESS_MM] input output
```

- `input`: KiCad PCB file path (`.kicad_pcb`)
- `output`: Output STL path
- `--thickness-mm`: Final board thickness in millimeters (default `1.6`)

## Custom `main.py` CLI

Run directly from the project root without installing as a package:

```bash
python3 main.py -i examples/simple_board.kicad_pcb -o output/simple_board.stl -t 1.6
```

Show command help:

```bash
python3 main.py --help
```

## Run Tests

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

## Current Limitations

- Supports `gr_line` segments on `Edge.Cuts`.
- Curves/arcs are not yet reconstructed.
- Hole opening on top/bottom faces uses a lightweight triangulation filter (good for many rectangular and moderate-complexity boards, but not CAD-perfect for all edge cases).

## Roadmap Ideas

- Full edge reconstruction with arcs and slots.
- Binary STL output.
- Copper, silkscreen, and component keepout extrusion profiles.
- Direct import of Gerber/Excellon sets.

## License

MIT
