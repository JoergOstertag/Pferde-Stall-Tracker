"""Sortiert die Preistabellen in den Recherche-Dokumenten nach Kosten.

Dokumente: alle Seiten unter docs/recherche/08-kosten/ (Übersicht, Preisquellen,
Tags, ESP-Boards, Fertiggeräte, Zubehör). Nur Tabellen mit einer
Preisspalte werden angefasst, z. B. Laufzeit-Tabellen bleiben, wie sie sind.

Vorgabe des Nutzers: Die Kostentabellen sollen nach Kosten sortiert sein, und
die Tabellen dürfen breiter als die Textspalte werden (lieber breit als
umbrochene Preise).

Was das Skript macht (idempotent, kann beliebig oft laufen):
1. In jeder Tabelle werden die Zeilen innerhalb eines Blocks aufsteigend nach
   dem Euro-Betrag sortiert. Ein Block endet an einer Zwischenüberschrift
   (Zeile, in der nur die erste Zelle gefüllt ist) oder an einer Summenzeile
   ("**Summe …"). Diese Zeilen bleiben an ihrem Platz.
2. Sortierschlüssel ist die Kosten-Spalte: in der Quellentabelle "Gesamt ca."
   (inkl. Versand/Zoll), sonst die erste Spalte, deren Kopf mit "Preis" oder
   "Variante" beginnt. Gewertet wird der kleinste Euro-Betrag der Zelle (bei
   mehreren Angeboten das günstigste; Fremdwährung über "(≈ … €)"). Zeilen
   ohne Preis ("–") kommen ans Blockende, gleiche Preise behalten ihre
   Reihenfolge (stabile Sortierung).
3. In den Kosten-Zellen werden Leerzeichen in Preisangaben ("23 €", "≈ 3,40",
   "ca. 15", "8,50 US$", "€ (CN)") durch geschützte Leerzeichen ersetzt. Dann
   bricht GitHub die Preise nicht mehr um, die Tabelle wird dafür breiter.
   Nach dem Strich in Spannen ("64–68 €") steht ein unsichtbarer
   Wortverbinder (U+2060), damit auch dort nicht umbrochen wird.

Aufruf: wird von tools/preise_gesamt.py am Ende aufgerufen; einzeln:
    python3 tools/kosten_tabellen.py
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
# Alle Kosten-Seiten (Übersicht, Preisquellen, Tags, ESP-Boards, Fertiggeräte, Zubehör)
KOSTEN_DIR = ROOT / "docs/recherche/08-kosten"
QUELLEN = KOSTEN_DIR / "quellen.md"
TAGS = KOSTEN_DIR / "tags/README.md"
FILES = sorted(KOSTEN_DIR.rglob("*.md"))
NBSP = "\u00a0"
# Wortverbinder (unsichtbar): verhindert den Umbruch nach dem Strich in "64–68 €"
WJ = "\u2060"

_NUM = r"\d+(?:,\d+)?"
# Stellen, an denen in Preisangaben nicht umbrochen werden soll
_GLUE = [
    re.compile(rf"(?<=\d) (?=€|US\$|AU\$|£)"),   # 23 €, 8,50 US$
    re.compile(r"(?<=≈) "),                      # ≈ 3,40
    re.compile(r"(?<=\bca\.) "),                 # ca. 15
    re.compile(r"(?<=\bab) (?=\d|ca\.)"),        # ab 79,99 / ab ca. 15
    re.compile(r"(?<=€) (?=\([A-Z]{2}\))"),      # 23 € (CN), nicht "€ (ESP32 …"
    re.compile(r"(?<=\$|£) (?=\(≈)"),            # 8,50 US$ (≈ …)
]
_DASH = re.compile(r"(?<=\d)–(?=\d)")              # 64–68: nach dem Strich nicht umbrechen


def normalize(text):
    """Geschützte Leerzeichen zurück in normale, Wortverbinder entfernen
    (die Preis-Werkzeuge arbeiten mit normalem Text)."""
    return text.replace(NBSP, " ").replace(WJ, "")


def glue(cell):
    """Preisangaben in einer Zelle gegen Umbruch schützen."""
    for rx in _GLUE:
        cell = rx.sub(NBSP, cell)
    return _DASH.sub("–" + WJ, cell)


def euro_value(cell):
    """Kleinster Euro-Betrag einer Zelle für die Sortierung (None = kein Preis).

    Erfasst "23 €", "15–20 €" (unterer Wert) und "(≈ 3,40–6,90 €)";
    Fremdwährungsbeträge ohne Euro-Angabe zählen nicht.
    """
    c = normalize(cell).replace("**", "")
    vals = [float(v.replace(",", ".")) for v in re.findall(rf"({_NUM})(?:–{_NUM})? €", c)]
    return min(vals) if vals else None


def _cells(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _row(cells):
    return "| " + " | ".join(cells) + " |"


def cost_column(header):
    """Index der Kosten-Spalte anhand der Kopfzeile (None = keine Preistabelle)."""
    for i, h in enumerate(header):
        if h.startswith("Gesamt"):
            return i
    for i, h in enumerate(header):
        if h.startswith(("Preis", "Variante")):
            return i
    return None


def price_columns(header):
    """Alle Spalten mit Preisen (Kopf beginnt mit Preis, Gesamt oder Variante)."""
    return {i for i, h in enumerate(header) if h.startswith(("Preis", "Gesamt", "Variante"))}


def _is_fixed(cells):
    """Zwischenüberschrift oder Summenzeile: bleibt stehen, trennt Blöcke."""
    return all(c == "" for c in cells[1:]) or cells[0].startswith("**Summe")


def sort_table(lines):
    """Sortiert eine Markdown-Tabelle (Liste von Zeilen inkl. Kopf)."""
    header = _cells(lines[0])
    col = cost_column(header)
    if col is None:                       # keine Preisspalte: unverändert lassen
        return lines
    price_cols = price_columns(header) | {col}
    out, block = lines[:2], []

    def flush():
        # stabile Sortierung, Zeilen ohne Preis ans Ende
        block.sort(key=lambda r: (euro_value(r[col]) is None, euro_value(r[col]) or 0.0))
        out.extend(_row(r) for r in block)
        block.clear()

    for line in lines[2:]:
        cells = _cells(line)
        if _is_fixed(cells):
            flush()
            out.append(_row(cells))
        else:
            # Preis-Zellen gegen Umbruch schützen; Produktname, Bemerkung
            # und Link bleiben normal umbrechbar
            cells = [glue(c) if i in price_cols else c for i, c in enumerate(cells)]
            block.append(cells)
    flush()
    return out


def process(text):
    """Alle Tabellen eines Dokuments sortieren und Preise schützen."""
    lines = normalize(text).split("\n")
    out, i = [], 0
    while i < len(lines):
        # Tabelle = Kopfzeile "|…|" gefolgt von Trennzeile "|---|…"
        if (lines[i].startswith("|") and i + 1 < len(lines)
                and re.match(r"^\|\s*:?-{3,}", lines[i + 1])):
            j = i + 2
            while j < len(lines) and lines[j].startswith("|"):
                j += 1
            out.extend(sort_table(lines[i:j]))
            i = j
        else:
            out.append(lines[i])
            i += 1
    return "\n".join(out)


def main():
    for f in FILES:
        t = f.read_text(encoding="utf-8")
        new = process(t)
        if new != t:
            f.write_text(new, encoding="utf-8")
            print("sortiert:", f.relative_to(ROOT))


if __name__ == "__main__":
    main()
