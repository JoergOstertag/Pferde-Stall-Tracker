"""Tests für tools/phase1.py."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import phase1 as p


class TestPhase1(unittest.TestCase):
    def test_bereiche_nicht_leer(self):
        for a, v in p.area_coverage(step=30).items():
            self.assertGreater(v, 0.5, a)

    def test_logik(self):
        self.assertEqual(p.guess_area(["N2", "N1"]), "Nord")
        self.assertEqual(p.guess_area(["OF"]), "Ost fern")
        self.assertTrue(p.guess_area([]).startswith("unbekannt"))

    def test_nur_gebaeude(self):
        # Phase 1 kommt ohne Feldstation aus
        self.assertTrue(all(not n.startswith("P") for n in p.STATIONS))


if __name__ == "__main__":
    unittest.main()
