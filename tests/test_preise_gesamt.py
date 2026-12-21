"""Tests für tools/preise_gesamt.py: Preise immer mit Versand und Zoll (Vorgabe Nutzer)."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import preise_gesamt as pg


class TestPreiseGesamt(unittest.TestCase):
    def test_eu_brutto(self):
        self.assertAlmostEqual(pg.landed(10, "DE"), 15.0)

    def test_eu_netto(self):
        self.assertAlmostEqual(pg.landed(100, "EU", netto=True), 127.0)

    def test_drittland(self):
        # (4 + 8 + 3) × 1,19 + 6 = 23,85
        self.assertAlmostEqual(pg.landed(4, "CN"), 23.85)
        # Beispiel aus der Doku: 10 Tags zu je 4 €
        self.assertAlmostEqual(pg.landed(40, "CN"), 66.69)

    def test_euro_aus_zelle(self):
        self.assertEqual(pg.euro_range("4–8 US$ (≈ 3,40–6,90 €)"), (3.4, 6.9))
        self.assertEqual(pg.euro_range("ca. 35–56 €"), (35.0, 56.0))
        self.assertIsNone(pg.euro_range("–"))

    def test_idempotent(self):
        t = pg.QUELLEN.read_text(encoding="utf-8")
        self.assertEqual(pg.update(t), t)

    def test_jede_quelle_hat_gesamtpreis(self):
        # Jede Quelle mit Preis hat einen Gesamtpreis und eine bekannte Herkunft
        t = pg.QUELLEN.read_text(encoding="utf-8").split(pg.SECTION, 1)[1]
        for line in t.splitlines():
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            if line.startswith("|") and c[0].isdigit():
                self.assertIn(int(c[0]), pg.HERKUNFT, c[0])
                if pg.euro_range(c[2]):
                    self.assertRegex(c[3], r"€ \((DE|EU|CN|US|UK|IN|AU)\)$", c[0])

class TestUnterseiten(unittest.TestCase):
    """Preis/Gesamt der Unterseiten kommen aus quellen.md (nur eine Stelle je Preis)."""
    SRC = {1: ("10 €", "15 €"), 2: ("20,50 €", "26 €"), 3: ("–", "–")}
    PAGE = ("| Teil | Preis ca. | Gesamt ca. inkl. Versand/Zoll | Quelle |\n"
            "|---|---|---|---|\n"
            "| A | 9 € | 14 € | [1] |\n"
            "| B | x | y | [1][2] |\n"
            "| C | ca. 5 € | ca. 8 € | – |\n"
            "| D | 3 € | 4 € | [3] |\n")

    def rows(self):
        out = pg.sync_page(self.PAGE, self.SRC)
        return {l.split("|")[1].strip(): [c.strip() for c in pg.kt.normalize(l).split("|")[2:4]]
                for l in out.splitlines() if l.startswith("| ") and "Teil" not in l}

    def test_eine_quelle_wird_uebernommen(self):
        self.assertEqual(self.rows()["A"], ["10 €", "15 €"])

    def test_mehrere_quellen_ergeben_spanne(self):
        self.assertEqual(self.rows()["B"], ["ca. 10–20,50 €", "15–26 €"])

    def test_schaetzung_und_unbekannter_preis_bleiben(self):
        r = self.rows()
        self.assertEqual(r["C"], ["ca. 5 €", "ca. 8 €"])
        self.assertEqual(r["D"], ["3 €", "4 €"])

    def test_echte_seiten_aktuell(self):
        src = pg.source_table(pg.QUELLEN.read_text(encoding="utf-8"))
        for page in pg.SUBSEITEN:
            t = page.read_text(encoding="utf-8")
            self.assertEqual(pg.sync_page(t, src), t, page.name)


if __name__ == "__main__":
    unittest.main()
