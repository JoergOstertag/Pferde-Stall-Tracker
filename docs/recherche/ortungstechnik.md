# Recherche: Ortungstechnik für Pferde auf der Koppel

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE**
> Dieses Dokument enthält Recherche-Ergebnisse und erste Überlegungen.
> Nichts davon ist gebaut, getestet oder verifiziert. Alle Zahlen zu
> Laufzeit, Reichweite und Verbrauch sind **Richtwerte/Schätzungen** und
> müssen in einem Praxistest bestätigt werden.
>
> Stand: 2026-12-20

---

Lage des Geländes und Links zu Karten- und Geodiensten: siehe [lage.md](lage.md).

## 1. Anforderungen

- Pferde auf der Koppel lokalisieren
- Tag am Pferd: **Batterielaufzeit möglichst mehrere Jahre** (aktiv oder passiv)
- Tag am Pferd: **günstig**, weil Pferde es hin und wieder verlieren
  (Ziel: ca. 5–15 € pro Tag)
- Es dürfen **mehrere Basisstationen** installiert werden
- Genauigkeit: **„Pferd ist in Zone X“ reicht** – keine Meter-Genauigkeit nötig
- **Stationen möglichst an Gebäuden** (Stromversorgung dort einfach, Montage an der Wand)
- Stationen im Feld nur wenn nötig, **möglichst wenige**, und dann **an einem Koppelzaun**
  (mitten in der Koppel ist keine Montage machbar); diese laufen mit Solar + Akku
- Software bevorzugt **ESPHome**

## 2. Technologie-Vergleich

### 2.1 Gerät am Pferd macht selbst die Ortung (GPS)

| Technik | Laufzeit (Richtwert) | Bemerkung |
|---|---|---|
| LoRaWAN + GPS (z. B. Dragino LGT-92, RAK-Tracker) | 1–3 Monate bei 1 Pos./15–30 min | eigenes Gateway oder TTN nötig, keine SIM |
| LTE-M / NB-IoT + GPS (übliche Tier-GPS-Halsbänder) | 1–4 Wochen | SIM/Abo, funktioniert überall |
| GSM-GPS Live-Tracking | Stunden bis Tage | nur für Ausritte sinnvoll |
| BLE-Tags (AirTag & Co.) | ~1 Jahr | ortet nur mit Handy in der Nähe – für Koppel ungeeignet |

GPS ist der größte Stromverbraucher → für minimalen Verbrauch am Pferd **ungünstig**.

### 2.2 Gerät am Pferd sendet nur, Stationen orten (bevorzugt)

Das Gerät am Pferd hat kein GPS und keinen Empfänger, es sendet nur kurze
Funkimpulse. Die Stationen messen Signalstärke bzw. Laufzeit.

| Technik | Genauigkeit | Laufzeit Tag | Aufwand Stationen |
|---|---|---|---|
| **BLE RSSI (Zonen)** | ca. 5–15 m / Zone | 5–10 Jahre bei 1M-PHY und 10 s Intervall (Abschnitt 3.4) | gering, ESP32 |
| BLE Angle-of-Arrival (BT 5.1) | ca. 1 m | wie BLE | teure Antennen-Arrays |
| UWB TDoA (z. B. Qorvo DW3000) | 10–30 cm | Monate bis >1 Jahr | hoch, genaue Zeitsynchronisation |
| LoRa TDoA | 20–200 m | gut | GPS-genaue Sync – **nicht empfohlen** |
| Passives RFID (UHF, ohne Batterie) | nur an Lesepunkten (wenige Meter) | unbegrenzt, Tag < 1 € | Lesegeräte teuer, erkennt nur Durchgänge (z. B. Tore), keine Ortung in der Fläche |
| Vorhandener Pferde-Chip (LF 134,2 kHz) | nur wenige cm | unbegrenzt | nur an Tränke/Futterstelle lesbar – für Zonen ungeeignet |
**Ergebnis:** Da Zonen-Genauigkeit reicht → **BLE-Beacon am Pferd + ESP32-Stationen**.

## 3. Favorisiertes Konzept: BLE-Zonen-Erkennung

### 3.1 Tag am Pferd

Leitlinie: **Das Tag so billig und sparsam wie möglich bauen, den Aufwand in
die Stationen stecken.** Tags gibt es pro Pferd und sie gehen verloren,
Stationen gibt es nur einmal.

- Einfacher BLE-Beacon (nRF52810/52832), wasserdicht, **CR2477** (ca. 1000 mAh)
- **LE 1M PHY** statt Coded PHY: Coded PHY braucht pro Paket ca. 8 × so viel
  Energie (Abschnitt 3.4)
- **Sendeintervall 10 s**: ergibt 6 Pakete pro Minute, das reicht für eine
  geglättete Zonenzuordnung im Minutenbereich
- Sendeleistung 0 bis +4 dBm. Höher kostet überproportional Energie.
- Damit sind geschätzt **5–10 Jahre** mit CR2477 möglich, mit CR2032 ca. 5 Jahre
  (siehe Tabelle 3.4)
- Beschleunigungssensor nur optional: Pferde bewegen sich beim Grasen fast immer,
  der Sensor spart also wenig und braucht selbst ca. 1–2 µA. Nützlich ist er für
  die Erkennung „Tag verloren“ (lange keine Bewegung).
- Montage oben am **Genickstück des Halfters** (Pferdekörper dämpft das Signal stark)
- Tag mit Telefonnummer/Stallname beschriften, damit Finder es zurückgeben
- **Sicherheit:** nur an Sicherheitshalfter / Halsband mit Sollbruchstelle

### 3.2 Stationen

- ESP32 pro Zone, ca. 2–3 m hoch (Zaunpfahl, Unterstand), wetterfestes Gehäuse
- Abstand der Stationen grob 30–80 m, Zonen nicht zu klein planen
- Weil das Tag mit 1M-PHY sendet (Reichweite kleiner als Coded PHY), lieber
  **1–3 Stationen mehr** einplanen als die Tag-Laufzeit zu opfern
- Externe Antenne (z. B. ESP32-S3 mit U.FL) und erhöhte Montage verbessern
  den Empfang ohne Mehrverbrauch am Tag

### 3.3 Software

- **Variante Dauerbetrieb:** ESPHome `bluetooth_proxy` + Home-Assistant-Integration
  **Bermuda BLE Trilateration** (ordnet Geräte automatisch Bereichen zu)
