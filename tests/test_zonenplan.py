"""Tests für die Geometrie-Hilfen in tools/zonenplan.py."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import zonenplan as z


class TestGeometrie(unittest.TestCase):
    def test_richtung(self):
        self.assertAlmostEqual(z.bearing_deg((0, 0), (0, -10)), 0)    # Nord (y nach oben kleiner)
        self.assertAlmostEqual(z.bearing_deg((0, 0), (10, 0)), 90)    # Ost
        self.assertAlmostEqual(z.bearing_deg((0, 0), (0, 10)), 180)   # Süd
        self.assertAlmostEqual(z.bearing_deg((0, 0), (-10, 0)), 270)  # West

    def test_abstand(self):
        self.assertAlmostEqual(z.distance_m((0, 0), (300, 400)), 500 * z.M_PER_PX)

    def test_alle_solarstationen_von_einem_ap_abgedeckt(self):
        for n, kind, ap, dist, _ in z.station_links():
            if kind == "solar":
                self.assertTrue(ap.startswith("AP-"), f"{n} ohne AP-Abdeckung")


if __name__ == "__main__":
    unittest.main()
