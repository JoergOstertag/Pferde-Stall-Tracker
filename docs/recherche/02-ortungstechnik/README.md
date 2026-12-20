# Ortungstechnik

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

## 2. Technologie-Vergleich

### Gerät am Pferd macht selbst die Ortung (GPS)

| Technik | Laufzeit (Richtwert) | Bemerkung |
|---|---|---|
| LoRaWAN + GPS (z. B. Dragino LGT-92, RAK-Tracker) | 1–3 Monate bei 1 Pos./15–30 min | eigenes Gateway oder TTN nötig, keine SIM |
| LTE-M / NB-IoT + GPS (übliche Tier-GPS-Halsbänder) | 1–4 Wochen | SIM/Abo, funktioniert überall |
| GSM-GPS Live-Tracking | Stunden bis Tage | nur für Ausritte sinnvoll |
| BLE-Tags (AirTag & Co.) | ~1 Jahr | ortet nur mit Handy in der Nähe – für Koppel ungeeignet |

GPS ist der größte Stromverbraucher → für minimalen Verbrauch am Pferd **ungünstig**.

### Gerät am Pferd sendet nur, Stationen orten (bevorzugt)

Das Gerät am Pferd hat kein GPS und keinen Empfänger, es sendet nur kurze
Funkimpulse. Die Stationen messen Signalstärke bzw. Laufzeit.

| Technik | Genauigkeit | Laufzeit Tag | Aufwand Stationen |
|---|---|---|---|
| **BLE RSSI (Zonen)** | ca. 5–15 m / Zone | 5–10 Jahre bei 1M-PHY und 10 s Intervall ([Tags → Batterielaufzeit](../03-tags/README.md)) | gering, ESP32 |
| BLE Angle-of-Arrival (BT 5.1) | ca. 1 m | wie BLE | teure Antennen-Arrays |
| UWB TDoA (z. B. Qorvo DW3000) | 10–30 cm | Monate bis >1 Jahr | hoch, genaue Zeitsynchronisation |
| LoRa TDoA | 20–200 m | gut | GPS-genaue Sync – **nicht empfohlen** |
| Passives RFID (UHF, ohne Batterie) | nur an Lesepunkten (wenige Meter) | unbegrenzt, Tag < 1 € | Lesegeräte teuer, erkennt nur Durchgänge (z. B. Tore), keine Ortung in der Fläche |
| Vorhandener Pferde-Chip (LF 134,2 kHz) | nur wenige cm | unbegrenzt | nur an Tränke/Futterstelle lesbar – für Zonen ungeeignet |
**Ergebnis:** Da Zonen-Genauigkeit reicht → **BLE-Beacon am Pferd + ESP32-Stationen**.

## 3. Favorisiertes Konzept: BLE-Zonen-Erkennung

### Tag am Pferd

Leitlinie: **Das Tag so billig und sparsam wie möglich bauen, den Aufwand in
die Stationen stecken.** Tags gibt es pro Pferd und sie gehen verloren,
Stationen gibt es nur einmal.

- Einfacher BLE-Beacon (nRF52810/52832), wasserdicht, **CR2477** (ca. 1000 mAh)
- **LE 1M PHY** statt Coded PHY: Coded PHY braucht pro Paket ca. 8 × so viel
  Energie ([Tags → Batterielaufzeit](../03-tags/README.md))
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

### Stationen

- ESP32 pro Zone, ca. 2–3 m hoch (Zaunpfahl, Unterstand), wetterfestes Gehäuse
- Abstand der Stationen grob 30–80 m, Zonen nicht zu klein planen
- Weil das Tag mit 1M-PHY sendet (Reichweite kleiner als Coded PHY), lieber
  **1–3 Stationen mehr** einplanen als die Tag-Laufzeit zu opfern
- Externe Antenne (z. B. ESP32-S3 mit U.FL) und erhöhte Montage verbessern
  den Empfang ohne Mehrverbrauch am Tag

### Software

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

