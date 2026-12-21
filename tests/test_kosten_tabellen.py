"""Tests für tools/kosten_tabellen.py (Kostentabellen nach Kosten sortiert)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import kosten_tabellen as kt   # noqa: E402

NB, WJ = kt.NBSP, kt.WJ


class TestHilfen(unittest.TestCase):
    def test_euro_wert(self):
        self.assertEqual(kt.euro_value("4–8 US$ (≈ 3,40–6,90 €)"), 3.40)
        self.assertEqual(kt.euro_value("ab 79,99 €"), 79.99)
        self.assertEqual(kt.euro_value(f"23{NB}€{NB}(CN)"), 23.0)
        self.assertEqual(kt.euro_value(f"64–{WJ}68{NB}€"), 64.0)
        self.assertEqual(kt.euro_value("0 €"), 0.0)
        self.assertIsNone(kt.euro_value("–"))

    def test_kleben(self):
        self.assertEqual(kt.glue("ca. 23–27 € (CN)"), f"ca.{NB}23–{WJ}27{NB}€{NB}(CN)")
        self.assertEqual(kt.normalize(kt.glue("ca. 23–27 € (CN)")), "ca. 23–27 € (CN)")
        self.assertEqual(kt.glue("8,50 US$ (≈ 7,30 €)"), f"8,50{NB}US${NB}(≈{NB}7,30{NB}€)")
        # Klammer mit Text (keine Herkunft) bleibt umbrechbar
        self.assertEqual(kt.glue("100 € (ESP32 + Panel)"), f"100{NB}€ (ESP32 + Panel)")

    def test_sortierung_in_bloecken(self):
        t = "\n".join([
            "| Posten | Preis ca. |", "|---|---|",
            "| **A** | |", "| teuer | 30 € |", "| ohne | – |", "| billig | 5 € |",
            "| **Summe** | 35 € |",
            "| **B** | |", "| y | 2 € |", "| x | 1 € |",
        ])
        rows = [r.split("|")[1].strip() for r in kt.process(t).split("\n")[2:]]
        self.assertEqual(rows, ["**A**", "billig", "teuer", "ohne", "**Summe**", "**B**", "x", "y"])

    def test_kostenspalte(self):
        self.assertEqual(kt.cost_column(["Nr.", "Produkt", "Preis", "Gesamt ca. inkl. Versand/Zoll"]), 3)
        self.assertEqual(kt.cost_column(["Komponente", "Preis ca.", "Bemerkung"]), 1)


class TestDokument(unittest.TestCase):
    def test_dokument_aktuell_und_sortiert(self):
        t = kt.KOSTEN.read_text(encoding="utf-8")
        self.assertEqual(kt.process(t), t, "tools/kosten_tabellen.py ausführen")

    def test_jede_kategorie_nur_einmal(self):
        t = kt.KOSTEN.read_text(encoding="utf-8").split("### Quellen zu den Preisen", 1)[1]
        heads = [l.split("|")[1].strip() for l in t.splitlines()
                 if l.startswith("| **")]
        self.assertEqual(len(heads), len(set(heads)), heads)


if __name__ == "__main__":
    unittest.main()
