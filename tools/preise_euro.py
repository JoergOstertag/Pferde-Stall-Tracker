"""Ergänzt in der Recherche jeden Preis in Fremdwährung um den Euro-Betrag.

Vorgabe des Nutzers: Preise immer in Euro umrechnen. Das Skript sucht Preise
wie "4–8 US$", "23,32 £" oder "74,65 AU$" und hängt " (≈ 3,50–7 €)" an. Es
ist idempotent: bereits umgerechnete Preise bleiben unverändert. Der Test
tests/test_preise_euro.py stellt sicher, dass kein Preis ohne Euro-Wert bleibt.

Aufruf aus dem Repo-Hauptverzeichnis:  python3 tools/preise_euro.py

Wechselkurse: grobe Richtwerte (SCHÄTZUNG), nicht tagesaktuell. Vor dem Kauf
gilt der Preis im Shop. Bei einer Kursänderung KURSE anpassen und die
Klammerwerte vorher entfernen (oder mit --neu neu berechnen).
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kosten_tabellen as kt   # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
FILES = [
    ROOT / "docs/recherche/08-kosten/README.md",
    ROOT / "docs/recherche/06-stationen/fertiggeraete.md",
    ROOT / "docs/recherche/03-tags/README.md",
    ROOT / "docs/recherche/08-kosten/tags/README.md",
]
# Euro je Einheit der Fremdwährung (Schätzung, Stand Recherche 2026-12)
KURSE = {"US$": 0.87, "£": 1.15, "AU$": 0.57}
KURS_HINWEIS = "1 US$ ≈ 0,87 €, 1 £ ≈ 1,15 €, 1 AU$ ≈ 0,57 € (Schätzung)"

# Zahl im deutschen Format: 4 | 4,28 | 114,99
_NUM = r"\d+(?:,\d+)?"
# Preis oder Preisspanne mit Währung, aber nicht wenn schon "(≈ … €)" folgt
# und nicht in einer Kursangabe wie "1 US$ ≈ 0,87 €"
PRICE_RE = re.compile(rf"(?P<a>{_NUM})(?:\s?–\s?(?P<b>{_NUM}))?\s?(?P<cur>US\$|AU\$|£)(?!\s\(≈|\s≈)")
EURO_RE = re.compile(r" \(≈ [^)]*€\)")


def to_float(s):
    return float(s.replace(",", "."))


def fmt_eur(v):
    """Euro-Betrag gerundet: unter 10 € auf 0,10 €, sonst auf ganze Euro."""
    if v < 10:
        s = f"{v:.2f}".replace(".", ",")
        return s[:-1] + "0" if not s.endswith("0") else s
    return f"{round(v):d}"


def annotate(text):
    """Hängt an jeden Fremdwährungspreis den Euro-Wert an."""
    def repl(m):
        k = KURSE[m.group("cur")]
        a = fmt_eur(to_float(m.group("a")) * k)
        if m.group("b"):
            return f"{m.group(0)} (≈ {a}–{fmt_eur(to_float(m.group('b')) * k)} €)"
        return f"{m.group(0)} (≈ {a} €)"
    return PRICE_RE.sub(repl, text)


def missing(text):
    """Liste der Fremdwährungspreise ohne Euro-Wert (für den Test)."""
    return [m.group(0) for m in PRICE_RE.finditer(text)]


def main(neu=False):
    for f in FILES:
        t = f.read_text(encoding="utf-8")
        # sortierte Dokumente enthalten geschützte Leerzeichen: erst normalisieren,
        # danach wieder sortieren/schützen (tools/kosten_tabellen.py)
        new = kt.normalize(t)
        if neu:
            new = EURO_RE.sub("", new)
        new = annotate(new)
        if f in kt.FILES:
            new = kt.process(new)
        if new != t:
            f.write_text(new, encoding="utf-8")
            print(f"aktualisiert: {f.relative_to(ROOT)}")


if __name__ == "__main__":
    main(neu="--neu" in sys.argv)
