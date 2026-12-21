# Stationen: Standorte und Varianten

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

## Phase 1 (nur Gebäude)

Für den ersten Versuch (siehe [Anforderungen → Phase 1](../01-anforderungen/README.md#phase-1--erster-versuch))
genügen 7 Stationen. Alle hängen an einem Gebäude oder an einer Futterstation,
dort ist Strom vorhanden (Vorgabe Nutzer: nichts frei im Feld):

| Station | Montageort | Antenne | Standort |
|---|---|---|---|
| N1 | Gebäude West | Yagi Richtung Nordwiese West | Koppeln Nord |
| N2 | Reithalle Nordwand (Mitte) | Yagi Richtung Nordwiese Ost | Koppeln Nord |
| OF | Reithalle Ostwand (oben) | Yagi Richtung Wiese A fern | Koppeln Ost |
| ON | Reithalle Ostwand (unten) | Panel Richtung Wiese A nah (125°) | Koppeln Ost |
| HO | Futterstation F2 in K11 (Mitte) | Platinenantenne (ESP32-C6) | Heubereich östlich der Halle |
| HN | Futterstation F5 am Hof-Nord | Platinenantenne (ESP32-C6) | Heubereich Nord |
| GS | im Liegebereich Garage | Platinenantenne (ESP32-C6) | Garage Süd |

**Braucht man Yagi-Antennen?** Abgeschätzt mit [`tools/funkbudget.py`](../../../tools/funkbudget.py)
(Tag 4 dBm, 1M-PHY, mit Körperdämpfung und Reserve):

| Antenne der Station | Reichweite ca. | reicht für |
|---|---|---|
| Platinenantenne ESP32-C6 (ca. −2 dBi) | 50 m | Hof-Standorte (wenige 10 m) ✓ |
| Rundstrahler 5 dBi | 110 m | |
| Panel 9 dBi | 175 m | |
| Yagi 14 dBi | 310 m | Koppeln Nord (bis ca. 275 m) ✓, Koppeln Ost (bis ca. 440 m) zum größten Teil |

Für die **Hof-Standorte** reicht also ein einfacher ESP32-C6 mit Platinenantenne.
Die kleine Reichweite ist dort sogar ein Vorteil, weil die Standorte nur wenige
10 m auseinander liegen. Für die **Koppeln** braucht es Richtantennen, also ein
Board mit Antennenanschluss (z. B. Olimex ESP32-POE-ISO-EA [49]).

### Netzwerk für die ersten Versuche: Powerline-WLAN statt LAN-Kabel

LAN-Kabel zu verlegen ist für die ersten Versuche zu aufwendig, 230 V gibt es
aber an vielen Stellen an den Gebäuden (Angabe Nutzer). Daher:

- **Strom:** USB-Netzteil 5 V in einer vorhandenen Steckdose, USB-Kabel durch
  eine Kabelverschraubung in das Stationsgehäuse. Keine 230-V-Installation nötig.
- **Netzwerk:** Powerline-WLAN-Access-Points (Netzwerk über die Stromleitung,
  WLAN am Adapter) in einer Steckdose nahe der Station. Die Basis ohne WLAN
  steckt am Router. Die Stationen verbinden sich per WLAN.
- **Gleiche Hardware wie später:** Die Koppel-Stationen bleiben Olimex
  ESP32-POE-ISO-EA. Für den Dauerbetrieb mit LAN/PoE wird nur das ESPHome-Paket
  umgestellt (`NETZ` in [`tools/ha_config.py`](../../../tools/ha_config.py)).

**Wichtig: eine Antenne für BLE und WLAN.** Ein ESP32 hat nur ein Funkmodul. An
den Koppel-Stationen ist die Yagi/Panel auch die WLAN-Antenne, und sie zeigt vom
AP weg auf die Koppel. Der AP liegt dann hinter der Antenne (ca. 15–20 dB
schwächer, *Schätzung*) und oft hinter einer Wand. Deshalb steckt der AP höchstens
ca. 20 m von der Station entfernt. Abgeschätzt mit
[`tools/phase1.py`](../../../tools/phase1.py) (AP 20 dBm, Wand 10 dB, Freiraumdämpfung):

| AP | Montageort | Stationen | Abstand | WLAN-Pegel ca. |
|---|---|---|---|---|
| AP-West | Gebäude West, innen hinter N1 | N1 | 5 m | −48 dBm |
| AP-Halle | Reithalle innen, Nordost-Viertel | N2, OF, ON, HO | 11–30 m | −55 bis −61 dBm |
| AP-Hof-Nord | Steckdose an Futterstation F5 | HN | direkt daneben | sehr gut |
| AP-Garage | Liegebereich Garage, innen | GS | direkt daneben | sehr gut |

Ziel ist besser als −75 dBm. Jede Station meldet ihren Pegel als Sensor
„WLAN-Signal“ an Home Assistant, damit lässt sich das vor Ort prüfen.

Hinweise:
- **Powerline geht nur im selben Stromnetz.** Hängen Gebäude an einem anderen
  Zähler oder einem eigenen Trafo, kommt keine Verbindung zustande. Vorher mit
  einem Set an den geplanten Steckdosen testen. FI-Schalter und Mehrfachstecker
  mit Überspannungsschutz schwächen das Signal.
- **Hallenwand aus Blech** (Trapezblech) dämpft viel mehr als 10 dB. Dann den
  AP außen unter das Vordach hängen.
- **Adapter sind nicht wetterfest** (meist IP20): innen oder in einer Steckdose
  mit Schutzdeckel unter Dach, vor Staub und Pferden geschützt.
- **Scan-Einstellung:** Mit WLAN lässt die Konfiguration interval/window auf der
  ESPHome-Vorgabe. ESPHome setzt dann window = interval: BLE hört immer, wenn
  WLAN gerade nicht sendet. Die früher eingetragenen 320/30 ms hätten nur ca. 9 %
  der Zeit gehört (geprüft mit `esphome config`, ESPHome 2026.12).
- Gibt es am Hof schon WLAN, das HN und GS erreicht, fallen dort die APs weg.
- Kosten: [Phase 1 ohne LAN-Kabel](../08-kosten/README.md#phase-1-erste-versuche-ohne-lan-kabel-schätzung), Geräte: [Zubehör → Netzwerk](../08-kosten/zubehoer/README.md#netzwerk).

**Futterstationen und Hofgebäude** kommen aus OpenStreetMap. Der Nutzer hat sie
dort eingetragen ([Plan](../img/plan-nutzer-hof.png)), geladen werden sie mit
[`tools/osm_hof.py`](../../../tools/osm_hof.py) nach
[`osm-hof.json`](../05-gelaende/osm-hof.json) (© OSM-Mitwirkende, ODbL):

| Kurzname | OSM-Name | Lage |
|---|---|---|
| F1, F2, F3 | Futterstation | in K11 (Heubereich östlich der Halle) |
| F4 | Futterstation | Hof östlich vom Bewegungsstall |
| F5, F6 | Futterstation | Hof-Nord (Heubereich Nord) |
| F7 | Futterstation in Krankenbox | Hof |
| – | Liegebereich Garage | = Standort **Garage Süd** (westlich K12) |
| – | Miste, Unterstand, Putzbereich, Futterbereich Alte Pferde, Liegebereich Halle | Hof |

**Hinweis Kartenbild:** Das ältere OSM-Kartenbild im Hintergrund der Pläne zeigt
die Gebäude ca. 9 m weiter westlich als die aktuellen OSM-Daten. Die aktuellen
Daten passen zu den GPS-Zaunpunkten (Zaunpunkt 23 liegt an der Reithalle). Aus
dem Bild abgelesene Hof-Punkte werden deshalb korrigiert (`RASTER_DX` in
[`tools/phase1.py`](../../../tools/phase1.py)).

**Risiko:** HO und ON/OF liegen nahe beieinander. Ein Pferd in K11 steht direkt vor
den Richtantennen von OF/ON an der Reithallen-Ostwand. Damit Bermuda es dem Heubereich zuordnet, muss der
RSSI-Offset der Richtantennen stimmen (siehe [ha/README.md](../../../ha/README.md)).

![Phase 1 Standorte](../img/phase1-bereiche.png)

Fertige Geräte mit Gehäuse und Stromversorgung (230 V oder Solar mit Panel und Akku),
mit Preisen und Bestelllinks: [Fertige ESP32-Stationen](../08-kosten/esp-boards/fertiggeraete.md), einzelne Boards: [ESP-Boards](../08-kosten/esp-boards/README.md).

### Vorgeschlagene Stationen

An **allen Gebäuden lässt sich leicht Netzstrom anschließen** (Angabe des Nutzers).
Dort sind die Stationen am günstigsten und laufen dauerhaft. Damit ist auch
ESPHome `bluetooth_proxy` + Bermuda ohne Einschränkung möglich. Alle Gebäude
liegen aber im Südwesten am Hof. Für die entfernten Zonen braucht es weiterhin
Solarstationen oder Richtantennen (siehe unten).

| Station | Standort | Deckt ab | Strom |
|---|---|---|---|
| S1 | Ostseite der Halle | A-West, B-Süd, Hof-Nord | **Netz** |
| S7 | Stallgebäude | Stall, Hof-Nord | **Netz** |
| S9 | Gebäude im westlichen Hofteil | C-Süd | **Netz** |
| S2 | Zaunpfosten Nordrand B-Nord | B-Nord | Solar |
| S6 | Zaunpfosten Nordrand C-Nord | C-Nord | Solar |
| S3 | Zaunpfosten am Feldweg zwischen A und B | A-Mitte, Rand B-Süd | Solar |
| S4 | Zaunpfosten am Feldweg, Ostteil | A-Ost | Solar |
| S5 | Zaunpfosten Südrand Wiese A | Süden A-West/A-Mitte | Solar |

Die frühere Solarstation S8 (C-Süd) entfällt, weil S9 am Gebäude C-Süd abdeckt.
Solarstationen stehen nur an **Zaunpfosten am Rand**, weil eine Montage mitten in der
Koppel praktisch nicht machbar ist. Bevorzugt wird inzwischen die Variante „Gebäude + Zaunpfosten“ (siehe unten).

**Option: Richtantennen an den Gebäuden statt Solarstationen.** An einem
Gebäude mit Netzstrom (z. B. auf der Halle) sitzen mehrere ESP32 mit externer
Antenne (z. B. ESP32-S3 mit U.FL-Anschluss). Jedes hat eine 2,4-GHz-Richtantenne,
die auf eine entfernte Zone zeigt (C/B-Nord, A-Mitte, A-Ost). Dann zeigt die
Antenne mit dem stärksten Signal die Richtung des Pferdes.
- Vorteil: kein Solar, keine Akkus in der Fläche, alles wartbar am Gebäude.
- Nachteil: Richtantennen unterscheiden die **Richtung**, nicht die **Entfernung**.
  Zonen, die in derselben Richtung hintereinander liegen (z. B. C-Süd/C-Nord
  von S9 aus gesehen), lassen sich damit schlecht trennen.
- Vorschlag: Im Praxistest eine Richtantenne von der Halle nach Osten
  (A-Mitte/A-Ost) gegen eine Solarstation S4 vergleichen.

### Variante „Gebäude + Zaunpfosten“ (bevorzugt)

Vorgaben des Nutzers:
- **An allen Gebäuden gibt es leicht Netzstrom**, und die ESPs lassen sich dort
  am einfachsten an der Wand befestigen.
- **Mitten in der Koppel ist keine Montage machbar.** Am Rand stehen Zaunpfosten,
  dort geht es eher.

Idee: Die Stationen hängen an den Gebäudewänden. Weil die Gebäude alle am Hof
liegen, bekommen die entfernten Zonen **Richtantennen** (Yagi/Panel), die auf
die jeweilige Zone zeigen. Nur wo das nicht reicht (A-Ost), kommt eine
Solarstation an einen **Zaunpfosten am Rand**.

![Zonenplan Variante Gebäude](../img/zonenplan-gebaeude.png)

| Station | Montageort | Antenne | zielt auf | Strom | Richtung | Reichweite (Schätzung) |
|---|---|---|---|---|---|---|
| G1 | Gebäude West | yagi | C-Nord | Netz | 359° | ca. 309 m |
| G2 | Gebäude West | rund | C-Süd | Netz | 359° | ca. 110 m |
| G3 | Halle Nordwand | yagi | B-Nord | Netz | 9° | ca. 309 m |
| G4 | Halle Nordwand | panel | B-Süd | Netz | 35° | ca. 174 m |
| G5 | Halle Ostwand | yagi | A-Ost | Netz | 75° | ca. 309 m |
| G6 | Halle Ostwand | panel | A-Mitte | Netz | 95° | ca. 174 m |
| G7 | Stall Ostwand | panel | A-West | Netz | 100° | ca. 174 m |
| G8 | Stall innen | rund | Stall | Netz | 215° | ca. 110 m |
| P1 | Pfosten Trennung A-Mitte/A-Ost | rund | A-Ost | Solar | 65° | ca. 110 m |

**Reichweite je Antenne** (Schätzung mit [`tools/funkbudget.py`](../../../tools/funkbudget.py):
Freiraumdämpfung, Pferdekörper 10 dB, Reserve 10 dB, Tag-Antenne −2 dBi):

| Station-Antenne | Tag-Sendeleistung | PHY | Reichweite ca. |
|---|---|---|---|
| Platine (2 dBi) | +0 dBm | 1M | 49 m |
| Platine (2 dBi) | +0 dBm | coded | 138 m |
| Platine (2 dBi) | +4 dBm | 1M | 78 m |
| Platine (2 dBi) | +4 dBm | coded | 219 m |
| Rundstrahler (5 dBi) | +0 dBm | 1M | 69 m |
| Rundstrahler (5 dBi) | +0 dBm | coded | 195 m |
| Rundstrahler (5 dBi) | +4 dBm | 1M | 110 m |
| Rundstrahler (5 dBi) | +4 dBm | coded | 309 m |
| Patch/Panel (9 dBi) | +0 dBm | 1M | 110 m |
| Patch/Panel (9 dBi) | +0 dBm | coded | 309 m |
| Patch/Panel (9 dBi) | +4 dBm | 1M | 174 m |
| Patch/Panel (9 dBi) | +4 dBm | coded | 490 m |
| Yagi (14 dBi) | +0 dBm | 1M | 195 m |
| Yagi (14 dBi) | +0 dBm | coded | 550 m |
| Yagi (14 dBi) | +4 dBm | 1M | 309 m |
| Yagi (14 dBi) | +4 dBm | coded | 871 m |

**Abdeckung der Zonen** (Anteil der Zonenfläche in Richtung und Reichweite mindestens
einer Station, Tag mit +4 dBm, 1M-PHY; berechnet mit `tools/zonenplan.py`):

| Zone | Abdeckung |
|---|---|
| C-Nord | 100 % |
| C-Süd | 97 % |
| B-Nord | 97 % |
| B-Süd | 90 % |
| A-West | 99 % |
| A-Mitte | 93 % |
| A-Ost | 85 % |
| Hof-Nord | 100 % |
| Stall | 100 % |

**Bewertung:**
- Mit Yagi-Antennen an den Gebäuden lassen sich C-Nord, B-Nord und A-Mitte
  **ohne Station in der Fläche** erreichen. Ohne P1 bliebe A-Ost (ca. 350–440 m
  von der Halle) zu etwa zwei Dritteln außerhalb der Reichweite.
  Dafür genügt **eine einzige Zaunstation P1** auf der Trennung A-Mitte/A-Ost.
  Verglichen wurden mehrere Positionen; eine zweite Feldstation (früher P2)
  bringt nur wenig und entfällt.
  Alternative ohne P1: Coded PHY am Tag (mehr Reichweite, aber ca. 8 × Energie pro Paket,
  mit CR2477 und 10 s Intervall nach Schätzung noch ca. 5–6 Jahre, [Tags → Batterielaufzeit](../03-tags/README.md)).
- **Nah und fern in derselben Richtung** (z. B. C-Süd/C-Nord von G1/G2 aus) wird
  über das Verhältnis der Signalstärken unterschieden: Die Rundstrahlantenne G2
  hört nahe Tags stark und ferne kaum, die Yagi G1 hört beide.
  Das muss vor Ort **kalibriert** werden: Mit einem Tag jede Zone ablaufen, die
  Signalstärken aller Stationen aufzeichnen (Fingerprint) und die Zuordnung daran ausrichten.
- Vorteile: fast alles am Netz, kein Solar und keine Akkus in der Fläche, keine
  Outdoor-APs nötig (Gebäude haben LAN/WLAN), Wartung am Gebäude.
- **Pfosten an den Koppeltrennungen** (Hinweis des Nutzers): Wo im Luftbild
  Trennungen zu sehen sind, stehen ohnehin Pfosten. Diese lassen sich mit einem
  aufgesetzten Pfosten auf ca. 2,5–3 m erhöhen (Fresnel-Zone, [Datenverbindung → Montagehöhe](../07-datenverbindung/README.md)).
  Die vermuteten Trennungen L1–L5 sind im Plan braun gestrichelt.
  - P1 steht auf einer solchen Trennung (L5).
  - Eine Station genau auf der Grenze zweier Zonen hört beide gleich gut.
    Die Zonenzuordnung braucht dann die Kalibrierung (Fingerprint) oder eine
    Panel-Antenne, die nur in eine Zone zeigt.
  - **Elektrozaun beachten:** Station, Solarpanel und Kabel mit Abstand zum Draht
    und isoliert montieren. Pferde dürfen nichts anknabbern können (Kabel
    hoch und in Schutzrohr).
- ⚠️ **Widerspruch zu klären:** Die Längsteilung der Nordwiese im Luftbild (L1)
  liegt deutlich weiter östlich als die Grenze C/B im Zonenplan. Laut Luftbild
  wäre C ca. 127 m und B ca. 70 m breit. Laut Nutzer liegt aber B-Süd nördlich
  der Halle. Vor Ort klären, wo der Zaun wirklich steht.
- Die Fächer im Plan sind idealisiert. Echte Antennen haben Nebenkeulen, und
  Zäune, Pferde und Nässe dämpfen zusätzlich.

### Folgerungen

- Der **Feldweg zwischen Wiese A und B** ist ein guter Montageort: Er liegt
  zentral, ist erreichbar, und Stationen dort sehen auf beide Wiesen.
- Bei bis zu 250–400 m Ausdehnung reicht Standard-BLE (30–80 m) pro Station knapp.
  Coded PHY würde helfen, kostet aber Tag-Laufzeit ([Tags → Batterielaufzeit](../03-tags/README.md)). Daher:
  **1M-PHY am Tag und lieber zusätzliche Stationen** an den großen Flächen (A, C).
- **WLAN bis ca. 400 m** vom Hof ist ohne Hilfe unwahrscheinlich. Optionen:
  Richtfunk-Outdoor-AP am Hof entlang des Feldwegs, ESP-NOW-Kette zwischen den
  Stationen zur Hof-Station S1, oder LoRa als Rückkanal.
- Hof-Nord und Stall liegen dicht beieinander. Die Trennung per Signalstärke
  wird dort am unsichersten sein; ggf. eine eigene Station direkt in Hof-Nord.
- Mit dem Intervallbetrieb (alle 2–5 min) passt das Ziel „nicht alles ablaufen
  müssen“ gut.
