"""Tests für tools/ha_config.py (Home-Assistant-/ESPHome-Konfiguration Phase 1)."""
import math
import sys
import tempfile
import unittest
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import ha_config as hc   # noqa: E402
import koppeln as kp     # noqa: E402
import phase1 as p1      # noqa: E402
import zonenplan as zp   # noqa: E402

# Mitte des Geländes (siehe docs/recherche/05-gelaende)
SITE = (48.2218, 11.9590)


def dist_m(a, b):
    """Grober Abstand zweier WGS84-Punkte in Metern (für kurze Strecken)."""
    dn = (a[0] - b[0]) * 111320
    de = (a[1] - b[1]) * 111320 * math.cos(math.radians(a[0]))
    return math.hypot(dn, de)


class _Loader(yaml.SafeLoader):
    """Lädt erzeugtes YAML inkl. ESPHome-Tags !include und !secret."""


_Loader.add_constructor("!include", lambda l, n: ("include", l.construct_scalar(n)))
_Loader.add_constructor("!secret", lambda l, n: ("secret", l.construct_scalar(n)))


class TestGeometrie(unittest.TestCase):
    def test_umkehrung_pixel(self):
        lat, lon = 48.2223, 11.9590
        self.assertAlmostEqual(hc.px_to_latlon(*kp.to_px(lat, lon))[0], lat, places=7)
        self.assertAlmostEqual(hc.px_to_latlon(*kp.to_px(lat, lon))[1], lon, places=7)

    def test_schwerpunkt_quadrat(self):
        (cx, cy), a = hc.polygon_centroid([(0, 0), (10, 0), (10, 10), (0, 10)])
        self.assertAlmostEqual(cx, 5); self.assertAlmostEqual(cy, 5); self.assertAlmostEqual(a, 100)

    def test_bereiche_auf_dem_gelaende(self):
        geo = hc.area_geometry()
        self.assertEqual(list(geo), list(p1.AREAS))
        for a, g in geo.items():
            self.assertLess(dist_m((g["lat"], g["lon"]), SITE), 500, a)
            self.assertGreaterEqual(g["radius"], 5, a)

    def test_lage_plausibel(self):
        g = hc.area_geometry()
        self.assertGreater(g["Koppeln Nord"]["lat"], g["Garage Süd"]["lat"])       # Nord liegt nördlich
        self.assertGreater(g["Heubereich Nord"]["lat"], g["Garage Süd"]["lat"])
        self.assertGreater(g["Koppeln Ost"]["lon"], g["Heubereich östlich der Halle"]["lon"])

    def test_schwerpunkt_in_einer_koppel(self):
        # Marker auf der Karte soll in einer Koppel des Bereichs liegen, nicht daneben
        for a, g in hc.area_geometry().items():
            self.assertTrue(any(zp.point_in_polygon(g["centre_px"], poly) for poly in g["polys"]), a)


class TestEingaben(unittest.TestCase):
    def test_slug_wie_home_assistant(self):
        # Gleiche Ergebnisse wie homeassistant.util.slugify (im Live-Test geprüft)
        self.assertEqual(hc.slug("Pferde Garage Süd"), "pferde_garage_sud")
        self.assertEqual(hc.slug("Pferde Heubereich östlich der Halle"), "pferde_heubereich_ostlich_der_halle")
        self.assertEqual(hc.slug("Straße 1"), "strasse_1")

    def test_ungueltige_id(self):
        with tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, encoding="utf-8") as f:
            f.write("id,name,bermuda_area_sensor\nPferd 1,Pferd 1,sensor.x_area\n")
        with self.assertRaises(ValueError):
            hc.load_horses(Path(f.name))

    def test_stationen_passen_zu_phase1(self):
        self.assertEqual(set(hc.STATION_AREA), set(p1.STATIONS))
        for st, area in hc.STATION_AREA.items():
            self.assertEqual(p1.guess_area([st]), area)


