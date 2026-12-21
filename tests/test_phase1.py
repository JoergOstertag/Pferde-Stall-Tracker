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

    def test_osm_futterstationen_in_standorten(self):
        # Laut OSM: 3 Futterstationen in K11, 2 am Hof-Nord, 7 insgesamt
        import hofplan as hp
        import zonenplan as zp
        k11 = p.area_polygons("Heubereich östlich der Halle")[0]
        hof_nord = p.area_polygons("Heubereich Nord")[0]
        self.assertEqual(len(hp.FEEDERS), 7)
        self.assertEqual(sum(zp.point_in_polygon(f, k11) for f in hp.FEEDERS.values()), 3)
        self.assertEqual(sum(zp.point_in_polygon(f, hof_nord) for f in hp.FEEDERS.values()), 2)

    def test_garage_westlich_von_k12(self):
        import hofplan as hp
        import koppeln as kp
        k12 = kp.enclosure_px("K12", kp.load_points())
        self.assertLess(max(x for x, _ in hp.GARAGE_SUED), min(x for x, _ in k12))

    # ---- Powerline-WLAN-APs (erste Versuche ohne LAN-Kabel) -------------
    def test_jede_station_hat_nahen_ap(self):
        for n, st in p.STATIONS.items():
            ap, dist, _ = p.ap_link(n)
            self.assertLessEqual(dist, p.AP_MAX_M[st[2]], f"{n} -> {ap}")

    def test_wlan_pegel_reicht(self):
        for n in p.STATIONS:
            self.assertGreaterEqual(p.wifi_rssi_dbm(n), p.WIFI_MIN_DBM, n)

    def test_richtantenne_zeigt_vom_ap_weg(self):
        # Die Koppel-Antennen zeigen nach außen, der AP liegt hinter ihnen:
        # das Funkbudget muss also mit dem Vor-Rück-Verhältnis rechnen.
        for n in ("N1", "N2", "OF", "ON"):
            self.assertGreater(p.ap_link(n)[2], p.zp.ANTENNAS[p.STATIONS[n][2]][1] / 2, n)

    def test_winkel_und_pegel_rechnung(self):
        # AP genau in Hauptrichtung: voller Gewinn; 10 m Freiraum = 60 dB
        old_st, old_ap = dict(p.STATIONS), dict(p.POWERLINE_APS)
        try:
            p.STATIONS.clear(); p.POWERLINE_APS.clear()
            p.STATIONS["X"] = (100, 100, "yagi", 90, "", "")
            p.POWERLINE_APS["A"] = (100 + 10 / p.zp.M_PER_PX, 100, "", 0)
            ap, dist, off = p.ap_link("X")
            self.assertAlmostEqual(dist, 10, places=6); self.assertAlmostEqual(off, 0, places=6)
            self.assertAlmostEqual(p.wifi_rssi_dbm("X"), p.AP_TX_DBM + 14 - 60, places=6)
            p.STATIONS["X"] = (100, 100, "yagi", 270, "", "")   # AP genau hinten
            self.assertAlmostEqual(p.ap_link("X")[2], 180, places=6)
            self.assertAlmostEqual(p.wifi_rssi_dbm("X"), p.AP_TX_DBM + 14 - 18 - 60, places=6)
        finally:
            p.STATIONS.clear(); p.STATIONS.update(old_st)
            p.POWERLINE_APS.clear(); p.POWERLINE_APS.update(old_ap)


if __name__ == "__main__":
    unittest.main()
