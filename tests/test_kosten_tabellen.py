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
        self.assertIsNone(kt.cost_column(["Batterie", "PHY", "Laufzeit ca."]))

    def test_guenstigstes_angebot_zaehlt(self):
        self.assertEqual(kt.euro_value("114,99 US$ (≈ 100 €) / 3 Stück; Amazon.de ca. 59–63 € je Stück"), 59.0)

    def test_tabelle_ohne_preis_bleibt(self):
        t = "| Batterie | Laufzeit |\n|---|---|\n| B | 10 € |\n| A | 5 € |"
        self.assertEqual(kt.process(t), t)


class TestDokument(unittest.TestCase):
    def test_dokumente_aktuell_und_sortiert(self):
        for f in kt.FILES:
            t = f.read_text(encoding="utf-8")
            self.assertEqual(kt.process(t), t, f"tools/kosten_tabellen.py ausführen ({f.name})")

    def test_tag_tabelle_sortiert(self):
        # Marktübersicht in 03-tags: aufsteigend nach günstigstem Euro-Preis
        t = kt.TAGS.read_text(encoding="utf-8")
        lines = t.split("\n")
        i = next(n for n, l in enumerate(lines) if l.startswith("| Tag | Batterie |"))
        vals = []
        for l in lines[i + 2:]:
            if not l.startswith("|"):
                break
            vals.append(kt.euro_value(l.split("|")[5]))
        priced = [v for v in vals if v is not None]
        self.assertEqual(priced, sorted(priced))
        self.assertEqual(vals[:len(priced)], priced, "Zeilen ohne Preis gehören ans Ende")

    def test_jede_kategorie_nur_einmal(self):
        t = kt.KOSTEN.read_text(encoding="utf-8").split("### Quellen zu den Preisen", 1)[1]
        heads = [l.split("|")[1].strip() for l in t.splitlines()
                 if l.startswith("| **")]
        self.assertEqual(len(heads), len(set(heads)), heads)


if __name__ == "__main__":
    unittest.main()
