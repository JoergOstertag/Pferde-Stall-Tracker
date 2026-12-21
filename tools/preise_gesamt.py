"""Gesamtpreis je Quelle inkl. Versand, Zoll und Einfuhrumsatzsteuer.

Vorgabe des Nutzers: Bei Preisen immer Zoll und Versandkosten einrechnen.
Das Skript ergänzt die Tabelle "Alle Quellen" in
docs/recherche/08-kosten/quellen.md um die Spalte "Gesamt ca. inkl. Versand/Zoll"
(für eine Bestellung der angegebenen Menge, also z. B. ein 3er-Pack).
Es ist idempotent (die Spalte wird bei jedem Lauf neu berechnet).

Aufruf aus dem Repo-Hauptverzeichnis (nach tools/preise_euro.py):
    python3 tools/preise_gesamt.py
Am Ende werden alle Tabellen nach Kosten sortiert (tools/kosten_tabellen.py).

Rechenregeln (Stand 2026-12, Lieferung nach Deutschland, Privatkauf):
- Händler in DE/EU: Preis brutto + Versand (Schätzung je Herkunft).
  Nettopreise (z. B. Firmenshops) bekommen 19 % MwSt.
- Nicht-EU (CN, US, UK, IN, AU): seit 1.7.2026 pauschal 3 € Zoll je Warenart
  bei Sendungen unter 150 € (IHK, EU-Kommission). Darauf 19 %
  Einfuhrumsatzsteuer auf (Ware + Versand + Zoll) und eine
  Bearbeitungsgebühr des Paketdienstes (Schätzung 6 €).
Versandkosten sind SCHÄTZUNGEN je Herkunftsland, keine Shop-Angaben.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kosten_tabellen as kt   # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
# Preisquellen-Tabelle (eigene Seite unter 08-kosten)
QUELLEN = ROOT / "docs/recherche/08-kosten/quellen.md"
SECTION = "## Alle Quellen"
COL = "Gesamt ca. inkl. Versand/Zoll"

MWST = 0.19
ZOLL_PAUSCHAL = 3.0        # € je Warenart, Sendungen < 150 €, seit 1.7.2026
BEARBEITUNG = 6.0          # € Auslagenpauschale Paketdienst (Schätzung)
# Versand je Herkunft (Schätzung, 1 kleines Paket)
VERSAND = {"DE": 5.0, "EU": 8.0, "CN": 8.0, "US": 20.0, "UK": 15.0, "IN": 15.0, "AU": 25.0}
EU = {"DE", "EU"}

# Quelle Nr. -> Herkunft des Händlers
HERKUNFT = {
    1: "CN", 2: "US", 3: "CN", 4: "US", 5: "UK", 6: "DE", 7: "US", 8: "DE", 9: "EU",
    10: "DE", 11: "DE", 12: "DE", 13: "DE", 14: "CN", 15: "US", 16: "CN", 17: "IN",
    18: "CN", 19: "CN", 20: "UK", 21: "UK", 22: "EU", 23: "DE", 24: "DE", 25: "EU",
    26: "DE", 27: "DE", 28: "DE", 29: "EU", 30: "DE", 31: "DE", 32: "EU", 33: "DE",
    34: "DE", 35: "EU", 36: "EU", 37: "EU", 38: "US", 39: "EU", 40: "CN", 41: "CN",
    42: "EU", 43: "CN", 44: "AU", 45: "DE", 46: "DE", 47: "DE", 48: "DE", 49: "EU",
    50: "DE", 51: "CN", 52: "CN", 53: "CN", 54: "CN", 55: "DE", 56: "DE", 57: "DE",
    58: "DE", 59: "DE", 60: "DE", 61: "EU", 62: "CN", 63: "CN",
}
# Quellen mit Nettopreis (ohne MwSt.)
NETTO = {26, 37}


def landed(price_eur, origin, netto=False):
    """Gesamtpreis in € für 1 Stück inkl. Versand, Zoll und Steuer."""
    ship = VERSAND[origin]
    if origin in EU:
        return price_eur * (1 + MWST if netto else 1) + ship
    zoll = ZOLL_PAUSCHAL if price_eur < 150 else 0.0   # darüber: Tarifzoll, hier vernachlässigt
    return (price_eur + ship + zoll) * (1 + MWST) + BEARBEITUNG


_NUM = r"\d+(?:,\d+)?"


def euro_range(cell):
    """Euro-Preis (Spanne) aus einer Preiszelle: bevorzugt der "(≈ … €)"-Wert."""
    m = re.search(rf"≈ ({_NUM})(?:–({_NUM}))? €", cell) or re.search(rf"({_NUM})(?:–({_NUM}))? €", cell)
    if not m:
        return None
    a = float(m.group(1).replace(",", "."))
    b = float(m.group(2).replace(",", ".")) if m.group(2) else a
    return a, b


def fmt(v):
    return f"{v:.0f} €" if v >= 10 else f"{v:.2f} €".replace(".", ",")


def total_cell(nr, price_cell, unit_cell):
    """Inhalt der Gesamt-Spalte für eine Quellenzeile."""
    rng = euro_range(price_cell)
    if rng is None or "Info" in unit_cell or nr not in HERKUNFT:
        return "–"
    # Mehrstückpreise ("3er-Pack", "2 Stück") auf 1 Stück umrechnen ginge nur
    # mit Zusatzwissen; hier zählt der Bestellwert wie angegeben.
    o = HERKUNFT[nr]
    lo, hi = (landed(v, o, nr in NETTO) for v in rng)
    txt = fmt(lo) if abs(hi - lo) < 0.5 else f"{fmt(lo)[:-2]}–{fmt(hi)}"
    return f"{txt} ({o})"


def update(text):
    """Fügt die Gesamt-Spalte in die Quellentabelle ein bzw. berechnet sie neu.

    Danach werden alle Tabellen nach Kosten sortiert (tools/kosten_tabellen.py).
    Geschützte Leerzeichen aus dieser Sortierung werden vorher zurückgewandelt,
    damit die Preis-Muster hier mit normalen Leerzeichen arbeiten können.
    """
    head, sep, rest = kt.normalize(text).partition(SECTION)
    lines = rest.split("\n")
    out = []
    for line in lines:
        if not line.startswith("|"):
            out.append(line)
            continue
        cells = line.strip().strip("|").split("|")
        cells = [c.strip() for c in cells]
        has_col = len(cells) == 7
        if cells[0] == "Nr.":
            cells = cells[:3] + [COL] + cells[3 + has_col:]
        elif set(cells[0]) <= {"-"}:
            cells = ["---"] * 7
        elif cells[0].isdigit():
            nr = int(cells[0])
            unit = cells[4 if has_col else 3]
            cells = cells[:3] + [total_cell(nr, cells[2], unit)] + cells[3 + has_col:]
        else:                                   # Zwischenüberschrift
            cells = cells[:1] + [""] * 6
        out.append("| " + " | ".join(cells) + " |")
    return kt.process(head + sep + "\n".join(out))


def main():
    t = QUELLEN.read_text(encoding="utf-8")
    new = update(t)
    if new != t:
        QUELLEN.write_text(new, encoding="utf-8")
        print("aktualisiert:", QUELLEN.relative_to(ROOT))


if __name__ == "__main__":
    main()
