# Stromversorgung der Stationen

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


### Das Kernproblem

Ein ESP32 mit WLAN + Dauer-BLE-Scan zieht grob **100–150 mA ≈ 0,5 W ≈ 12 Wh/Tag**
(Schätzung, zu messen). Kleine integrierte Solarpanels schaffen das im
deutschen Winter nicht. Die fertigen Solar-ESP32-Boards sind für Sensoren mit
Deep-Sleep ausgelegt.

Beleg aus der Recherche: Beim Solar Devboard V1 war der Akku bei Aufwachen alle
10 Minuten innerhalb eines Tages leer; erst mit stündlichem Aufwachen hat es
funktioniert ([Quellen](../quellen.md) Nr. 3).

### Fertige ESPHome-fähige Solar-Boards (gefunden, nicht getestet)

| Board | Eckdaten | Quelle |
|---|---|---|
| **SN1 Solar Node** (Granz Scientific) | ESP32-C3, IP67-Gehäuse mit Solarpanel im Deckel, 1–2× 18650, ESPHome-Firmware | 1 |
| **ESP32-S3 PowerFeather** | LiPo/Li-Ion + Solar, umfangreiches Power-Management/Monitoring | 2 |
| **Solar Devboard V1** | ESP32-C6, Laderegler BQ25186 (Panel bis 18 V, Power-Path) | 3 |

### Zwei Lösungswege

1. **Intervallbetrieb:** Station wacht alle 2–5 min auf, scannt 10–20 s, meldet
   RSSI per WLAN an HA, Deep-Sleep. Für Zonen ausreichend; SN1 oder PowerFeather
   mit 2×18650 realistisch. (Durchschnittsverbrauch noch zu berechnen/messen.)
2. **Dauerbetrieb:** fertiges 12-V-Solar-Kit (Kamera-/Zaunpfahl-Kits),
   ca. 20–30 W Panel + 10–20 Ah LiFePO4, 12→5-V-Wandler, beliebiger ESP32 in
   IP65-Dose. Robust und ganzjährig.

### Panelgröße für Betrieb nur tagsüber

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
| Dauerbetrieb 24 h (mit Akku über Nacht, Winter) | 30 W + LiFePO4 10–20 Ah ([Stromversorgung](../04-stromversorgung/README.md)) |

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

### Offene Punkte

- Reicht das WLAN bis zur Koppel? Sonst Outdoor-Access-Point (eigener Strombedarf)
- Laden von Li-Ion unter 0 °C vermeiden (Laderegler mit Temperaturabschaltung / LiFePO4 mit Heizung prüfen)
