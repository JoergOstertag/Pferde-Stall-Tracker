"""Tests für tools/funkbudget.py."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import funkbudget as f


class TestFunkbudget(unittest.TestCase):
    def test_6db_verdoppelt_reichweite(self):
        a = f.max_distance_m(station_ant_dbi=2)
        b = f.max_distance_m(station_ant_dbi=8)
        self.assertAlmostEqual(b / a, 10 ** (6 / 20), places=6)

    def test_coded_weiter(self):
        self.assertGreater(f.max_distance_m(phy="coded"), 2 * f.max_distance_m(phy="1M"))

    def test_plausibel(self):
        d = f.max_distance_m(0, -2, 9, "1M")
        self.assertTrue(80 < d < 300, d)


if __name__ == "__main__":
    unittest.main()