- **Alternative:** ESPresense (MQTT)
- **Variante Intervallbetrieb (Solar mit kleinem Panel):** `esp32_ble_tracker` +
  `ble_rssi`-Sensor je Tag; HA wertet aus, welche Station das stärkste Signal hat.
  `bluetooth_proxy`/Bermuda setzen Dauerbetrieb voraus.
- RSSI über mehrere Pakete glätten + **Hysterese**, sonst springt die Zone
- Alarm „kein Signal seit X Minuten“ (Pferd außerhalb / Tag verloren)
- **Verlorenes Tag wiederfinden:** Die letzte Zone ist bekannt. Mit
  Bewegungssensor fällt ein Tag auf, das lange still im Gras liegt. Mit einer
  Handy-App (BLE-Scanner) findet man es dann über die Signalstärke.

### 3.4 Batterielaufzeit des Tags (Schätzung)

> ⚠️ **SCHÄTZUNG:** Berechnet mit [`tools/tag_laufzeit.py`](../../tools/tag_laufzeit.py).
> Annahmen: ca. 15 µC pro Advertising-Event bei 1M-PHY, ca. 8 × so viel bei
> Coded PHY, 2 µA Ruhestrom, 70 % nutzbare Kapazität (Winterkälte), höchstens
> 10 Jahre wegen Zellalterung. Die Werte sind abgeleitet aus Messberichten im
> Nordic-Forum, nicht selbst gemessen. Vor der Serie mit einem Power Profiler nachmessen.

| Batterie | PHY | Intervall | mittlerer Strom | Laufzeit ca. |
|---|---|---|---|---|
| CR2032 | 1M | 2 s | 9.5 µA | 1.9 Jahre |
| CR2032 | 1M | 5 s | 5.0 µA | 3.5 Jahre |
| CR2032 | 1M | 10 s | 3.5 µA | 5.0 Jahre |
| CR2032 | 1M | 30 s | 2.5 µA | 7.0 Jahre |
| CR2032 | coded | 2 s | 62.0 µA | 0.3 Jahre |
| CR2032 | coded | 5 s | 26.0 µA | 0.7 Jahre |
| CR2032 | coded | 10 s | 14.0 µA | 1.3 Jahre |
| CR2032 | coded | 30 s | 6.0 µA | 2.9 Jahre |
| CR2477 | 1M | 2 s | 9.5 µA | 8.4 Jahre |
| CR2477 | 1M | 5 s | 5.0 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | 1M | 10 s | 3.5 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | 1M | 30 s | 2.5 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | coded | 2 s | 62.0 µA | 1.3 Jahre |
| CR2477 | coded | 5 s | 26.0 µA | 3.1 Jahre |
| CR2477 | coded | 10 s | 14.0 µA | 5.7 Jahre |
| CR2477 | coded | 30 s | 6.0 µA | 10.0 Jahre (Grenze Zellalterung) |

**Folgerung:** Mehrere Jahre sind realistisch mit **1M-PHY und 10 s Intervall**,
schon mit CR2032. Mit CR2477 reicht es bis an die Grenze der Zellalterung.
Coded PHY kommt nur mit CR2477 und ≥ 10 s Intervall auf mehrere Jahre.

**Passive Alternativen (ohne Batterie):** Passives UHF-RFID kostet unter 1 € pro
Tag und braucht keine Batterie. Gelesen wird aber nur an festen Lesepunkten in
wenigen Metern Abstand, z. B. an Toren. Das zeigt den Wechsel zwischen Koppeln,
aber nicht, wo das Pferd in einer großen Koppel steht. Für das Ziel „nicht alles
ablaufen“ ist das zu wenig. Der Pflicht-Transponder der Pferde (LF, 134,2 kHz)
lässt sich nur auf wenige Zentimeter lesen.

## 4. Stromversorgung der Stationen (autark)

### 4.1 Das Kernproblem

Ein ESP32 mit WLAN + Dauer-BLE-Scan zieht grob **100–150 mA ≈ 0,5 W ≈ 12 Wh/Tag**
(Schätzung, zu messen). Kleine integrierte Solarpanels schaffen das im
deutschen Winter nicht. Die fertigen Solar-ESP32-Boards sind für Sensoren mit
Deep-Sleep ausgelegt.

Beleg aus der Recherche: Beim Solar Devboard V1 war der Akku bei Aufwachen alle
10 Minuten innerhalb eines Tages leer; erst mit stündlichem Aufwachen hat es
funktioniert (Quelle 3).

### 4.2 Fertige ESPHome-fähige Solar-Boards (gefunden, nicht getestet)

| Board | Eckdaten | Quelle |
|---|---|---|
| **SN1 Solar Node** (Granz Scientific) | ESP32-C3, IP67-Gehäuse mit Solarpanel im Deckel, 1–2× 18650, ESPHome-Firmware | 1 |
| **ESP32-S3 PowerFeather** | LiPo/Li-Ion + Solar, umfangreiches Power-Management/Monitoring | 2 |
| **Solar Devboard V1** | ESP32-C6, Laderegler BQ25186 (Panel bis 18 V, Power-Path) | 3 |

### 4.3 Zwei Lösungswege

1. **Intervallbetrieb:** Station wacht alle 2–5 min auf, scannt 10–20 s, meldet
   RSSI per WLAN an HA, Deep-Sleep. Für Zonen ausreichend; SN1 oder PowerFeather
   mit 2×18650 realistisch. (Durchschnittsverbrauch noch zu berechnen/messen.)
2. **Dauerbetrieb:** fertiges 12-V-Solar-Kit (Kamera-/Zaunpfahl-Kits),
   ca. 20–30 W Panel + 10–20 Ah LiFePO4, 12→5-V-Wandler, beliebiger ESP32 in
   IP65-Dose. Robust und ganzjährig.

### 4.4 Panelgröße für Betrieb nur tagsüber

Frage: Wie groß muss das Panel sein, damit ein ESP32 **tagsüber** zuverlässig läuft?

Annahmen (Schätzung):
- ESP32 mit WLAN/ESP-NOW und Dauer-BLE-Scan: ca. 100–150 mA bei 5 V,
  inklusive Wandlerverluste ca. **0,7 W**
- Ein Panel liefert bei dichter Bewölkung im Winter nur ca. **5–10 %** seiner
  Nennleistung (Einstrahlung 50–100 W/m² statt 1000 W/m²). Morgens und
  abends ist es noch weniger.
