"""Konsistenztests für die Preisquellen-Tabelle in docs/recherche/08-kosten/README.md.

Prüft, dass
- jede Quelle 1..N genau einmal als Tabellenzeile vorkommt (keine Lücken/Doppelungen),
- jede Zeile einen Link enthält,
- jede Referenz [n] aus den Kosten-, Tag- und Fertiggeräte-Tabellen eine Quellenzeile hat.
"""
import re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KOSTEN = ROOT / "docs/recherche/08-kosten/README.md"
TAGS = ROOT / "docs/recherche/08-kosten/tags/README.md"
FERTIG = ROOT / "docs/recherche/06-stationen/fertiggeraete.md"
SECTION = "### Quellen zu den Preisen"


def source_rows():
    """Liefert {Nr: Zeilentext} aus der Quellentabelle (nur Zeilen mit Nummer)."""
    text = KOSTEN.read_text(encoding="utf-8").split(SECTION, 1)[1]
    rows = {}
    for line in text.splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|", line)
        if m:
            n = int(m.group(1))
            assert n not in rows, f"Quelle {n} doppelt"
            rows[n] = line
    return rows


def references(path, before_section=False):
    """Alle Referenznummern [n] bzw. [n][m] in einer Datei."""
    text = path.read_text(encoding="utf-8")
    if before_section:
        text = text.split(SECTION, 1)[0]
    return {int(n) for n in re.findall(r"\[(\d+)\](?!\()", text)}


class TestKostenQuellen(unittest.TestCase):
    def test_lueckenlos(self):
        rows = source_rows()
        self.assertEqual(sorted(rows), list(range(1, max(rows) + 1)))

    def test_jede_zeile_hat_link(self):
        for n, line in source_rows().items():
            self.assertRegex(line, r"\]\(https?://", f"Quelle {n} ohne Link")

    def test_referenzen_aufloesbar(self):
        rows = source_rows()
        refs = (references(KOSTEN, before_section=True) | references(TAGS)
                | references(FERTIG))
        self.assertTrue(refs, "keine Referenzen gefunden")
        self.assertLessEqual(refs, set(rows), f"fehlend: {refs - set(rows)}")


if __name__ == "__main__":
    unittest.main()
