import unittest

from pcb2print3d.kicad_parser import parse_kicad_pcb


class TestKiCadParser(unittest.TestCase):
    def test_parse_outline_and_holes(self) -> None:
        content = """
        (kicad_pcb
          (gr_line (start 0 0) (end 10 0) (layer "Edge.Cuts") (width 0.1))
          (gr_line (start 10 0) (end 10 5) (layer "Edge.Cuts") (width 0.1))
          (gr_line (start 10 5) (end 0 5) (layer "Edge.Cuts") (width 0.1))
          (gr_line (start 0 5) (end 0 0) (layer "Edge.Cuts") (width 0.1))
          (pad 1 thru_hole circle (at 2 2) (size 1 1) (drill 0.8) (layers "*.Cu" "*.Mask"))
        )
        """
        pcb = parse_kicad_pcb(content)
        self.assertEqual(len(pcb.outline), 4)
        self.assertEqual(pcb.outline[0], (0.0, 0.0))
        self.assertEqual(len(pcb.holes), 1)
        self.assertEqual(pcb.holes[0].radius, 0.4)