- Einfache Laderegler (PWM, ohne MPPT) verschenken zusätzlich ca. 20–30 %.

| Ziel | nötige Panelleistung ca. |
|---|---|
| sonniger Tag, mittags | 2–3 W |
| bedeckter Sommertag | 5–10 W |
| **dunkler, bedeckter Wintertag, ganzer Tag zuverlässig** | **15–20 W** |
| Dauerbetrieb 24 h (mit Akku über Nacht, Winter) | 30 W + LiFePO4 10–20 Ah (Abschnitt 4.3) |

**Empfehlung für den Tagbetrieb:**
- **ca. 20 W Panel** (Größe etwa 45 × 35 cm). Das ist der Bereich, in dem auch
  dunkle Wintertage noch meist reichen.
- **Trotzdem einen kleinen Puffer einbauen** (z. B. LiFePO4 12 V 6–7 Ah oder
  2 × 18650). Ohne Puffer startet der ESP bei jeder Wolke neu, und WLAN-Neuanmeldungen
  kosten zusätzlich Strom. Der Puffer ist billig (ca. 20–35 €) und überbrückt auch Gewitter- und Nebeltage.
- Ausrichtung nach Süden, steil (ca. **60°** Neigung): Das passt zur tiefen Wintersonne,
  und Schnee rutscht ab.
- Mit **Intervallbetrieb** (alle 2–5 min scannen, sonst Deep-Sleep) sinkt der
  Bedarf auf ca. 1/10. Dann reicht ein **5-W-Panel** mit 2 × 18650 sogar rund um die Uhr.

### 4.5 Offene Punkte

- Reicht das WLAN bis zur Koppel? Sonst Outdoor-Access-Point (eigener Strombedarf)
- Laden von Li-Ion unter 0 °C vermeiden (Laderegler mit Temperaturabschaltung / LiFePO4 mit Heizung prüfen)

## 5. Gelände und Zonenplan (Entwurf)

> ⚠️ **ENTWURF:** Die Zonen und Stationsstandorte sind grob aus der OSM-Karte
> geschätzt. Welche Flächen tatsächlich Koppeln sind, ist **nicht bestätigt**.
> Maßstab der OSM-Karte: ca. 0,32 m/px (mit dem Luftbild abgeglichen, siehe Abschnitt 7).
> Die Größenangaben unten stammen aus dem Luftbild. Alles vor Ort prüfen.

Ziel: Man soll wissen, in **welchem Teil der Koppel** das Pferd steht, damit
man nicht alle Bereiche ablaufen muss. Minutengenaue Aktualität ist nicht nötig.

