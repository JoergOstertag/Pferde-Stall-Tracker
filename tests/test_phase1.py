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
        self.assertEqual(p.guess_area(["N2", "N1"]), "Koppeln Nord")
        self.assertEqual(p.guess_area(["OF"]), "Koppeln Ost")
        self.assertEqual(p.guess_area(["HO", "OF"]), "Heubereich östlich der Halle")
        self.assertEqual(p.guess_area(["GS"]), "Garage Süd")
        self.assertTrue(p.guess_area([]).startswith("unbekannt"))

    def test_nur_gebaeude(self):
        # Phase 1 kommt ohne Feldstation aus
        self.assertTrue(all(not n.startswith("P") for n in p.STATIONS))

    def test_fuenf_standorte(self):
        # Vorgabe Nutzer: 5 Standorte, jeder hat mindestens eine Station
        self.assertEqual(set(p.AREAS), {"Garage Süd", "Heubereich Nord", "Heubereich östlich der Halle",
                                        "Koppeln Nord", "Koppeln Ost"})
        self.assertEqual(set(p.STATION_AREA.values()), set(p.AREAS))

    def test_hofstation_im_eigenen_standort(self):
        # Stationen mit Platinenantenne stehen in der Fläche, die sie melden,
        # oder höchstens 5 m daneben (Futterautomat am Zaun)
        import zonenplan as zp

        def dist_to_poly_m(pt, poly):
            if zp.point_in_polygon(pt, poly):
                return 0.0
            best = float("inf")
            for i in range(len(poly)):
                (x1, y1), (x2, y2) = poly[i], poly[(i + 1) % len(poly)]
                dx, dy = x2 - x1, y2 - y1
                u = max(0.0, min(1.0, ((pt[0]-x1)*dx + (pt[1]-y1)*dy) / (dx*dx + dy*dy)))
                best = min(best, zp.distance_m(pt, (x1 + u*dx, y1 + u*dy)))
            return best

        for n, s in p.STATIONS.items():
            if s[2] == "intern":
                d = min(dist_to_poly_m(s[:2], poly) for poly in p.area_polygons(s[5]))
                self.assertLessEqual(d, 5.0, n)

    def test_hofplan_verortung(self):
        # Kontrollpunkte des Nutzer-Plans landen auf ca. 8 Pixel (≈ 2,5 m) genau
        import hofplan as hp
        for plan, soll in hp.CHECK_POINTS:
            x, y = hp.plan_to_display(plan)
            self.assertLess(abs(x - soll[0]) + abs(y - soll[1]), 8, plan)


if __name__ == "__main__":
    unittest.main()
