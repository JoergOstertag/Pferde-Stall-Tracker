# ESP-Boards für die Stationen

> ⚠️ **STATUS: RECHERCHE** – nichts gekauft oder getestet. Preise ohne Versand
> und Zoll, Gesamtpreise in den [Preisquellen](../quellen.md). Zurück zur
> [Kostenübersicht](../README.md).

Jede Station ist ein ESP32 mit ESPHome als Bluetooth-Proxy
([ha/](../../../../ha/README.md)). Welches Board passt, hängt an zwei Fragen:

1. **Antenne:** Die Hof-Stationen (HO, HN, GS) kommen mit der Antenne auf der
   Platine aus, die kurze Reichweite ist dort sogar erwünscht. Die
   Koppel-Stationen (N1, N2, OF, ON) brauchen einen **Antennenanschluss**
   (u.FL) für Yagi oder Panel ([Stationen](../../06-stationen/README.md#phase-1-nur-gebäude)).
2. **Netz:** Für die ersten Versuche WLAN (über Powerline-WLAN-APs), später
   evtl. LAN/PoE. Nur die Olimex-Boards können beides.

Chips kurz: **ESP32** (klassisch, 2 Kerne) und **ESP32-S3** (2 Kerne) sind für
den Bluetooth-Proxy am bewährtesten. **ESP32-C6** (1 Kern, WLAN 6) läuft mit
esp-idf, so ist die Hof-Konfiguration geschrieben. **ESP32-C3** (1 Kern) ist
knapp, wenn WLAN und BLE-Scan gleichzeitig laufen.

## Boards mit Antenne auf der Platine (Hof-Stationen)

| Board | Chip | Netz | Preis ca. | Gesamt ca. inkl. Versand/Zoll | Bemerkung | Quelle |
|---|---|---|---|---|---|---|
| ESP32-C3 SuperMini | ESP32-C3 | WLAN | 2,50–⁠5 € | 7,50–⁠10 € | sehr billig, 1 Kern, kleine Antenne | [6] |
| Espressif ESP32-C6-DevKitC-1-N8 | ESP32-C6 | WLAN | 7,53 € | 14 € | Referenzboard, passt genau zu `board: esp32-c6-devkitc-1` | [59] |
| Waveshare ESP32-C6 Mini (mit Stiftleisten) | ESP32-C6 | WLAN | 8,90 € | 14 € | aus DE (BerryBase) | [60] |
| ESP32-C6 SuperMini (mit Stiftleisten) | ESP32-C6 | WLAN | 6,75 € | 15 € | billigstes C6-Board aus der EU | [61] |
| Olimex ESP32-POE-ISO (ohne EA) | ESP32 | LAN/PoE oder WLAN | 24,95 € | 33 € | Platinenantenne; für Hof mit LAN-Anschluss | [35] |

## Boards mit Antennenanschluss (Koppel-Stationen)

| Board | Chip | Netz | Preis ca. | Gesamt ca. inkl. Versand/Zoll | Bemerkung | Quelle |
|---|---|---|---|---|---|---|
| Seeed XIAO ESP32C6 (aus NL) | ESP32-C6 | WLAN | 8,25 € | 16 € | wie oben, Tinytronics (NL): kein Zoll, schneller | [64] |
| TinyS3 / FeatherS3 (ESP32-S3 mit u.FL) | ESP32-S3 | WLAN | 13,22 € | 21 € | netto | [26] |
| ESP32-DevKitC mit WROOM-32U | ESP32 | WLAN | 3,98 € | 24 € | u.FL, Antenne nicht dabei; eBay, Versand vermutlich aus China; ESPHome `board: esp32dev` | [63] |
| Seeed XIAO ESP32C6 | ESP32-C6 | WLAN | 5,20 US$ (≈ 4,50 €) | 24 € | Keramikantenne **und** u.FL, Umschalten per GPIO 3/14, [ESPHome-Vorlage](../../../../ha/esphome/common/station-xiao-esp32c6-wifi.yaml) fertig; Herstellershop Seeed, Versand aus China | [62] |
| **Olimex ESP32-POE-ISO-EA** | ESP32 | **LAN/PoE oder WLAN** | 32,65 € | 41 € | **Empfehlung**: gleiche Platine für erste Versuche (WLAN) und später LAN/PoE; ESPHome-Konfiguration fertig | [49] |
| ESP32-S3 PowerFeather | ESP32-S3 | WLAN | 30 US$ (≈ 26 €) | 64 € | mit Solar-/Akku-Laderegler, für Solarstationen | [7] |

## Empfehlung Phase 1

| Station | Board | Gesamt ca. inkl. Versand |
|---|---|---|
| HO, HN, GS (Hof) | 3 × ESP32-C6-DevKitC-1 oder C6 SuperMini, eine Bestellung | ca. 29–⁠32 € |
| N1, N2, OF, ON (Koppeln) | 4 × Olimex ESP32-POE-ISO-EA, eine Bestellung | ca. 140 € |

**Sparvarianten Koppeln** (nur WLAN, für LAN/PoE später braucht es neue Boards):

- **Seeed XIAO ESP32C6** mit u.FL (ca. 16 € aus NL [64]): ESPHome-Vorlage fertig
  ([station-xiao-esp32c6-wifi.yaml](../../../../ha/esphome/common/station-xiao-esp32c6-wifi.yaml)),
  in `tools/ha_config.py` `KOPPEL_BOARD = "xiao"` setzen. Die Vorlage schaltet
  beim Start auf die externe Antenne.
- **ESP32-DevKitC mit WROOM-32U:** 4 Stück in einer Bestellung aus China ca. 38 €
  inkl. Versand und Zoll, ohne Antenne. Eine ESPHome-Vorlage gibt es dafür noch
  nicht (`board: esp32dev`, kein Ethernet).

Fertige Geräte mit Gehäuse und Stromversorgung (Shelly, Olimex-Box, Solar-Kits):
[Fertige Stationen](fertiggeraete.md).
