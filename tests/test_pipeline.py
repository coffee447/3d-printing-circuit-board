import tempfile
import unittest
from pathlib import Path

from pcb2print3d.pipeline import convert_kicad_to_stl


class TestPipeline(unittest.TestCase):
    def test_convert_kicad_to_stl(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            tmp_path = Path(temp_dir)
            input_pcb = tmp_path / "board.kicad_pcb"
            output_stl = tmp_path / "board.stl"

            input_pcb.write_text(
                """
                (kicad_pcb
                  (gr_line (start 0 0) (end 20 0) (layer "Edge.Cuts") (width 0.1))
                  (gr_line (start 20 0) (end 20 10) (layer "Edge.Cuts") (width 0.1))
                  (gr_line (start 20 10) (end 0 10) (layer "Edge.Cuts") (width 0.1))
                  (gr_line (start 0 10) (end 0 0) (layer "Edge.Cuts") (width 0.1))
                )
                """,
                encoding="utf-8",
            )

            result = convert_kicad_to_stl(input_pcb, output_stl, thickness_mm=1.2)
            self.assertTrue(output_stl.exists())
            self.assertGreater(result.triangles, 0)
            stl = output_stl.read_text(encoding="utf-8")
            self.assertIn("solid board", stl)
