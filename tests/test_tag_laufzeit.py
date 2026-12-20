"""Tests für tools/tag_laufzeit.py."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import tag_laufzeit as t


class TestLaufzeit(unittest.TestCase):
    def test_mittlerer_strom(self):
        # 2 µA Ruhe + 15 µC / 10 s = 3,5 µA
        self.assertAlmostEqual(t.mean_current_ua(t.TagConfig(220, 10)), 3.5)

    def test_coded_teurer(self):
        a = t.lifetime_years(t.TagConfig(1000, 10, "1M", shelf_life_years=99))
        b = t.lifetime_years(t.TagConfig(1000, 10, "coded", shelf_life_years=99))
        self.assertGreater(a, 3 * b)

    def test_cr2032_10s_ca_5_jahre(self):
        y = t.lifetime_years(t.TagConfig(220, 10))
        self.assertTrue(4.5 < y < 5.5, y)

    def test_begrenzung_lagerfaehigkeit(self):
        self.assertEqual(t.lifetime_years(t.TagConfig(1000, 30)), 10.0)

    def test_fehler(self):
        with self.assertRaises(ValueError):
            t.mean_current_ua(t.TagConfig(220, 0))
        with self.assertRaises(ValueError):
            t.mean_current_ua(t.TagConfig(220, 1, "2M"))


if __name__ == "__main__":
    unittest.main()
