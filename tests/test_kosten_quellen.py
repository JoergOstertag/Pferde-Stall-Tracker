"""Konsistenztests für die Preisquellen-Tabelle in docs/recherche/08-kosten/quellen.md.

Prüft, dass
- jede Quelle 1..N genau einmal als Tabellenzeile vorkommt (keine Lücken/Doppelungen),
- jede Zeile einen Link enthält,
- jede Referenz [n] aus den Kosten-, Tag- und Fertiggeräte-Tabellen eine Quellenzeile hat,
- der Gesamtpreis auf den Unterseiten (ESP-Boards, Zubehör) dem aus den
  Preisquellen entspricht (dort wird er von tools/preise_gesamt.py berechnet,
  auf den Unterseiten nur abgeschrieben, daher hier der Abgleich).
"""
import re, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
QUELLEN = ROOT / "docs/recherche/08-kosten/quellen.md"
KOSTEN_DIR = ROOT / "docs/recherche/08-kosten"
TAGS = ROOT / "docs/recherche/03-tags/README.md"
SECTION = "## Alle Quellen"


def source_rows():
    """Liefert {Nr: Zeilentext} aus der Quellentabelle (nur Zeilen mit Nummer)."""
    text = QUELLEN.read_text(encoding="utf-8").split(SECTION, 1)[1]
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
        # alle Kosten-Seiten (Preisquellen nur vor der Tabelle) und die Tag-Seite
        refs = references(QUELLEN, before_section=True) | references(TAGS)
        for md in KOSTEN_DIR.rglob("*.md"):
            if md != QUELLEN:
                refs |= references(md)
        self.assertTrue(refs, "keine Referenzen gefunden")
        self.assertLessEqual(refs, set(rows), f"fehlend: {refs - set(rows)}")

    def test_gesamt_auf_unterseiten_wie_in_quellen(self):
        rows = source_rows()
        gesamt = {n: re.sub(r"\s*\([A-Z]{2}\)$", "", r.strip("|").split("|")[3].strip())
                  for n, r in rows.items()}
        diff = []
        for page in ["esp-boards/README.md", "zubehoer/README.md"]:
            idx = None
            for line in (KOSTEN_DIR / page).read_text(encoding="utf-8").splitlines():
                cells = [c.strip() for c in line.strip().strip("|").split("|")]
                if not line.startswith("|"):
                    idx = None
                elif "Gesamt ca. inkl. Versand/Zoll" in cells:
                    idx = cells.index("Gesamt ca. inkl. Versand/Zoll")
                elif idx is not None and not set(line) <= set("|-: "):
                    refs = re.findall(r"\[(\d+)\]", cells[-1])
                    if len(refs) == 1 and cells[idx] != gesamt[int(refs[0])]:
                        diff.append(f"{page}: {cells[0]} {cells[idx]} != {gesamt[int(refs[0])]}")
        self.assertEqual(diff, [])


if __name__ == "__main__":
    unittest.main()
