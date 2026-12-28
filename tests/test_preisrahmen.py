"""Tests für tools/preisrahmen.py (Preisrahmen je Ausbaustufe, rahmen.md).

Geprüft wird:
- die Rechnung für q Stück in einer Bestellung (Versand nur einmal, Zoll und
  Einfuhrumsatzsteuer bei Nicht-EU, Schätzungen je Stück),
- dass jede Quelle [n] eines Postens in quellen.md einen Preis und eine Herkunft hat,
- dass die Summen gleich der Summe der Einzelposten sind,
- dass rahmen.md zu quellen.md passt (sonst wurde preisrahmen.py nicht neu ausgeführt),
- Plausibilität der Stufen (Test < Phase 1 < Produktiv),
- Laufzeit.
"""
import sys
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import preisrahmen as pr     # noqa: E402
import preise_gesamt as pg   # noqa: E402


def preise():
    return pr.stueckpreise(pg.QUELLEN.read_text(encoding="utf-8"))


class TestKosten(unittest.TestCase):
    def test_eu_versand_nur_einmal(self):
        # 4 × 10 € aus DE: 40 € + 5 € Versand, nicht 4 × 15 €
        pg.HERKUNFT[999] = "DE"
        try:
            self.assertEqual(pr.kosten([999], 4, {999: (10.0, 12.0)}), (45.0, 53.0))
        finally:
            del pg.HERKUNFT[999]

    def test_china_mit_zoll_und_eust(self):
        # 10 × 2 € aus CN: (20 + 8 Versand + 3 Zoll) × 1,19 + 6 Bearbeitung
        pg.HERKUNFT[999] = "CN"
        try:
            lo, _ = pr.kosten([999], 10, {999: (2.0, 2.0)})
            self.assertAlmostEqual(lo, 31 * 1.19 + 6)
        finally:
            del pg.HERKUNFT[999]

    def test_schaetzung_je_stueck(self):
        self.assertEqual(pr.kosten((3, 6), 7, {}), (21, 42))

    def test_menge_null_kostet_nichts(self):
        self.assertEqual(pr.kosten([49], 0, preise()), (0.0, 0.0))

    def test_mehrere_quellen_spanne(self):
        p = preise()
        lo, hi = pr.kosten([27, 28], 1, p)
        self.assertLess(lo, hi)
        self.assertEqual(lo, pr.kosten([27], 1, p)[0])
        self.assertEqual(hi, pr.kosten([28], 1, p)[1])


class TestDaten(unittest.TestCase):
    def test_alle_quellen_haben_preis_und_herkunft(self):
        p = preise()
        nrn = [n for _, _, q, _, _, _ in pr.POSTEN if isinstance(q, list) for n in q]
        nrn += [nr for _, nr, _ in pr.TAGS] + [pr.TEST_TAGS[0]]
        for n in nrn:
            self.assertIn(n, p, f"Quelle [{n}] ohne Preis in quellen.md")
            self.assertIn(n, pg.HERKUNFT, f"Quelle [{n}] ohne Herkunft")

    def test_mengen_nur_bekannte_stufen(self):
        for _, teil, _, mengen, _, _ in pr.POSTEN:
            self.assertLessEqual(set(mengen), set(pr.STUFEN), teil)

    def test_summe_gleich_einzelposten(self):
        p = preise()
        ges = pr.summen(p)
        teil = [pr.summen(p, {g}) for g in ("Stationen", "Netzwerk", "Zentrale")]
        for st in pr.STUFEN:
            self.assertAlmostEqual(ges[st][0], sum(t[st][0] for t in teil))
            self.assertAlmostEqual(ges[st][1], sum(t[st][1] for t in teil))

    def test_stufen_plausibel(self):
        s = pr.summen(preise(), {"Stationen", "Netzwerk"})
        self.assertLess(s["mini"][1], s["phase1"][0])
        self.assertLess(s["phase1"][0], s["prod_a"][0])
        self.assertLess(s["prod_a"][0], s["prod_b"][0])

    def test_b_braucht_weniger_strom_als_a(self):
        self.assertLess(pr.leistung("prod_b")[1], pr.leistung("prod_a")[1])


class TestSeite(unittest.TestCase):
    def test_seite_aktuell(self):
        alt = pr.SEITE.read_text(encoding="utf-8")
        neu = pr.update(alt, pg.QUELLEN.read_text(encoding="utf-8"))
        self.assertEqual(alt, neu, "rahmen.md veraltet: python3 tools/preisrahmen.py ausführen")

    def test_text_ausserhalb_bleibt(self):
        q = pg.QUELLEN.read_text(encoding="utf-8")
        t = pr.update("# Kopf\n\nText davor\n\n" + pr.ANFANG + "\nalt\n" + pr.ENDE + "\n\nText danach\n", q)
        self.assertIn("Text davor", t)
        self.assertIn("Text danach", t)
        self.assertNotIn("\nalt\n", t)
        self.assertEqual(t.count(pr.ANFANG), 1)

    def test_idempotent(self):
        q = pg.QUELLEN.read_text(encoding="utf-8")
        einmal = pr.update("", q)
        self.assertEqual(einmal, pr.update(einmal, q))

    def test_laufzeit(self):
        q = pg.QUELLEN.read_text(encoding="utf-8")
        t0 = time.perf_counter()
        pr.update(pr.SEITE.read_text(encoding="utf-8"), q)
        self.assertLess(time.perf_counter() - t0, 0.5)


if __name__ == "__main__":
    unittest.main()
