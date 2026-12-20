# Recherche: Ortungstechnik für Pferde auf der Koppel

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE**
> Dieses Dokument enthält Recherche-Ergebnisse und erste Überlegungen.
> Nichts davon ist gebaut, getestet oder verifiziert. Alle Zahlen zu
> Laufzeit, Reichweite und Verbrauch sind **Richtwerte/Schätzungen** und
> müssen in einem Praxistest bestätigt werden.
>
> Stand: 2026-12-20

---

## 1. Anforderungen

- Pferde auf der Koppel lokalisieren
- Gerät am Pferd soll **möglichst wenig Strom verbrauchen** (selten laden/Batterie wechseln)
- Es dürfen **mehrere Basisstationen** installiert werden
- Genauigkeit: **„Pferd ist in Zone X“ reicht** – keine Meter-Genauigkeit nötig
- Stationen sollen möglichst **autark (Akku + Solar)** laufen, bevorzugt mit **ESPHome**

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
| **BLE RSSI (Zonen)** | ca. 5–15 m / Zone | 1–3+ Jahre (Knopfzelle) | gering, ESP32 |
| BLE Angle-of-Arrival (BT 5.1) | ca. 1 m | wie BLE | teure Antennen-Arrays |
| UWB TDoA (z. B. Qorvo DW3000) | 10–30 cm | Monate bis >1 Jahr | hoch, genaue Zeitsynchronisation |
| LoRa TDoA | 20–200 m | gut | GPS-genaue Sync – **nicht empfohlen** |

**Ergebnis:** Da Zonen-Genauigkeit reicht → **BLE-Beacon am Pferd + ESP32-Stationen**.

## 3. Favorisiertes Konzept: BLE-Zonen-Erkennung

### 3.1 Tag am Pferd

- Fertiger BLE-Beacon (nRF52-basiert, z. B. Minew, Holyiot), wasserdicht
- Knopfzelle CR2477 o. ä., Sendeintervall 2–5 s → geschätzt 2–4 Jahre
- Montage oben am **Genickstück des Halfters** (Pferdekörper dämpft das Signal stark)
- Optional: BLE Long Range (Coded PHY) mit nRF52840 für mehr Reichweite
- **Sicherheit:** nur an Sicherheitshalfter / Halsband mit Sollbruchstelle

### 3.2 Stationen

- ESP32 pro Zone, ca. 2–3 m hoch (Zaunpfahl, Unterstand), wetterfestes Gehäuse
- Abstand der Stationen grob 30–80 m, Zonen nicht zu klein planen
- Coded PHY: ESP32-C3 / ESP32-S3 unterstützen das

### 3.3 Software

- **Variante Dauerbetrieb:** ESPHome `bluetooth_proxy` + Home-Assistant-Integration
  **Bermuda BLE Trilateration** (ordnet Geräte automatisch Bereichen zu)
- **Alternative:** ESPresense (MQTT)
- **Variante Intervallbetrieb (Solar mit kleinem Panel):** `esp32_ble_tracker` +
  `ble_rssi`-Sensor je Tag; HA wertet aus, welche Station das stärkste Signal hat.
  `bluetooth_proxy`/Bermuda setzen Dauerbetrieb voraus.
- RSSI über mehrere Pakete glätten + **Hysterese**, sonst springt die Zone
- Alarm „kein Signal seit X Minuten“ (Pferd außerhalb / Tag verloren)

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

### 4.4 Offene Punkte

- Reicht das WLAN bis zur Koppel? Sonst Outdoor-Access-Point (eigener Strombedarf)
- Laden von Li-Ion unter 0 °C vermeiden (Laderegler mit Temperaturabschaltung / LiFePO4 mit Heizung prüfen)

## 5. Gelände und Zonenplan (Entwurf)

> ⚠️ **ENTWURF:** Die Zonen und Stationsstandorte sind grob aus der OSM-Karte
> geschätzt. Welche Flächen tatsächlich Koppeln sind, ist **nicht bestätigt**.
> Für den Maßstab wurden ca. 0,4 m/px angenommen (OSM Zoom 18). Alles vor Ort prüfen.

Ziel: Man soll wissen, in **welchem Teil der Koppel** das Pferd steht, damit
man nicht alle Bereiche ablaufen muss. Minutengenaue Aktualität ist nicht nötig.

