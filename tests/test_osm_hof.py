"""Tests für tools/osm_hof.py (OSM-Gebäude am Hof, ohne Internet)."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import osm_hof as oh
import koppeln as kp

XML = """<osm><node id="1" lat="48.1" lon="11.1"/><node id="2" lat="48.2" lon="11.1"/>
<node id="3" lat="48.2" lon="11.2"/>
<way id="10"><nd ref="1"/><nd ref="2"/><nd ref="3"/><nd ref="1"/>
<tag k="building" v="shed"/><tag k="name" v="Futterstation"/></way>
<way id="11"><nd ref="1"/><nd ref="2"/><tag k="building" v="yes"/></way>
<way id="12"><nd ref="1"/><nd ref="99"/><tag k="building" v="yes"/><tag k="name" v="X"/></way>
</osm>"""


class TestOsmHof(unittest.TestCase):
    def test_parse(self):
        b = oh.parse(XML)
        # nur benannte Gebäude mit vollständigen Knoten; geschlossener Ring ohne Doppelpunkt
        self.assertEqual([x["id"] for x in b], [10])
        self.assertEqual(len(b[0]["outline"]), 3)

    def test_gespeicherte_daten(self):
        b = oh.load()
        names = [x["name"] for x in b]
        self.assertIn("Reithalle", names)
        self.assertIn("Liegebereich Garage", names)
        self.assertGreaterEqual(sum(n.startswith("Futterstation") for n in names), 7)

    def test_reithalle_passt_zu_zaunpunkten(self):
        # Zaunpunkt 23 (GPS des Nutzers, Ecke von K11) liegt an der Reithalle:
        # höchstens ca. 5 m (16 px) von ihrem Umriss entfernt
        halle = next(x for x in oh.load() if x["name"] == "Reithalle")
        px = [kp.to_px(*p) for p in halle["outline"]]
        p23 = kp.to_px(*kp.load_points()[23])
        d = min(_seg_dist(p23, px[i], px[(i + 1) % len(px)]) for i in range(len(px)))
        self.assertLess(d, 16, d)

    def test_versatz_altes_kartenbild(self):
        # Bekannt: das alte Kartenbild zeigt die Reithalle ca. 27 px weiter westlich
        # (NW-Ecke dort bei ca. 841, 953). Ändert sich das, RASTER_DX in phase1 prüfen.
        import phase1
        halle = next(x for x in oh.load() if x["name"] == "Reithalle")
        nw = min((kp.to_px(*p) for p in halle["outline"]), key=lambda p: p[0] + p[1])
        self.assertLess(abs(nw[0] - 841 - phase1.RASTER_DX), 6)
        self.assertLess(abs(nw[1] - 953), 6)


def _seg_dist(p, a, b):
    """Abstand Punkt–Strecke in Pixeln."""
    dx, dy = b[0] - a[0], b[1] - a[1]
    u = max(0.0, min(1.0, ((p[0]-a[0])*dx + (p[1]-a[1])*dy) / (dx*dx + dy*dy)))
    return ((p[0] - a[0] - u*dx) ** 2 + (p[1] - a[1] - u*dy) ** 2) ** 0.5


if __name__ == "__main__":
    unittest.main()