class TestAusgabe(unittest.TestCase):
    def setUp(self):
        self.horses = hc.load_horses()
        self.geo = hc.area_geometry()

    def test_package(self):
        pkg = hc.build_package(self.horses, self.geo)
        self.assertEqual(len(pkg["zone"]), len(self.geo))
        self.assertEqual(len(pkg["template"]), len(self.horses))
        for h, t in zip(self.horses, pkg["template"]):
            self.assertTrue(all(tr["entity_id"] == h["bermuda_area_sensor"] for tr in t["triggers"]))
            self.assertIn("latitude", t["sensor"][0]["attributes"])

    def test_dashboard(self):
        dash = hc.build_dashboard(self.horses, self.geo)
        cards = dash["views"][0]["cards"]
        pic = next(c for c in cards if c["type"] == "picture-elements")
        self.assertEqual(len(pic["elements"]), len(self.horses) * len(self.geo))
        for e in pic["elements"]:
            st = e["elements"][0]["style"]
            for k in ("top", "left"):
                self.assertTrue(0 <= float(st[k].rstrip("%")) <= 100, st)
        karte = next(c for c in cards if c["type"] == "map")
        # Zonen-IDs müssen zu den Zonennamen im Package passen
        zone_ids = {f"zone.{hc.slug(z['name'])}" for z in hc.build_package(self.horses, self.geo)["zone"]}
        self.assertLessEqual(zone_ids, {e["entity"] for e in karte["entities"]})

    def test_dateien_aktuell(self):
        # Die eingecheckten Dateien müssen dem Generator entsprechen
        pkg = yaml.safe_load((hc.HA / "packages/pferde_tracker.yaml").read_text(encoding="utf-8"))
        self.assertEqual(pkg, hc.build_package(self.horses, self.geo))
        dash = yaml.safe_load((hc.HA / "dashboards/pferde.yaml").read_text(encoding="utf-8"))
        self.assertEqual(dash, hc.build_dashboard(self.horses, self.geo))
        for st in p1.STATIONS:
            esp = yaml.load((hc.HA / f"esphome/pferde-{st.lower()}.yaml").read_text(encoding="utf-8"),
                            Loader=_Loader)
            self.assertEqual(esp["substitutions"]["bereich"], hc.STATION_AREA[st])
            self.assertEqual(esp["packages"]["station"],
                             ("include", "common/" + hc.STATION_HW[p1.STATIONS[st][2]]))
            self.assertTrue((hc.HA / "esphome/common" / hc.STATION_HW[p1.STATIONS[st][2]]).exists())

    def test_netz_erste_versuche_ohne_kabel(self):
        # Erste Versuche: alle Stationen über WLAN (Powerline-WLAN-APs)
        self.assertEqual(hc.NETZ, "wlan")
        for st, s in p1.STATIONS.items():
            pkg = (hc.HA / "esphome/common" / hc.STATION_HW[s[2]]).read_text(encoding="utf-8")
            self.assertIn("\nwifi:", pkg, st)
            self.assertNotIn("\nethernet:", pkg, st)

    def test_wlan_scan_vorgabe_nicht_ueberschrieben(self):
        # Mit WLAN setzt ESPHome window = interval (Koexistenz). Ein festes
        # kleines window (früher 30 ms) würde nur ca. 9 % der Zeit hören.
        for f in ("station-olimex-wifi.yaml", "station-esp32c6-wifi.yaml",
                  "station-xiao-esp32c6-wifi.yaml", "station-esp32c3-wifi.yaml"):
            cfg = yaml.load((hc.HA / "esphome/common" / f).read_text(encoding="utf-8"), Loader=_Loader)
            sp = cfg["esp32_ble_tracker"]["scan_parameters"]
            self.assertNotIn("window", sp, f); self.assertNotIn("interval", sp, f)
            self.assertFalse(sp["active"])

    def test_koppel_board_auswahl(self):
        # Standard bleibt Olimex; XIAO nur mit WLAN, alle Pakete existieren
        self.assertEqual(hc.KOPPEL_BOARD, "olimex")
        xiao = hc.station_hw("xiao", "wlan")
        self.assertEqual(xiao["yagi"], "station-xiao-esp32c6-wifi.yaml")
        self.assertEqual(xiao["intern"], "station-esp32c6-wifi.yaml")
        with self.assertRaises(ValueError):
            hc.station_hw("xiao", "lan")
        for f in hc.KOPPEL_HW.values():
            self.assertTrue((hc.HA / "esphome/common" / f).exists(), f)

    def test_xiao_antennenumschaltung(self):
        # GPIO3 LOW = HF-Umschalter ein, GPIO14 HIGH = u.FL (Seeed-Wiki).
        # Ohne das bliebe die Keramikantenne aktiv und die Yagi wirkungslos.
        cfg = yaml.load((hc.HA / "esphome/common/station-xiao-esp32c6-wifi.yaml")
                        .read_text(encoding="utf-8"), Loader=_Loader)
        sw = {s["id"]: s for s in cfg["switch"]}
        self.assertEqual(sw["rf_umschalter_ein"]["pin"], {"number": "GPIO3", "inverted": True})
        self.assertEqual(sw["rf_umschalter_ein"]["restore_mode"], "ALWAYS_ON")
        self.assertEqual(sw["antenne_extern"]["pin"], "GPIO14")
        self.assertEqual(cfg["substitutions"]["antenne_extern"], "ALWAYS_ON")
        self.assertEqual(cfg["esp32"]["board"], "seeed_xiao_esp32c6")
        self.assertEqual(cfg["esp32"]["framework"]["type"], "esp-idf")

    def test_testaufbau_vorgabe_leer(self):
        # Eingecheckt ist die Vorgabe; der Testaufbau wird nur lokal eingetragen
        self.assertEqual(hc.TESTAUFBAU, {})
        for st in p1.STATIONS:
            self.assertEqual(hc.station_paket(st), hc.STATION_HW[p1.STATIONS[st][2]])

    def test_testaufbau_je_station(self):
        t = {"HO": ("wt32", "lan"), "HN": ("c3", "wlan")}
        self.assertEqual(hc.station_paket("HO", t), "station-wt32-eth01-lan.yaml")
        self.assertEqual(hc.station_paket("HN", t), "station-esp32c3-wifi.yaml")
        self.assertEqual(hc.station_paket("GS", t), "station-esp32c6-wifi.yaml")
        with self.assertRaises(ValueError):          # WT32 hat kein Paket für WLAN
            hc.station_paket("HO", {"HO": ("wt32", "wlan")})

    def test_externe_antenne_nur_mit_anschluss(self):
        # Nur Boards mit Antennenanschluss taugen für die Yagi/Panel
        self.assertEqual(hc.EXTERNE_ANTENNE, {"olimex", "xiao"})
        self.assertIn(hc.KOPPEL_BOARD, hc.EXTERNE_ANTENNE)

    def test_wt32_eth01(self):
        # LAN8720 am WT32-ETH01: Takt an GPIO0, PHY-Adresse 1, Versorgung GPIO16.
        # Falsche Werte -> Ethernet startet nicht (häufigster Fehler im HA-Forum).
        cfg = yaml.load((hc.HA / "esphome/common/station-wt32-eth01-lan.yaml")
                        .read_text(encoding="utf-8"), Loader=_Loader)
        eth = cfg["ethernet"]
        self.assertEqual((eth["type"], eth["mdc_pin"], eth["mdio_pin"]), ("LAN8720", "GPIO23", "GPIO18"))
        self.assertEqual(eth["clk"], {"pin": "GPIO0", "mode": "CLK_EXT_IN"})
        self.assertEqual((eth["phy_addr"], eth["power_pin"]), (1, "GPIO16"))
        self.assertNotIn("wifi", cfg)
        self.assertEqual(cfg["esp32"]["board"], "wt32-eth01")

    def test_c3_wlan(self):
        cfg = yaml.load((hc.HA / "esphome/common/station-esp32c3-wifi.yaml")
                        .read_text(encoding="utf-8"), Loader=_Loader)
        self.assertEqual(cfg["esp32"]["framework"]["type"], "esp-idf")
        self.assertEqual(cfg["wifi"]["power_save_mode"], "none")
        self.assertEqual(cfg["wifi"]["output_power"], "${wlan_sendeleistung}")


if __name__ == "__main__":
    unittest.main()
