# Preisrahmen: erster Test bis Produktivbetrieb

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gekauft oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-28.
> Zurück zur [Kostenübersicht](README.md).

Was jedes Teil in jeder Ausbaustufe kostet, **inkl. Versand und Zoll**. Die Tabellen
unten rechnet [`tools/preisrahmen.py`](../../../tools/preisrahmen.py) aus den
Stückpreisen der [Preisquellen](quellen.md); Mengen und Schätzungen stehen im Skript.
Jedes Teil zählt als eigene Bestellung. Wer mehrere Teile beim selben Händler
bestellt, spart Versand, die Summen liegen also eher oben.

## Die vier Stufen

| Stufe | Was | Netz | Wofür |
|---|---|---|---|
| **Erster Test** | 1 Koppel-Station mit Yagi (Olimex) + 1 Hof-Station (ESP32-C6), 5 Test-Tags | 1 Powerline-WLAN-AP | Klappt Bermuda am Hof? Reicht die Yagi über die Koppel? Hält das WLAN hinter der Antenne? |
| **Phase 1** | 7 Stationen an den Gebäuden ([Stationen](../06-stationen/README.md#phase-1-nur-gebäude)) | 4 Powerline-WLAN-APs | Werden die 5 Standorte zuverlässig erkannt? |
| **Produktiv A** | wie Phase 1, dazu Ersatzteile (1 Hof-, 1 Koppel-Board, 1 Netzteil), Druckausgleich gegen Kondenswasser, Home Assistant Green, USV | Powerline wie Phase 1 | Dauerbetrieb, ohne Kabel zu verlegen |
| **Produktiv B** | wie A, die 4 Koppel-Stationen aber per LAN-Kabel mit Strom über PoE | PoE-Switch, Cat7-Kabel, Überspannungsschutz an beiden Kabelenden; Powerline nur noch für die 3 Hof-Stationen | Dauerbetrieb, robuster als Powerline; in ESPHome nur `NETZ` umstellen ([`tools/ha_config.py`](../../../tools/ha_config.py)) |

Die Zentrale (Home-Assistant-Rechner) ist getrennt summiert: läuft am Hof schon
Home Assistant, fällt sie weg. Für Test und Phase 1 genügt ein Raspberry Pi 5
oder ein vorhandener PC, für den Dauerbetrieb ist ein fertiger Home Assistant
Green bequemer (Alternative mit mehr Leistung: Mini-PC mit Intel N100 [67]).

<!-- preisrahmen:anfang (erzeugt mit tools/preisrahmen.py, nicht von Hand ändern) -->

### Teile je Stufe

Zelle = Menge × · Gesamtpreis dieser Menge in einer Bestellung inkl. Versand/Zoll.

| Teil | Preis je Stück | Gesamt je Stück inkl. Versand/Zoll | Erster Test | Phase 1 | Produktiv A (Powerline) | Produktiv B (LAN/PoE) | Bemerkung | Quelle |
|---|---|---|---|---|---|---|---|---|
| **Stationen** |  |  |  |  |  |  |  |  |
| Druckausgleichselement + Kabelverschraubung | 3–⁠6 € | 3–⁠6 € | – | – | 7 × · 21–42 € | 7 × · 21–42 € | *Schätzung*; gegen Kondenswasser im Dauerbetrieb | *Schätzung* |
| u.FL-auf-SMA-Adapterkabel | 7–⁠10 € | 7–⁠10 € | 1 × · 7–10 € | 3 × · 21–30 € | 3 × · 21–30 € | 3 × · 21–30 € | *Schätzung*; für die Yagis | *Schätzung* |
| Gehäuse IP66 (Sonoff R2 Box) | 7 € | 12 € | 2 × · 19 € | 7 × · 53 € | 7 × · 53 € | 7 × · 53 € |  | [34] |
| USB-Netzteil 5 V (Markenware) | 8–⁠9 € | 12–⁠14 € | 2 × · 20–23 € | 7 × · 58–68 € | 8 × · 65–77 € | 4 × · 35–41 € | B: nur Hof-Stationen + 1 Ersatz | [50] |
| ESP32-C6-Board (Hof-Station, Platinenantenne) | 7–⁠9 € | 14–⁠15 € | 1 × · 14–15 € | 3 × · 28–32 € | 4 × · 35–41 € | 4 × · 35–41 € | Produktiv: 1 Ersatz | [59][60][61] |
| Panel-Antenne 9 dBi mit Adapterkabel (ON) | 15–⁠30 € | 15–⁠30 € | – | 1 × · 15–30 € | 1 × · 15–30 € | 1 × · 15–30 € | *Schätzung* | *Schätzung* |
| Yagi-Richtantenne 2,4 GHz, ca. 14 dBi | 30–⁠48 € | 35–⁠53 € | 1 × · 35–53 € | 3 × · 95–148 € | 3 × · 95–148 € | 3 × · 95–148 € |  | [27][28] |
| Olimex ESP32-POE-ISO-EA (Koppel-Station, u.FL) | 33 € | 41 € | 1 × · 41 € | 4 × · 139 € | 5 × · 171 € | 5 × · 171 € | Produktiv: 1 Ersatz; B: Strom über PoE | [49] |
| **Netzwerk** |  |  |  |  |  |  |  |  |
| RJ45-Stecker feldkonfektionierbar | 3–⁠6 € | 3–⁠6 € | – | – | – | 8 × · 24–48 € | *Schätzung* | *Schätzung* |
| Überspannungsschutz LAN/PoE (ETH-SP-G2) | 12 € | 17 € | – | – | – | 8 × · 104 € | an beiden Enden jedes Außenkabels | [71] |
| PoE-Switch 8 Ports, 4 × PoE+ (TL-SG1008P) | 39–⁠46 € | 44–⁠51 € | – | – | – | 1 × · 44–51 € | genau 4 PoE-Ports für 4 Koppel-Stationen | [68] |
| Powerline-Set Basis + 1 WLAN-AP (TL-WPA4220) | 65–⁠69 € | 70–⁠74 € | 1 × · 70–74 € | – | – | 1 × · 70–74 € | B: AP-Garage (GS) | [45] |
| Kabelschutzrohr Erdverlegung, 50 m | 70 € | 75 € | – | – | – | 1 × · 75 € | nur falls ein Kabel durch die Erde muss | [70] |
| Powerline-Set Basis + 2 WLAN-APs (TL-WPA4220T) | 80 € | 85 € | – | 2 × · 165 € | 2 × · 165 € | 1 × · 85 € | B: AP-Halle (für HO) und AP-Hof-Nord | [46] |
| Cat7-Verlegekabel outdoor, 100-m-Rolle | 90 € | 95 € | – | – | – | 2 × · 185 € | *Annahme*: 4 Kabelwege zusammen bis 200 m | [69] |
| **Zentrale (nur falls Home Assistant noch nicht läuft)** |  |  |  |  |  |  |  |  |
| Netzteil, Gehäuse, SSD/SD-Karte für den Raspberry Pi | 35–⁠55 € | 35–⁠55 € | 1 × · 35–55 € | 1 × · 35–55 € | – | – | *Schätzung* | *Schätzung* |
| USV 750 VA (APC BX750MI-GR) | 85 € | 90 € | – | – | 1 × · 90 € | 1 × · 90 € | für Router, Home Assistant, Switch; Eigenverbrauch | [72] |
| Raspberry Pi 5, 8 GB | 85 € | 93 € | 1 × · 93 € | 1 × · 93 € | – | – | für Tests; oder vorhandener PC | [66] |
| Home Assistant Green | 180 € | 185 € | – | – | 1 × · 185 € | 1 × · 185 € | fertig, mit Support; Alternative Mini-PC N100 [67] | [65] |
| **Summe Stationen und Netz** |  |  | **205–234 €** | **573–664 €** | **641–757 €** | **1033–1178 €** |  |  |
| **Summe Zentrale** |  |  | **128–148 €** | **128–148 €** | **275 €** | **275 €** |  |  |
| **Summe gesamt ohne Tags** |  |  | **333–382 €** | **701–812 €** | **916–1032 €** | **1308–1453 €** |  |  |

### Tags

Erster Test: 5 billige Tags [16] in einer Sendung, zusammen ca. 43 € (ca. 9 € je Tag). Produktiv je Pferd: ein Tag, 30 % Ersatz für verlorene Tags und eine Befestigung am Halfter (*Schätzung* 1–5 €).

| Tag | Gesamt je Tag inkl. Versand/Zoll | Bestellung | Produktiv je Pferd (30 % Ersatz, Befestigung) | Quelle |
|---|---|---|---|---|
| billiger IP67-Tag aus China (AblueTech nRF52, CR2477) | 7 € | 10 Stück in einer Sendung | 10–14 € | [16] |
| Feasycom FSC-BP108B (IP67, Batterie wechselbar) | 11 € | 10 Stück in einer Sendung | 15–19 € | [54] |
| Confidex Viking Slim (IP67, aus der EU) | 27 € | 10 Stück in einer Sendung | 36–40 € | [22] |
| Blue Charm BC04P (IP67, Coded PHY, Bewegungssensor) | 64–⁠68 € | einzeln | 84–93 € | [56] |

### Laufende Kosten: Strom

Dauerleistung der Teile mit Netzanschluss (*Schätzung* je Teil, Ersatzteile nicht eingeschaltet), Strompreis *Annahme* 0,35 €/kWh.

| Stufe | Dauerleistung ca. | Strom im Jahr ca. | Kosten im Jahr ca. |
|---|---|---|---|
| Erster Test | 10–14 W | 83–127 kWh | 29–44 € |
| Phase 1 | 24–38 W | 215–333 kWh | 75–117 € |
| Produktiv A (Powerline) | 26–41 W | 232–359 kWh | 81–126 € |
| Produktiv B (LAN/PoE) | 26–40 W | 223–350 kWh | 78–123 € |

<!-- preisrahmen:ende -->

## Einordnung

- **Erster Test:** Den größten Teil machen die Koppel-Station (Olimex + Yagi) und
  der Powerline-AP aus. Mit vorhandenem PC für Home Assistant und vorhandenem
  WLAN an der Station wird es deutlich billiger.
- **Vom Test zu Phase 1:** Alles aus dem Test wird weiterverwendet, nichts ist
  Wegwerfware. Das gilt auch für Phase 1 → Produktiv A.
- **A oder B?** B kostet einmalig rund 300–350 € mehr (Kabel, Switch,
  Überspannungsschutz), braucht weniger Netzteile und weniger Strom und hängt
  nicht davon ab, wie gut Powerline im Stallnetz funktioniert (gleicher Zähler,
  FI-Schalter, Störungen durch Weidezaungeräte und Motoren). Die Kabellänge ist
  eine *Annahme*; vor dem Kauf die Wege messen. Muss ein Kabel durch die Erde,
  kommt das Schutzrohr dazu, sonst fällt es weg.
- **Blitz und Überspannung:** Kabel an Außenwänden und zu den Antennen holen bei
  Gewittern Überspannung ins Netz. Deshalb in B ein Schutz an jedem Kabelende,
  die USV schützt zusätzlich Router, Home Assistant und Switch.
- **Tags:** Der größte laufende Posten bei vielen Pferden. Billige China-Tags
  kosten produktiv ca. 10–14 € je Pferd, robuste Markentags aus der EU 36–40 €.
  Erst im Test zeigen, welche am Halfter halten und dicht bleiben
  ([Tags](tags/README.md#kaufempfehlung)).
- **Batterien:** CR2477 halten bei 10 s Sendeintervall mehrere Jahre
  ([Tags → Batterielaufzeit](../03-tags/README.md#batterielaufzeit-des-tags-schätzung));
  eine Ersatzzelle kostet wenige Euro (*Schätzung*), je Pferd also etwa 1 € im Jahr.
- **Nicht eingerechnet:** Montagematerial (Halter, Schrauben, Kabelkanal),
  Arbeitszeit, ein Elektriker für neue Außensteckdosen, Router/Internet.