Gebiet: Bewegungsstall Brandt, Harrain, ca. 48.2223 N / 11.9590 E
([OSM](https://www.openstreetmap.org/#map=18/48.222337/11.959037))

![Zonenplan Entwurf](img/zonenplan-entwurf.png)

Originalkarte: [img/koppel-karte-osm.png](img/koppel-karte-osm.png) (© OpenStreetMap-Mitwirkende, ODbL).
Der Plan wird mit [`tools/zonenplan.py`](../tools/zonenplan.py) erzeugt (Polygone dort anpassen,
dann `python3 tools/zonenplan.py` aus dem Repo-Hauptverzeichnis).

### 5.1 Grobe Abmessungen (geschätzt)

| Fläche | Größe ca. | Bemerkung |
|---|---|---|
| Koppel C (West, links von B bis zum Feldweg), geteilt in C-Nord / C-Süd | 80–120 m × 320 m | vom Nutzer ergänzt |
| Wiese B (nördlich, zwischen Feldweg und Wald) | 170 m × 320 m | im Osten Wald → dämpft Funk |
| Wiese A (östlich, Dreieck bis zur A 94) | 550 m × bis 190 m | größte Fläche, offen |
| Hof-Nord (westlich der Halle, nördlich des Stallgebäudes) | klein | eigener Bereich; nördlich der Halle ist nur der Weg, danach B-Süd |
| Stall (ab Westkante Stallgebäude nach Osten) | – | Strom und WLAN vorhanden |
| Westlicher Hofteil | – | **kein Koppelbereich**: dort ist ein Pferd nur auf dem Weg zum/vom Ausritt |

Entfernung Hof → Ostende der Wiese A: ca. 400 m.

### 5.2 Vorgeschlagene Zonen

C-Nord, C-Süd, B-Nord, B-Süd, A-West, A-Mitte, A-Ost, Hof-Nord, Stall (9 Zonen).

Zusätzlicher Status **„nicht auf der Anlage / Ausritt“**: Der Tag wird von
keiner Station mehr gehört (oder nur schwach von S1/S7 aus Richtung
westlicher Hofteil). Die Zonen-Logik muss das von „Tag defekt / Batterie
leer“ unterscheiden, z. B. über die Dauer oder den letzten Ort (zuletzt im
Stall gesehen → wahrscheinlich Ausritt).

### 5.3 Vorgeschlagene Stationen

| Station | Standort | Deckt ab | Strom |
|---|---|---|---|
| S1 | Ecke Hof/Wiese A | A-West, Hof-Nord, B-Süd | Netz + WLAN |
| S2 | Mitte Wiese B-Nord | B-Nord | Solar |
| S3 | Feldweg zwischen A und B | A-Mitte, Rand B-Süd | Solar |
| S4 | Feldweg, Ostteil | A-Ost | Solar |
| S5 | Südrand Wiese A | Süden A-West/A-Mitte | Solar |
| S6 | Koppel C-Nord | C-Nord | Solar |
| S8 | Koppel C-Süd | C-Süd | Solar |
| S7 | Stall | Stall, Hof-Nord | Netz + WLAN |

### 5.4 Folgerungen

- Der **Feldweg zwischen Wiese A und B** ist ein guter Montageort: Er liegt
  zentral, ist erreichbar, und Stationen dort sehen auf beide Wiesen.
- Bei 190–320 m Ausdehnung reicht Standard-BLE (30–80 m) pro Station knapp.
  **BLE Long Range (Coded PHY)** bei Tag und Stationen wird empfohlen.
- **WLAN bis ca. 400 m** vom Hof ist ohne Hilfe unwahrscheinlich. Optionen:
  Richtfunk-Outdoor-AP am Hof entlang des Feldwegs, ESP-NOW-Kette zwischen den
  Stationen zur Hof-Station S1, oder LoRa als Rückkanal.
- Hof-Nord und Stall liegen dicht beieinander. Die Trennung per Signalstärke
  wird dort am unsichersten sein; ggf. eine eigene Station direkt in Hof-Nord.
- Mit dem Intervallbetrieb (alle 2–5 min) passt das Ziel „nicht alles ablaufen
  müssen“ gut.

## 6. Quellen

1. CNX Software: *SN1 Solar Node – An ESP32-C3-based board with IP67 enclosure, solar charging, ESPHome firmware* – https://www.cnx-software.com/2026/04/07/sn1-solar-node-an-esp32-c3-based-board-with-ip67-enclosure-solar-charging-esphome-firmware/
2. Home Assistant Community: *Battery + Solar Powered ESPHome Device with ESP32-S3 PowerFeather* – https://community.home-assistant.io/t/battery-solar-powered-esphome-device-with-esp32-s3-powerfeather/838765
3. Hackster.io: *The Solar Devboard V1 Keeps Remote Sensors Alive* – https://www.hackster.io/news/the-solar-devboard-v1-keeps-remote-sensors-alive-59a4bf33b8d1
4. ESPHome-Doku: *Bluetooth Proxy* – https://esphome.io/components/bluetooth_proxy/
5. Hackaday: *Get your ESP32 sunny side up with this solar dev board* – https://hackaday.com/2026/07/13/get-your-esp32-sunny-side-up-with-this-solar-dev-board/
