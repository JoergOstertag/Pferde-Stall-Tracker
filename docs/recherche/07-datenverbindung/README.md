# Datenverbindung der Stationen zur Basis

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


> ⚠️ **RECHERCHE / RICHTWERTE:** Die Reichweiten gelten bei freier Sicht und
> hängen stark von Antenne, Montagehöhe und Gelände ab. Vor dem Kauf an der
> weitesten Strecke (Halle → S4, ca. 350 m) testen.

### Wo die Basis hin sollte: aufs Hallendach

- Höchster Punkt, Netzstrom und LAN vorhanden
- Liegt am Knick zwischen den Nordkoppeln (K1–K3) und Wiese A, damit sind die Wege zu allen Stationen kurz
- Von der Halle aus liegen die Stationen in einem Fächer von etwa 340° (NNW)
  bis 120° (OSO), also rund 140°. Ein Richtfunk-AP wie der CPE210 deckt etwa 60° ab.
  Daher **zwei Outdoor-APs**:
  - **AP-Nord**, Mittelrichtung ca. 355° → Nordkoppeln K1–K3
  - **AP-Ost**, Mittelrichtung ca. 95° → Wiese A
- Die Stationen am Hof (S7, S9) hängen am normalen Hof-WLAN oder per Kabel.

Im Zonenplan sind die APs und ihre Abdeckungsfächer eingezeichnet.

### Abstände und Richtungen (aus dem Zonenplan berechnet)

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

### Reichweite ESP32 ↔ Access Point (Richtwerte, freie Sicht)

| Kombination | Reichweite ca. |
|---|---|
| ESP32 mit Platinenantenne ↔ normaler AP | 50–100 m |
| ESP32 mit Platinenantenne ↔ Outdoor-AP mit Richtantenne (z. B. CPE210, 9 dBi) | 150–300 m |
| ESP32 mit externer Antenne (U.FL, 3–5 dBi) ↔ Outdoor-AP mit Richtantenne | 300–500 m |

**Folgerung:** Für die Solarstationen ESP32 mit Anschluss für eine externe Antenne
nehmen, mindestens für S4 (ca. 350 m) und S6 (ca. 265 m).

### Montagehöhe (Fresnel-Zone)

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

### Alternative: ESP-NOW statt WLAN

ESP-NOW ist ein Funkprotokoll von Espressif direkt zwischen ESP32, ohne
Anmeldung an einem Access Point. Die Solarstationen senden ihre Messwerte an
einen ESP32 auf der Halle (Gateway), der sie ins Netz weitergibt.

- ESPHome unterstützt das inzwischen: Die ESPNow-Komponente erlaubt die
  Kommunikation zwischen ESP32-Geräten und kann zusammen mit dem
  Packet-Transport-Baustein Sensordaten übertragen ([Quellen](../quellen.md) Nr. 8).
- Im **Long-Range-Modus** nennt Espressif Reichweiten bis etwa 1 km ([Quellen](../quellen.md) Nr. 9).
  In Foren berichten Nutzer aber auch von nur etwa 200 m ([Quellen](../quellen.md) Nr. 10).
  Ob der LR-Modus in ESPHome einstellbar ist, ist **noch zu prüfen**.
- Vorteil: kein Einwählen ins WLAN → kürzere Wachzeit → **weniger Strom im
  Intervallbetrieb**. Außerdem braucht es keine Outdoor-APs.
- Nachteil: Bermuda/`bluetooth_proxy` braucht die direkte API-Verbindung zu
  Home Assistant. Über ESP-NOW gehen nur fertige Werte (z. B. RSSI je Tag) zum
  Gateway, die Zonenlogik muss dann in Home Assistant oder im Gateway laufen.
- BLE-Scan und ESP-NOW/WLAN teilen sich auf dem ESP32 dasselbe 2,4-GHz-Funkteil.
  Während gesendet wird, wird nicht gescannt. Bei kurzen Sendezeiten ist das
  unkritisch.

### Empfehlung

1. Stationen an Gebäuden: Netzstrom + Hof-WLAN/LAN, Bermuda im Dauerbetrieb.
2. Solarstationen: zuerst **ESP-NOW (LR) zu einem Gateway auf der Halle** testen.
   Das ist am stromsparendsten und braucht keine APs.
3. Rückfallebene: zwei Outdoor-APs (AP-Nord, AP-Ost) auf dem Hallendach, ESP32
   mit externer Antenne.
