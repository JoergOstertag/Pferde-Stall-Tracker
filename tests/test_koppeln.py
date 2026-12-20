"""Tests für tools/koppeln.py."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import koppeln as k


class TestKoppeln(unittest.TestCase):
    def test_punkte_vollstaendig(self):
        self.assertEqual(sorted(k.load_points()), list(range(1, 24)))

    def test_abgleich_waldknick(self):
        # Punkt 6 liegt am Waldknick, in der OSM-Karte bei ca. (1105, 697)
        x, y = k.to_px(*k.load_points()[6])
        self.assertLess(abs(x - 1105), 25); self.assertLess(abs(y - 697), 25)

    def test_alle_zaunpunkte_existieren(self):
        pts = k.load_points()
        for a, b in k.FENCES:
            self.assertIn(a, pts); self.assertIn(b, pts)

    def test_flaeche_quadrat(self):
        self.assertAlmostEqual(k.polygon_area_m2([(0, 0), (100, 0), (100, 100), (0, 100)], 1.0), 10000)

    def test_meter(self):
        e, n = k.to_m(48.0001, 11.0, 48.0, 11.0)
        self.assertAlmostEqual(n, 11.132, places=2); self.assertAlmostEqual(e, 0)


if __name__ == "__main__":
    unittest.main()
