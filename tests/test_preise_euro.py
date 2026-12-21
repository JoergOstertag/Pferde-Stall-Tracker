"""Tests für tools/preise_euro.py: Preise immer auch in Euro (Vorgabe Nutzer)."""
import sys, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import preise_euro as pe


class TestPreiseEuro(unittest.TestCase):
    def test_umrechnung(self):
        self.assertEqual(pe.annotate("4–8 US$"), "4–8 US$ (≈ 3,40–6,90 €)")
        self.assertEqual(pe.annotate("23,32 £"), "23,32 £ (≈ 27 €)")
        self.assertEqual(pe.annotate("74,65 AU$"), "74,65 AU$ (≈ 43 €)")

    def test_idempotent(self):
        once = pe.annotate("ab 4,28 US$ und 56 £")
        self.assertEqual(pe.annotate(once), once)

    def test_alle_preise_in_euro(self):
        # Kein Fremdwährungspreis in der Recherche ohne Euro-Wert
        for f in pe.FILES:
            self.assertEqual(pe.missing(f.read_text(encoding="utf-8")), [], f.name)


if __name__ == "__main__":
    unittest.main()