Gebiet: Bewegungsstall Brandt, Harrain, ca. 48.2223 N / 11.9590 E
([OSM](https://www.openstreetmap.org/#map=18/48.222337/11.959037))

![Zonenplan Entwurf](img/zonenplan-entwurf.png)

Originalkarte: [img/koppel-karte-osm.png](img/koppel-karte-osm.png) (© OpenStreetMap-Mitwirkende, ODbL).
Der Plan wird mit [`tools/zonenplan.py`](../../tools/zonenplan.py) erzeugt (Polygone dort anpassen,
dann `python3 tools/zonenplan.py` aus dem Repo-Hauptverzeichnis).

### 5.1 Grobe Abmessungen (geschätzt)

| Fläche | Größe ca. (aus Luftbild) | Bemerkung |
|---|---|---|
| Nordwiese gesamt (C + B, Feldweg bis Waldrand) | 200 m × 250 m | im Luftbild zwei Streifen: West ca. 127 m, Ost ca. 70 m breit |
| Koppel C (West, am Feldweg), geteilt in C-Nord / C-Süd | ca. 127 m × 250 m | vom Nutzer ergänzt |
| Wiese B (am Waldrand), geteilt in B-Nord / B-Süd | ca. 70 m × 250 m | Wald im Osten dämpft Funk |
| Wiese A (östlich, bis zur A 94) | ca. 395 m × 90–160 m | größte Fläche, offen |
| Hof-Nord (westlich der Halle, nördlich des Stallgebäudes) | klein | nördlich der Halle ist nur der Weg, danach B-Süd |
| Stall (ab Westkante Stallgebäude nach Osten, inkl. Halle) | – | Strom und WLAN vorhanden |
| Westlicher Hofteil | – | **kein Koppelbereich**: dort ist ein Pferd nur auf dem Weg zum/vom Ausritt |

Entfernung Hof → Ostende der Wiese A: ca. 350–400 m.

### 5.2 Vorgeschlagene Zonen

C-Nord, C-Süd, B-Nord, B-Süd, A-West, A-Mitte, A-Ost, Hof-Nord, Stall (9 Zonen).

Zusätzlicher Status **„nicht auf der Anlage / Ausritt“**: Der Tag wird von
keiner Station mehr gehört (oder nur schwach von S1/S7 aus Richtung
westlicher Hofteil). Die Zonen-Logik muss das von „Tag defekt / Batterie
leer“ unterscheiden, z. B. über die Dauer oder den letzten Ort (zuletzt im
Stall gesehen → wahrscheinlich Ausritt).

### 5.3 Vorgeschlagene Stationen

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
Koppel praktisch nicht machbar ist. Bevorzugt wird inzwischen die Variante 5.4.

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

### 5.4 Variante „Gebäude + Zaunpfosten“ (bevorzugt)

Vorgaben des Nutzers:
- **An allen Gebäuden gibt es leicht Netzstrom**, und die ESPs lassen sich dort
  am einfachsten an der Wand befestigen.
- **Mitten in der Koppel ist keine Montage machbar.** Am Rand stehen Zaunpfosten,
  dort geht es eher.

Idee: Die Stationen hängen an den Gebäudewänden. Weil die Gebäude alle am Hof
liegen, bekommen die entfernten Zonen **Richtantennen** (Yagi/Panel), die auf
die jeweilige Zone zeigen. Nur wo das nicht reicht (A-Ost), kommt eine
Solarstation an einen **Zaunpfosten am Rand**.

![Zonenplan Variante Gebäude](img/zonenplan-gebaeude.png)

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

**Reichweite je Antenne** (Schätzung mit [`tools/funkbudget.py`](../../tools/funkbudget.py):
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
  mit CR2477 und 10 s Intervall nach Schätzung noch ca. 5–6 Jahre, Abschnitt 3.4).
- **Nah und fern in derselben Richtung** (z. B. C-Süd/C-Nord von G1/G2 aus) wird
  über das Verhältnis der Signalstärken unterschieden: Die Rundstrahlantenne G2
  hört nahe Tags stark und ferne kaum, die Yagi G1 hört beide.
  Das muss vor Ort **kalibriert** werden: Mit einem Tag jede Zone ablaufen, die
  Signalstärken aller Stationen aufzeichnen (Fingerprint) und die Zuordnung daran ausrichten.
- Vorteile: fast alles am Netz, kein Solar und keine Akkus in der Fläche, keine
  Outdoor-APs nötig (Gebäude haben LAN/WLAN), Wartung am Gebäude.
- **Pfosten an den Koppeltrennungen** (Hinweis des Nutzers): Wo im Luftbild
  Trennungen zu sehen sind, stehen ohnehin Pfosten. Diese lassen sich mit einem
  aufgesetzten Pfosten auf ca. 2,5–3 m erhöhen (Fresnel-Zone, Abschnitt 6.4).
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

### 5.5 Koppeln aus den Zaun-Eckpunkten (Angabe des Nutzers)

Der Nutzer hat am 2026-12-20 die Eckpunkte der Zäune angegeben, die die einzelnen
Unterkoppeln trennen ([`zaunpunkte.csv`](zaunpunkte.csv)).

> ⚠️ **INTERPRETATION:** Die Punkte sind gemessen. **Wie sie zu Zäunen verbunden
> sind und welche Koppeln K1–K12 sich daraus ergeben, ist meine Deutung**
> (mit OSM-Außengrenzen und dem Luftbild abgeglichen). Bitte bestätigen oder korrigieren.
> Gezeichnet mit [`tools/koppeln.py`](../../tools/koppeln.py).

![Koppeln aus Zaun-Eckpunkten](img/koppeln-zaunpunkte.png)

**Eckpunkte** (Ost/Nord in Metern relativ zu Punkt 3):

| Nr | Breite | Länge | Ost [m] | Nord [m] |
|---|---|---|---|---|
| 1 | 48.224089 | 11.957072 | -23 | 250 |
| 2 | 48.224037 | 11.957915 | 40 | 245 |
| 3 | 48.221840 | 11.957382 | 0 | 0 |
| 4 | 48.221929 | 11.957962 | 43 | 10 |
| 5 | 48.221980 | 11.958385 | 74 | 16 |
| 6 | 48.222520 | 11.958413 | 76 | 76 |
| 7 | 48.222220 | 11.959714 | 173 | 42 |
| 8 | 48.221646 | 11.959799 | 179 | -22 |
| 9 | 48.221543 | 11.958343 | 71 | -33 |
| 10 | 48.221879 | 11.958036 | 48 | 4 |
| 11 | 48.221373 | 11.959865 | 184 | -52 |
| 12 | 48.221718 | 11.961532 | 308 | -14 |
| 13 | 48.221567 | 11.961677 | 319 | -30 |
| 14 | 48.220795 | 11.959937 | 189 | -116 |
| 15 | 48.220830 | 11.958487 | 82 | -112 |
| 16 | 48.220853 | 11.957489 | 8 | -110 |
| 17 | 48.221012 | 11.957479 | 7 | -92 |
| 18 | 48.221022 | 11.957660 | 21 | -91 |
| 19 | 48.221265 | 11.957650 | 20 | -64 |
| 20 | 48.221329 | 11.958137 | 56 | -57 |
| 21 | 48.221327 | 11.958295 | 68 | -57 |
| 22 | 48.221565 | 11.958282 | 67 | -31 |
| 23 | 48.221626 | 11.958000 | 46 | -24 |

**Vermutete Koppeln und Flächen** (Außengrenzen aus OSM, daher ±10–20 %):

| Koppel | Fläche ca. |
|---|---|
| K1 | 2.06 ha |
| K2 | 1.28 ha |
| K3 | 1.10 ha |
| K4 | 0.16 ha |
| K5 | 0.66 ha |
| K6 | 2.08 ha |
| K7 | 0.32 ha |
| K8 | 0.56 ha |
| K9 | 0.31 ha |
| K10 | 0.67 ha |
| K11 | 0.05 ha |
| K12 | 0.31 ha |

**Beobachtungen und offene Fragen:**
- Die Nordwiese besteht aus **drei Längsstreifen** (Zäune 1–3 und 2–4), nicht aus zwei.
  Dazu kommt die kleine Ecke K4 am Waldknick (Zaun 5–6).
  → Welche davon sind „C“ und „B“? Gehört K3 zu B?
- Das eingezäunte Rechteck aus dem Luftbild direkt östlich vom Hof ist **K5**
  (Punkte 10–7–8–9/22–23). Es passt gut zur Beobachtung in Abschnitt 7.
- Die Zäune 8–12 und 11–13 laufen fast parallel im Abstand von ca. 30 m.
  → Ist **K7** eine eigene Koppel oder eine Gasse (Trail)?
- Die Punkte 9 und 22 liegen nur ca. 4 m auseinander, ebenso 4 und 10 (ca. 8 m,
  beidseits des Feldwegs). Vermutlich sind das Tor- oder Eckpfosten.
- K11 und K12 liegen am Stall. Gehören sie zum Bewegungsstall (Auslauf)?
- Die Abmessungen aus den Punkten bestätigen den Maßstab der Karte
  (Abgleich am Waldknick, Punkt 6, Abweichung < 25 px ≈ 8 m).

**Folge für die Ortung:** Sobald die Zuordnung bestätigt ist, werden die Zonen
im Zonenplan auf die echten Koppeln K1–K12 umgestellt und die Abdeckung neu berechnet.

### 5.6 Folgerungen

- Der **Feldweg zwischen Wiese A und B** ist ein guter Montageort: Er liegt
  zentral, ist erreichbar, und Stationen dort sehen auf beide Wiesen.
- Bei bis zu 250–400 m Ausdehnung reicht Standard-BLE (30–80 m) pro Station knapp.
  Coded PHY würde helfen, kostet aber Tag-Laufzeit (Abschnitt 3.4). Daher:
  **1M-PHY am Tag und lieber zusätzliche Stationen** an den großen Flächen (A, C).
- **WLAN bis ca. 400 m** vom Hof ist ohne Hilfe unwahrscheinlich. Optionen:
  Richtfunk-Outdoor-AP am Hof entlang des Feldwegs, ESP-NOW-Kette zwischen den
  Stationen zur Hof-Station S1, oder LoRa als Rückkanal.
- Hof-Nord und Stall liegen dicht beieinander. Die Trennung per Signalstärke
  wird dort am unsichersten sein; ggf. eine eigene Station direkt in Hof-Nord.
- Mit dem Intervallbetrieb (alle 2–5 min) passt das Ziel „nicht alles ablaufen
  müssen“ gut.

## 6. Datenverbindung der Stationen zur Basis

> ⚠️ **RECHERCHE / RICHTWERTE:** Die Reichweiten gelten bei freier Sicht und
> hängen stark von Antenne, Montagehöhe und Gelände ab. Vor dem Kauf an der
> weitesten Strecke (Halle → S4, ca. 350 m) testen.

### 6.1 Wo die Basis hin sollte: aufs Hallendach

- Höchster Punkt, Netzstrom und LAN vorhanden
- Liegt am Knick zwischen den Nordwiesen (C, B) und Wiese A, damit sind die Wege zu allen Stationen kurz
- Von der Halle aus liegen die Stationen in einem Fächer von etwa 340° (NNW)
  bis 120° (OSO), also rund 140°. Ein Richtfunk-AP wie der CPE210 deckt etwa 60° ab.
  Daher **zwei Outdoor-APs**:
  - **AP-Nord**, Mittelrichtung ca. 355° → Koppeln C und B
  - **AP-Ost**, Mittelrichtung ca. 95° → Wiese A
- Die Stationen am Hof (S7, S9) hängen am normalen Hof-WLAN oder per Kabel.

Im Zonenplan sind die APs und ihre Abdeckungsfächer eingezeichnet.

### 6.2 Abstände und Richtungen (aus dem Zonenplan berechnet)

Berechnet mit `tools/zonenplan.py` (Maßstab ca. 0,32 m/px, Schätzung):

| Station | Strom | verbunden mit | Abstand zur Halle | Richtung von der Halle |
|---|---|---|---|---|
| S1 | Netz | AP-Ost | ca. 30 m | 77° |
| S7 | Netz | Hof-WLAN/Kabel | ca. 33 m | 169° |
| S9 | Netz | Hof-WLAN/Kabel | ca. 83 m | 271° |
| S2 | Solar | AP-Nord | ca. 226 m | 7° |
| S6 | Solar | AP-Nord | ca. 265 m | 342° |
| S3 | Solar | AP-Ost | ca. 191 m | 69° |
| S4 | Solar | AP-Ost | ca. 353 m | 70° |
| S5 | Solar | AP-Ost | ca. 179 m | 121° |

### 6.3 Reichweite ESP32 ↔ Access Point (Richtwerte, freie Sicht)

| Kombination | Reichweite ca. |
|---|---|
| ESP32 mit Platinenantenne ↔ normaler AP | 50–100 m |
| ESP32 mit Platinenantenne ↔ Outdoor-AP mit Richtantenne (z. B. CPE210, 9 dBi) | 150–300 m |
| ESP32 mit externer Antenne (U.FL, 3–5 dBi) ↔ Outdoor-AP mit Richtantenne | 300–500 m |

**Folgerung:** Für die Solarstationen ESP32 mit Anschluss für eine externe Antenne
nehmen, mindestens für S4 (ca. 350 m) und S6 (ca. 265 m).

### 6.4 Montagehöhe (Fresnel-Zone)

Funk braucht mehr als die reine Sichtlinie: Der Raum um die Verbindungslinie
(1. Fresnel-Zone) sollte zu mindestens 60 % frei sein. Der Radius in der Mitte
ist r = √(λ · d₁ · d₂ / d) mit λ = 0,125 m bei 2,4 GHz.

| Strecke | Radius Mitte | 60 % davon |
|---|---|---|
| 200 m | ca. 2,5 m | ca. 1,5 m |
| 350 m | ca. 3,3 m | ca. 2,0 m |

→ **AP auf dem Dach, Stationen mindestens 2,5–3 m hoch.** Pferde, hohes Gras
und kleine Senken stören sonst die Verbindung. Nicht durch den Wald nördlich
des Feldwegs funken: Die Strecke zu S3/S4 verläuft entlang des Wegs.

### 6.5 Alternative: ESP-NOW statt WLAN

ESP-NOW ist ein Funkprotokoll von Espressif direkt zwischen ESP32, ohne
Anmeldung an einem Access Point. Die Solarstationen senden ihre Messwerte an
einen ESP32 auf der Halle (Gateway), der sie ins Netz weitergibt.

- ESPHome unterstützt das inzwischen: Die ESPNow-Komponente erlaubt die
  Kommunikation zwischen ESP32-Geräten und kann zusammen mit dem
  Packet-Transport-Baustein Sensordaten übertragen (Quelle 8).
- Im **Long-Range-Modus** nennt Espressif Reichweiten bis etwa 1 km (Quelle 9).
  In Foren berichten Nutzer aber auch von nur etwa 200 m (Quelle 10).
  Ob der LR-Modus in ESPHome einstellbar ist, ist **noch zu prüfen**.
- Vorteil: kein Einwählen ins WLAN → kürzere Wachzeit → **weniger Strom im
  Intervallbetrieb**. Außerdem braucht es keine Outdoor-APs.
- Nachteil: Bermuda/`bluetooth_proxy` braucht die direkte API-Verbindung zu
  Home Assistant. Über ESP-NOW gehen nur fertige Werte (z. B. RSSI je Tag) zum
  Gateway, die Zonenlogik muss dann in Home Assistant oder im Gateway laufen.
- BLE-Scan und ESP-NOW/WLAN teilen sich auf dem ESP32 dasselbe 2,4-GHz-Funkteil.
  Während gesendet wird, wird nicht gescannt. Bei kurzen Sendezeiten ist das
  unkritisch.

### 6.6 Empfehlung

1. Stationen an Gebäuden: Netzstrom + Hof-WLAN/LAN, Bermuda im Dauerbetrieb.
2. Solarstationen: zuerst **ESP-NOW (LR) zu einem Gateway auf der Halle** testen.
   Das ist am stromsparendsten und braucht keine APs.
3. Rückfallebene: zwei Outdoor-APs (AP-Nord, AP-Ost) auf dem Hallendach, ESP32
   mit externer Antenne.

## 7. Auswertung amtlicher Geodaten (Luftbild, Flurstücke, Relief)

> ⚠️ **RECHERCHE:** Interpretation eines Luftbilds mit unbekanntem Aufnahmedatum.
> Linien im Gras können Zäune sein, aber auch Mäh- oder Weidegrenzen. Vor Ort bestätigen.

Daten: Bayerische Vermessungsverwaltung – www.geodaten.bayern.de (CC BY 4.0).
Die Bilder liegen nicht im Repo. Mit [`tools/geodaten_holen.py`](../../tools/geodaten_holen.py)
lassen sie sich lokal laden: DOP20, ALKIS-Parzellarkarte, Relief, Höhenlinien und eine Überlagerung.
Ausschnitt: lon 11.9515–11.9660, lat 48.2190–48.2250, 2000 × 1242 px (ca. 0,54 m/px).

### 7.1 Beobachtungen

| # | Beobachtung | Lage (ca.) | Bedeutung für Zonen |
|---|---|---|---|
| 1 | Nordwiese in zwei Längsstreifen geteilt (Grenze N–S) | lon ≈ 11.9579; Weg 11.9562, Waldrand 11.9588 | wahrscheinlich Grenze C/B, **C ist breiter als im OSM-Entwurf** |
| 2 | In der Nordwiese keine Flurstücksgrenze | – | die Teilung C/B ist nur Bewirtschaftung oder Zaun |
| 3 | Eingezäuntes Rechteck mit Gegenständen direkt östlich vom Hof | lon 11.9581–11.9598, lat 48.2216–48.2222, ca. 125 × 70 m | eigener Paddock / eigene Zone in A-West? |
| 4 | Gerade N–S-Linie in Wiese A | lon ≈ 11.9598 | mögliche Zaun- oder Zonengrenze |
| 5 | Südstreifen von A (ca. 90 m tief) farblich abgesetzt, mit N–S-Linie | Linie bei lon ≈ 11.9585 | mögliche eigene Koppel(n) im Süden |
| 6 | Flurstücksgrenze quer durch A (N–S, leicht schräg) | lon ≈ 11.9602 | Eigentums-/Pachtgrenze, evtl. auch Koppelgrenze |
| 7 | Gelände praktisch eben (alles um die Höhenlinie 510 m) | – | gut für Funk: keine Kuppen, die Stationen abschatten |
| 8 | Relief zeigt rechteckige Kanten zwischen Hof und Wiese A | – | vermutlich Platz/Auslauf-Befestigung |

### 7.2 Folgerungen

- Der OSM-Zonenplan muss an die Streifen aus dem Luftbild angepasst werden
  (Grenze C/B weiter östlich, ca. 127 m vom Feldweg).
- Wiese A ist im Luftbild feiner gegliedert als im Entwurf. Die Zonen sollten
  den echten Zäunen folgen, damit „Zone X“ auch „Koppel X“ heißt.
- Das ebene Gelände ist gut für die Funkreichweite. Begrenzend sind nur Wald,
  Gebäude und der Pferdekörper selbst.

## 8. Preise (Recherche)

> ⚠️ **RECHERCHE / RICHTWERTE:** Die Preise stammen von Shop- und Newsseiten, die
> bei der Recherche am 2026-12-20 gefunden wurden. Manche Angebote sind älter.
> Preise schwanken, Versand und Zoll sind meist nicht enthalten. Mit *Schätzung*
> markierte Werte habe ich ohne konkrete Fundstelle angesetzt.

### 8.1 Komponenten

| Komponente | Preis ca. | Bemerkung | Quelle |
|---|---|---|---|
| **Tag am Pferd** | | | |
| **Empfehlung:** Holyiot BLE-Beacon, wasserdicht | 4–8 US$ | Alibaba-Preis; Batterietyp (CR2477 bevorzugt) und einstellbares Intervall vor Kauf prüfen | [1] |
| Wasserdichter nRF52810-Beacon mit Beschleunigungssensor | ab 4,28 US$ (ab 2 Stück) | Batterietyp prüfen | [14] |
| Eigenbau: nRF52-Modul + CR2477-Halter + 3D-gedrucktes Gehäuse | ca. 10–15 € | *Schätzung*; volle Kontrolle über Intervall und PHY; Modul z. B. nRF52840 für 8,95 US$ | [15] |
| Minew MBM01 Ultra-Long-Range (nRF52833/840, Coded PHY, IP67) | ca. 25 US$ (2 Stück für 51 US$) | Hersteller nennt bis 600 m Reichweite und bis 10 Jahre Laufzeit; für häufigen Verlust eher zu teuer | [2][3] |
| Blue Charm BC04P (Coded PHY, Bewegungssensor, CR2477) | ca. 38 US$ (3er-Pack 114,99 US$) | Hersteller nennt 4 Jahre Laufzeit; für häufigen Verlust eher zu teuer | [4] |
| Rodsum AC-BLE-T110G (nRF52840, Coded PHY) | 56 £ | nur für Firmenkunden | [5] |
| **Stationen** | | | |
| ESP32-C3 SuperMini | 2,50–5 € | sehr billig, kleine Antenne → besser eine Variante mit externer Antenne | [6] |
| ESP32-S3 PowerFeather (Solar-/Akku-Management) | 30 US$ (+ kleines Solarpanel 22 US$) | für den Intervallbetrieb | [7] |
| SN1 Solar Node (IP67, Panel im Deckel) | Preis nicht gefunden | | – |
| Solarmodul 30 W, 12 V | 23–116 € | günstiger Einzelhandel bis Markenware | [8][9] |
| Solarset 30 W mit Laderegler | 245 € (Baumarkt) | auch deutlich günstigere Sets erhältlich | [10] |
| LiFePO4 12 V 12 Ah | ca. 35–56 € | | [11][12] |
| Gehäuse IP65, 12→5-V-Wandler, Kabel, Halterung | 20–30 € | *Schätzung* | – |
| **Rückkanal** | | | |
| TP-Link CPE210 (Outdoor-AP 2,4 GHz, 9 dBi, PoE) | ca. 39–45 € | für Richtfunk vom Hof entlang des Feldwegs | [13] |
| **Geodaten** | | | |
| Luftbild, Flurstücke, Relief (Bayern OpenData) | 0 € | CC BY 4.0 | Abschnitt 7 |

### 8.2 Grobe Gesamtkosten (Schätzung)

Annahme: 9 Zonen, 8 Stationen (S1, S7, S9 mit Netzstrom an Gebäuden, 5 mit Solar), 2 × CPE210.
Mit Richtantennen an den Gebäuden statt Solarstationen wird es deutlich günstiger
(je Richtung ca. 25–45 €: ESP32 mit Antennenanschluss + 2,4-GHz-Richtantenne, *Schätzung*).
Wegen 1M-PHY am Tag ggf. 1–3 weitere Solarstationen (je ca. 60–120 €).

| Posten | Variante Dauerbetrieb | Variante Intervallbetrieb |
|---|---|---|
| Solarstation je Stück | ca. 100–120 € (ESP32 + 30-W-Modul + Regler + LiFePO4 + Gehäuse) | ca. 60–80 € (PowerFeather + kleines Panel + 18650 + Gehäuse) |
| 5 Solarstationen (S2–S6) | ca. 500–600 € | ca. 300–400 € |
| 3 Netzstationen an Gebäuden (S1, S7, S9; ESP32 + Netzteil + Gehäuse) | ca. 60–90 € | ca. 60–90 € |
| 2 × Outdoor-AP CPE210 | ca. 80–90 € | ca. 80–90 € |
| **Summe ohne Tags** | **ca. 640–780 €** | **ca. 440–580 €** |
| Tag je Pferd (Empfehlung: billiger Beacon oder Eigenbau) | ca. 5–15 € | ca. 5–15 € |

**Variante „Gebäude + Zaunpfosten“ (5.4), Schätzung:**

| Posten | Preis ca. |
|---|---|
| ESP32-S3 mit u.FL-Anschluss (z. B. TinyS3/FeatherS3) | 13–15 € netto [26] |
| Yagi 2,4 GHz, ca. 14 dBi | ca. 30–48 € [27][28] |
| Panel-Antenne 9 dBi / Rundstrahler 5 dBi + Adapterkabel | ca. 10–25 € (*Schätzung*) |
| Netzteil, Gehäuse, Halterung je Station | ca. 15 € (*Schätzung*) |
| 3 × Yagi-Station (G1, G3, G5) | ca. 180–240 € |
| 3 × Panel-Station (G4, G6, G7) | ca. 120–165 € |
| 2 × Rundstrahl-Station (G2, G8) | ca. 70–90 € |
| 1 × Solarstation am Koppelzaun (P1) | ca. 60–120 € |
| **Summe ohne Tags** | **ca. 430–615 €** (keine Outdoor-APs nötig) |

Am meisten sparen lässt sich bei der Stromversorgung der Stationen. Ein
Praxistest mit 1–2 Stationen (ca. 50–150 €) klärt, ob der Intervallbetrieb reicht.

### 8.4 Marktübersicht wasserdichte BLE-Tags mit langer Laufzeit

> ⚠️ **RECHERCHE:** Laufzeiten sind **Herstellerangaben** bei deren Standard-
> einstellungen, Preise vom 2026-12-20, ohne Versand/Zoll. Ware aus China
> zzgl. Einfuhrumsatzsteuer. Für das Pferd mindestens **IP67** wählen
> (Regen, Matsch, Wälzen). Mit 10 s Sendeintervall (Abschnitt 3.4) halten
> CR2477-Tags meist länger als angegeben.

| Tag | Batterie | Laufzeit (Hersteller) | Schutz | Preis ca. | Bezugsquelle |
|---|---|---|---|---|---|
| AblueTech nRF52 Silikon-Beacon | CR2477/CR2450 | – | IP67 | 4,69 US$ (ab 5 Stück) | bestsuppliers.com (China) [16] |
| Holyiot nRF52810 wasserdicht (mit Beschleunigungssensor) | je nach Modell | je nach Modell | wasserdicht | 4–9 US$ | Alibaba (China) [1][14] |
| ⚠️ Holyiot 21011 | CR2032 | nur ca. 180 Tage | IP67 | ca. 15–20 € | div. Händler – **zu kurze Laufzeit** [17] |
| MOKOSmart M2 Asset Beacon (nRF52811, Beschleunigungs- und Hallsensor) | CR2477 | > 3 Jahre | IP67 | ca. 15 US$ | ozrobotics.com (Versand aus China) [18] |
| MOKOSmart H2A | CR2477 (1100 mAh) | bis 5 Jahre | nur IP65 | ca. 14 US$ | ozrobotics.com [19] |
| KKM K5 | CR2477 | 4 Jahre | IP67 | 23,32 £ | BeaconZone (nur Firmenkunden) [20] |
| Wellcore W908 | CR2477 | – | wasserdicht | 25,18 £ | BeaconZone (nur Firmenkunden) [21] |
| Confidex Viking Slim (BLE 5.1, NFC) | CR2477 (1000 mAh) | – | IP67 | 25,90 € | shopnfc.com (EU, ca. 3 Wochen Lieferzeit) [22] |
| Minew E7 | – | – | IP67 | – | Galaxus (DE/CH) [23] |
| Lansitec B005 | 2 × CR2477 (2000 mAh) | 5 Jahre (bei 0 dBm, 0,5 s) | IP68 | – | iot-shop.de [24] |
| Blue Charm BC04P (Coded PHY, Bewegungssensor) | CR2477 | 4 Jahre | IP67 | 114,99 US$ / 3 Stück | Newegg, Amazon [4] |
| RuuviTag Pro | CR2477T | 12–24 Monate (sendet jede Sekunde) | IP67 | 49,90 € | ruuvi.com, Galaxus [25] |

**Einordnung für das Projekt:**
- **Für einen ersten Test:** 2–3 MOKOSmart M2 (ca. 15 US$, CR2477, IP67, Bewegungssensor)
  und ein paar billige AblueTech/Holyiot-CR2477-Tags aus China (unter 5 US$) bestellen
  und an Pferd und Halfter vergleichen.
- **Aus der EU, schnell lieferbar:** Confidex Viking Slim (25,90 €).
- **Lansitec B005** hat mit 2 × CR2477 die größte Batterie, aber keinen Preis und ist eher groß.
- **Nicht geeignet:** CR2032-Modelle (Laufzeit zu kurz), IP65 (nicht dauerhaft wasserdicht),
  RuuviTag (teuer, sendet fest jede Sekunde → kürzere Laufzeit).
- Bei billigen Tags vor dem Kauf prüfen: Sendeintervall per App einstellbar (Ziel 10 s),
  Batterie wechselbar, Öse oder Halter für die Befestigung am Halfter.

### 8.3 Quellen zu den Preisen

1. Alibaba: Holyiot Location Tracking Waterproof Long Range BLE Beacon – https://www.alibaba.com/product-introduction/Holyiot-Location-Tracking-Waterproof-Long-Range_1600851889229.html
2. Walmart: 2PCS Minew MBM01 – https://www.walmart.com/c/kp/nrf52840-module
3. Minew: MBM01 Ultra-Long Range Beacon – https://www.minew.com/product/mbm01-ultra-long-range-beacon/
4. Newegg: Blue Charm BC04P-MultiBeacon (3 Pack) – https://www.newegg.com/p/0Z2-06S3-00CV1
5. BeaconZone: AC-BLE-T110G – https://www.beaconzone.co.uk/AC-BLE-T110G
6. eBay: ESP32-C3 SuperMini (z. B. Brauer-Elektronik) – https://www.ebay.de/itm/305643662394
7. CNX Software: ESP32-S3 PowerFeather – https://www.cnx-software.com/2024/04/19/esp32-s3-powerfeather-board-supports-up-to-18v-dc-for-solar-panel-input/
8. aceflex: Solarmodul 12V 30Watt Monokristallin – https://www.aceflex.de/produkt/solarmodul-12v-30watt-monokristallin/
9. RS Online: Seeit 30 W Solarmodul – https://at.rs-online.com/web/p/solarpanels/2864039
10. Bauhaus: Sunset Solarmodul-Set PV30 – https://www.bauhaus.info/solarstrom-photovoltaik/sunset-solarmodul-set-pv10/p/21890707
11. eBay: Q-Batteries 12,8V 12Ah LiFePO4 – https://www.ebay.de/itm/306398716624
12. eBay: Anvolan 12V LiFePO4 7/10/20 Ah – https://www.ebay.de/str/anvolanbrandstore/Computer-Tablets-Netzwerk/_i.html
13. heise Preisvergleich: TP-Link Pharos CPE210 – https://preisvergleich.heise.de/tp-link-pharos-cpe210-a1189570.html
14. bestsuppliers: Waterproof nRF52810 BLE 5.0 Beacon mit Beschleunigungssensor – https://bestsuppliers.com/products/tngquwwfuhbr/waterproof-iot-programmable-bluetooth-beacon-accelerometer-indooroutdoor-nrf52810-ble-50-beacon
15. SparkFun: Nordic nRF52840 BLE Module (MDBT50Q-1MV2) – https://www.sparkfun.com/products/21605
16. bestsuppliers: AblueTech nRF52 Silicon BLE Beacon – https://bestsuppliers.com/products/vrwuwsygotog/nrf52-silicon-ble-beacon-waterproof-message-push-bluetooth-beacon-tracker-5
17. electropi: Holyiot 21011 – https://www.electropi.in/holyiot-21011-nrf52810-portable-iot-device-outdoor-ibeacon-tracking-without-ear
18. ozrobotics: Waterproof Asset Tracking Beacon M2 – https://ozrobotics.com/shop/waterproof-asset-tracking-beacon/
19. ozrobotics: H2A Location Navigation Beacon – https://ozrobotics.com/shop/location-navigation-beacon/
20. BeaconZone: KKM K5 – https://www.beaconzone.co.uk/K5Beacon
21. BeaconZone: Wellcore W908 – https://www.beaconzone.co.uk/wellcore
22. shopnfc: Confidex Viking Slim – https://shopnfc.com/en/bluetooth-low-energy/498-confidex-viking-slim-bluetooth-low-energy-beacon-ip67.html
23. Galaxus: Minew E7 – https://www.galaxus.de/en/s1/product/minew-technologies-e7-no-sensor-location-beacon-ibeacon-and-eddystone-home-automation-22566524
24. iot-shop.de: Lansitec B005 – https://iot-shop.de/en/shop/la-100-02395-lansitec-100-02395-b005-bluetooth-beacon-7148
25. Ruuvi: RuuviTag Pro – https://ruuvi.com/ruuvitag-pro/
26. EXP Tech: TinyS3 / FeatherS3 ESP32-S3 mit u.FL – https://exp-tech.de/en/products/tinys3-esp32-s3-with-u-fl
27. eBay: 2,4 GHz Yagi Richtantenne 10 Elemente 14,5 dBi – https://www.ebay.de/itm/134424961399
28. RS Online: LPRS YAGI-14-2.4G – https://de.rs-online.com/web/p/wifi-antennen/7839634

## 9. Quellen

1. CNX Software: *SN1 Solar Node – An ESP32-C3-based board with IP67 enclosure, solar charging, ESPHome firmware* – https://www.cnx-software.com/2026/04/07/sn1-solar-node-an-esp32-c3-based-board-with-ip67-enclosure-solar-charging-esphome-firmware/
2. Home Assistant Community: *Battery + Solar Powered ESPHome Device with ESP32-S3 PowerFeather* – https://community.home-assistant.io/t/battery-solar-powered-esphome-device-with-esp32-s3-powerfeather/838765
3. Hackster.io: *The Solar Devboard V1 Keeps Remote Sensors Alive* – https://www.hackster.io/news/the-solar-devboard-v1-keeps-remote-sensors-alive-59a4bf33b8d1
4. ESPHome-Doku: *Bluetooth Proxy* – https://esphome.io/components/bluetooth_proxy/
5. Hackaday: *Get your ESP32 sunny side up with this solar dev board* – https://hackaday.com/2026/07/13/get-your-esp32-sunny-side-up-with-this-solar-dev-board/
6. Nordic DevZone: Current consumption when advertising on CODED (Coded PHY ca. 8 × Energie pro Paket) – https://devzone.nordicsemi.com/f/nordic-q-a/69217/current-consumption-when-advertising-on-coded
7. Bayerische Vermessungsverwaltung, OpenData (CC BY 4.0) – https://geodaten.bayern.de/opengeodata/ (WMS: DOP20, ALKIS-Parzellarkarte, DGM-Relief, Höhenlinien)
8. ESPHome: ESPNow communication Component – https://esphome.io/components/espnow/ und ESP-NOW Packet Transport – https://esphome.io/components/packet_transport/espnow/
9. Espressif Developer Portal: ESP-NOW for outdoor applications – https://developer.espressif.com/blog/esp-now-for-outdoor-applications/
10. ESP32-Forum: ESP NOW how improve distance transmission? – https://esp32.com/viewtopic.php?p=144966
