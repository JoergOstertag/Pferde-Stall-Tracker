"""Preisrahmen der Einzelkomponenten je Ausbaustufe (erster Test bis Produktivbetrieb).

Auftrag des Nutzers (2026-12-28): "Recherchiere den preislichen Rahmen der
Einzelkomponenten für den ersten Test und für einen späteren Produktivbetrieb."

Das Skript rechnet für jede Ausbaustufe aus, was jedes Teil in der nötigen
Menge kostet, und schreibt die Tabellen in docs/recherche/08-kosten/rahmen.md
(zwischen den Markierungen ANFANG/ENDE; der Text davor und danach bleibt).

Woher die Preise kommen:
- Teile mit Quelle [n]: Stückpreis aus der Spalte "Preis" in quellen.md
  (eine Stelle für jeden Preis). Gesamtpreis für q Stück in EINER Bestellung
  mit den Regeln aus tools/preise_gesamt.py (Versand einmal, bei Nicht-EU
  Zoll, Einfuhrumsatzsteuer, Bearbeitungsgebühr). Mehrere Quellen [n][m]:
  Spanne vom günstigsten bis zum teuersten Angebot.
- Teile ohne Quelle: *Schätzung* je Stück, schon inkl. Versand.
Jedes Teil zählt als eigene Bestellung; wer mehrere Teile beim selben
Händler bestellt, spart Versand. Die Summen liegen also eher oben.

Stufen (Mengen in POSTEN):
- mini:   erster Test, 1 Koppel-Station (Yagi) + 1 Hof-Station, 1 Powerline-AP
- phase1: 7 Stationen an den Gebäuden, 4 Powerline-WLAN-APs (wie README)
- prod_a: Produktiv, Netz wie Phase 1 (Powerline), dazu Ersatzteile, Druck-
          ausgleich gegen Kondenswasser, eigener Home-Assistant-Rechner, USV
- prod_b: Produktiv mit LAN/PoE zu den 4 Koppel-Stationen (Kabel, PoE-Switch,
          Überspannungsschutz), Powerline nur noch für die 3 Hof-Stationen
          (AP-Halle für HO, AP-Hof-Nord, AP-Garage; AP-West entfällt)

Aufruf (nach tools/preise_euro.py und tools/preise_gesamt.py):
    python3 tools/preisrahmen.py
Idempotent. Laufzeit: liest zwei Markdown-Dateien, unter 0,1 s.
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kosten_tabellen as kt   # noqa: E402
import preise_gesamt as pg     # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
SEITE = ROOT / "docs/recherche/08-kosten/rahmen.md"
ANFANG = "<!-- preisrahmen:anfang (erzeugt mit tools/preisrahmen.py, nicht von Hand ändern) -->"
ENDE = "<!-- preisrahmen:ende -->"

STUFEN = ("mini", "phase1", "prod_a", "prod_b")
STUFEN_TITEL = {"mini": "Erster Test", "phase1": "Phase 1",
                "prod_a": "Produktiv A (Powerline)", "prod_b": "Produktiv B (LAN/PoE)"}

# Strompreis für die laufenden Kosten (Annahme, Haushaltstarif Ende 2026)
STROMPREIS = 0.35            # €/kWh
STUNDEN_JAHR = 24 * 365

# Posten: (Gruppe, Teil, Quellen [n] oder (lo, hi) Schätzung je Stück inkl.
# Versand, Mengen je Stufe, Leistung je Stück in W (lo, hi) oder None,
# Bemerkung). Gruppe "Zentrale" wird getrennt summiert: viele Höfe haben
# Home Assistant schon.
POSTEN = [
    ("Stationen", "ESP32-C6-Board (Hof-Station, Platinenantenne)", [59, 60, 61],
     {"mini": 1, "phase1": 3, "prod_a": 4, "prod_b": 4}, (0.5, 1.0),
     "Produktiv: 1 Ersatz"),
    ("Stationen", "Olimex ESP32-POE-ISO-EA (Koppel-Station, u.FL)", [49],
     {"mini": 1, "phase1": 4, "prod_a": 5, "prod_b": 5}, (1.0, 1.5),
     "Produktiv: 1 Ersatz; B: Strom über PoE"),
    ("Stationen", "Gehäuse IP66 (Sonoff R2 Box)", [34],
     {"mini": 2, "phase1": 7, "prod_a": 7, "prod_b": 7}, None, ""),
    ("Stationen", "Druckausgleichselement + Kabelverschraubung", (3, 6),
     {"prod_a": 7, "prod_b": 7}, None, "*Schätzung*; gegen Kondenswasser im Dauerbetrieb"),
    ("Stationen", "USB-Netzteil 5 V (Markenware)", [50],
     {"mini": 2, "phase1": 7, "prod_a": 8, "prod_b": 4}, None,
     "B: nur Hof-Stationen + 1 Ersatz"),
    ("Stationen", "Yagi-Richtantenne 2,4 GHz, ca. 14 dBi", [27, 28],
     {"mini": 1, "phase1": 3, "prod_a": 3, "prod_b": 3}, None, ""),
    ("Stationen", "u.FL-auf-SMA-Adapterkabel", (7, 10),
     {"mini": 1, "phase1": 3, "prod_a": 3, "prod_b": 3}, None, "*Schätzung*; für die Yagis"),
    ("Stationen", "Panel-Antenne 9 dBi mit Adapterkabel (ON)", (15, 30),
     {"phase1": 1, "prod_a": 1, "prod_b": 1}, None, "*Schätzung*"),
    ("Netzwerk", "Powerline-Set Basis + 1 WLAN-AP (TL-WPA4220)", [45],
     {"mini": 1, "prod_b": 1}, (5.0, 7.0), "B: AP-Garage (GS)"),
    ("Netzwerk", "Powerline-Set Basis + 2 WLAN-APs (TL-WPA4220T)", [46],
     {"phase1": 2, "prod_a": 2, "prod_b": 1}, (8.0, 12.0), "B: AP-Halle (für HO) und AP-Hof-Nord"),
    ("Netzwerk", "PoE-Switch 8 Ports, 4 × PoE+ (TL-SG1008P)", [68],
     {"prod_b": 1}, (2.0, 4.0), "genau 4 PoE-Ports für 4 Koppel-Stationen"),
    ("Netzwerk", "Cat7-Verlegekabel outdoor, 100-m-Rolle", [69],
     {"prod_b": 2}, None, "*Annahme*: 4 Kabelwege zusammen bis 200 m"),
    ("Netzwerk", "Überspannungsschutz LAN/PoE (ETH-SP-G2)", [71],
     {"prod_b": 8}, None, "an beiden Enden jedes Außenkabels"),
    ("Netzwerk", "RJ45-Stecker feldkonfektionierbar", (3, 6),
     {"prod_b": 8}, None, "*Schätzung*"),
    ("Netzwerk", "Kabelschutzrohr Erdverlegung, 50 m", [70],
     {"prod_b": 1}, None, "nur falls ein Kabel durch die Erde muss"),
    ("Zentrale", "Raspberry Pi 5, 8 GB", [66],
     {"mini": 1, "phase1": 1}, (3.0, 5.0), "für Tests; oder vorhandener PC"),
    ("Zentrale", "Netzteil, Gehäuse, SSD/SD-Karte für den Raspberry Pi", (35, 55),
     {"mini": 1, "phase1": 1}, None, "*Schätzung*"),
    ("Zentrale", "Home Assistant Green", [65],
     {"prod_a": 1, "prod_b": 1}, (2.0, 3.0), "fertig, mit Support; Alternative Mini-PC N100 [67]"),
    ("Zentrale", "USV 750 VA (APC BX750MI-GR)", [72],
     {"prod_a": 1, "prod_b": 1}, (3.0, 5.0), "für Router, Home Assistant, Switch; Eigenverbrauch"),
]

# Tags je Pferd: (Tag, Quelle, Bestellmenge in einer Sendung)
TAGS = [
    ("billiger IP67-Tag aus China (AblueTech nRF52, CR2477)", 16, 10),
    ("Feasycom FSC-BP108B (IP67, Batterie wechselbar)", 54, 10),
    ("Confidex Viking Slim (IP67, aus der EU)", 22, 10),
    ("Blue Charm BC04P (IP67, Coded PHY, Bewegungssensor)", 56, 1),
]
ERSATZ_TAGS = 0.3            # Produktiv: 30 % Ersatz, Pferde verlieren Tags
BEFESTIGUNG = (1, 5)         # € je Tag, *Schätzung*: Lederschlaufe, Kabelbinder, Schrumpfschlauch
TEST_TAGS = (16, 5)          # erster Test: 5 billige Tags in einer Sendung


def stueckpreise(text):
    """{Nr: (lo, hi) Stückpreis in €} aus der Quellentabelle (Spalte Preis)."""
    return {n: pg.euro_range(preis) for n, (preis, _) in pg.source_table(text).items()
            if pg.euro_range(preis)}


def kosten(quelle, menge, preise):
    """(lo, hi) in € für `menge` Stück in einer Bestellung, inkl. Versand/Zoll."""
    if menge == 0:
        return (0.0, 0.0)
    if isinstance(quelle, tuple):                      # Schätzung je Stück inkl. Versand
        return (quelle[0] * menge, quelle[1] * menge)
    werte = []
    for n in quelle:
        lo, hi = preise[n]
        o = pg.HERKUNFT[n]
        werte.append((pg.landed(lo * menge, o, n in pg.NETTO),
                      pg.landed(hi * menge, o, n in pg.NETTO)))
    return (min(w[0] for w in werte), max(w[1] for w in werte))


def euro(lo, hi):
    """Spanne in ganzen Euro, z. B. "115–185 €"."""
    lo, hi = round(lo), round(hi)
    return f"{lo} €" if lo == hi else f"{lo}–{hi} €"


def quellen_text(quelle):
    return "*Schätzung*" if isinstance(quelle, tuple) else "".join(f"[{n}]" for n in quelle)


def summen(preise, gruppen=None):
    """{Stufe: (lo, hi)} über alle Posten (oder nur die genannten Gruppen)."""
    s = {st: [0.0, 0.0] for st in STUFEN}
    for gruppe, _, quelle, mengen, _, _ in POSTEN:
        if gruppen and gruppe not in gruppen:
            continue
        for st in STUFEN:
            lo, hi = kosten(quelle, mengen.get(st, 0), preise)
            s[st][0] += lo
            s[st][1] += hi
    return {st: tuple(v) for st, v in s.items()}


def leistung(stufe):
    """(lo, hi) Dauerleistung in W einer Stufe (nur Posten mit Leistungsangabe).
    Ersatzteile liegen im Schrank: je Teil zählt höchstens die Menge in Betrieb."""
    in_betrieb = {"ESP32-C6-Board (Hof-Station, Platinenantenne)": 3,
                  "Olimex ESP32-POE-ISO-EA (Koppel-Station, u.FL)": 4}
    lo = hi = 0.0
    for _, teil, _, mengen, watt, _ in POSTEN:
        if watt:
            q = min(mengen.get(stufe, 0), in_betrieb.get(teil, 99))
            lo += q * watt[0]
            hi += q * watt[1]
    return lo, hi


def tabelle_posten(preise):
    kopf = ["Teil", "Preis je Stück", "Gesamt je Stück inkl. Versand/Zoll"] + \
           [STUFEN_TITEL[s] for s in STUFEN] + ["Bemerkung", "Quelle"]
    zeilen = ["| " + " | ".join(kopf) + " |", "|" + "---|" * len(kopf)]
    for gruppe in ("Stationen", "Netzwerk", "Zentrale"):
        titel = {"Zentrale": "Zentrale (nur falls Home Assistant noch nicht läuft)"}.get(gruppe, gruppe)
        zeilen.append("| **" + titel + "** |" + " |" * (len(kopf) - 1))
        for g, teil, quelle, mengen, _, bem in POSTEN:
            if g != gruppe:
                continue
            if isinstance(quelle, tuple):
                stueck = euro(*quelle)
            else:
                stueck = euro(min(preise[n][0] for n in quelle), max(preise[n][1] for n in quelle))
            zelle = [f"{mengen[s]} × · {euro(*kosten(quelle, mengen[s], preise))}" if mengen.get(s) else "–"
                     for s in STUFEN]
            zeilen.append("| " + " | ".join([teil, stueck, euro(*kosten(quelle, 1, preise))] + zelle
                                            + [bem, quellen_text(quelle)]) + " |")
    for titel, gruppen in (("Summe Stationen und Netz", {"Stationen", "Netzwerk"}),
                           ("Summe Zentrale", {"Zentrale"}),
                           ("Summe gesamt ohne Tags", None)):
        s = summen(preise, gruppen)
        zeilen.append("| **" + titel + "** | | | " +
                      " | ".join(f"**{euro(*s[st])}**" for st in STUFEN) + " | | |")
    return zeilen


def tag_je_stueck(nr, menge, preise):
    lo, hi = kosten([nr], menge, preise)
    return lo / menge, hi / menge


def tabelle_tags(preise):
    kopf = ["Tag", "Gesamt je Tag inkl. Versand/Zoll", "Bestellung", "Produktiv je Pferd (30 % Ersatz, Befestigung)", "Quelle"]
    zeilen = ["| " + " | ".join(kopf) + " |", "|" + "---|" * len(kopf)]
    for name, nr, menge in TAGS:
        lo, hi = tag_je_stueck(nr, menge, preise)
        jp = (lo * (1 + ERSATZ_TAGS) + BEFESTIGUNG[0], hi * (1 + ERSATZ_TAGS) + BEFESTIGUNG[1])
        zeilen.append("| " + " | ".join([name, euro(lo, hi), f"{menge} Stück in einer Sendung" if menge > 1 else "einzeln",
                                         euro(*jp), f"[{nr}]"]) + " |")
    return zeilen


def tabelle_strom():
    kopf = ["Stufe", "Dauerleistung ca.", "Strom im Jahr ca.", "Kosten im Jahr ca."]
    zeilen = ["| " + " | ".join(kopf) + " |", "|---|---|---|---|"]
    for st in STUFEN:
        lo, hi = leistung(st)
        kwh = (lo * STUNDEN_JAHR / 1000, hi * STUNDEN_JAHR / 1000)
        zeilen.append(f"| {STUFEN_TITEL[st]} | {lo:.0f}–{hi:.0f} W | {kwh[0]:.0f}–{kwh[1]:.0f} kWh | "
                      f"{euro(kwh[0] * STROMPREIS, kwh[1] * STROMPREIS)} |")
    return zeilen


def block(preise):
    """Erzeugter Teil der Seite (Markdown zwischen ANFANG und ENDE)."""
    lo, hi = tag_je_stueck(*TEST_TAGS, preise)
    test = kosten([TEST_TAGS[0]], TEST_TAGS[1], preise)
    teile = [
        ANFANG, "",
        "### Teile je Stufe", "",
        "Zelle = Menge × · Gesamtpreis dieser Menge in einer Bestellung inkl. Versand/Zoll.", "",
        *tabelle_posten(preise), "",
        "### Tags", "",
        f"Erster Test: {TEST_TAGS[1]} billige Tags [{TEST_TAGS[0]}] in einer Sendung, zusammen ca. "
        f"{euro(*test)} (ca. {euro(lo, hi)} je Tag). Produktiv je Pferd: ein Tag, "
        f"{round(ERSATZ_TAGS * 100)} % Ersatz für verlorene Tags und eine Befestigung am Halfter "
        f"(*Schätzung* {euro(*BEFESTIGUNG)}).", "",
        *tabelle_tags(preise), "",
        "### Laufende Kosten: Strom", "",
        f"Dauerleistung der Teile mit Netzanschluss (*Schätzung* je Teil, Ersatzteile nicht "
        f"eingeschaltet), Strompreis *Annahme* {STROMPREIS:.2f} €/kWh.".replace(".", ",", 1), "",
        *tabelle_strom(), "",
        ENDE,
    ]
    return "\n".join(teile)


def update(text, quellen):
    """Ersetzt den Block zwischen ANFANG und ENDE (oder hängt ihn an)."""
    preise = stueckpreise(quellen)
    neu = block(preise)
    text = kt.normalize(text)
    if ANFANG in text and ENDE in text:
        vor, rest = text.split(ANFANG, 1)
        nach = rest.split(ENDE, 1)[1]
        text = vor + neu + nach
    else:
        text = text.rstrip("\n") + "\n\n" + neu + "\n"
    return kt.process(text)


def main():
    quellen = pg.QUELLEN.read_text(encoding="utf-8")
    alt = SEITE.read_text(encoding="utf-8") if SEITE.exists() else ""
    neu = update(alt, quellen)
    if neu != alt:
        SEITE.write_text(neu, encoding="utf-8")
        print("aktualisiert:", SEITE.relative_to(ROOT))


if __name__ == "__main__":
    main()
