"""Tests für tools/geodaten_holen.py (ohne Netzzugriff)."""
import sys, unittest, urllib.parse
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import geodaten_holen as g


class TestWmsUrl(unittest.TestCase):
    def test_parameter(self):
        url = g.wms_url("dop/v1/dop20", "by_dop20c", "image/jpeg", False)
        q = dict(urllib.parse.parse_qsl(urllib.parse.urlparse(url).query, keep_blank_values=True))
        self.assertTrue(url.startswith("https://geoservices.bayern.de/od/wms/dop/v1/dop20?"))
        self.assertEqual(q["SRS"], "EPSG:4326")
        self.assertEqual(q["BBOX"], "11.951500,48.219000,11.966000,48.225000")
        self.assertEqual((q["WIDTH"], q["HEIGHT"]), ("2000", "1242"))
        self.assertNotIn("TRANSPARENT", q)

    def test_transparent(self):
        url = g.wms_url("alkis/v1/parzellarkarte", "x", "image/png", True)
        self.assertIn("TRANSPARENT=true", url)


class TestPixel(unittest.TestCase):
    def test_ecken(self):
        self.assertEqual(g.pixel_to_lonlat(0, 0), (11.9515, 48.2250))
        lon, lat = g.pixel_to_lonlat(2000, 1242)
        self.assertAlmostEqual(lon, 11.9660); self.assertAlmostEqual(lat, 48.2190)


if __name__ == "__main__":
    unittest.main()
