# Marktübersicht Tags

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

Welche BLE-Tags für das Pferd in Frage kommen, mit Preisen und Bezugsquellen.
Allgemeines zum Tag (Batterielaufzeit, Sendeintervall, Akku oder Knopfzelle):
[Tags](../../03-tags/README.md). Quellennummern [n]: siehe
[Preisquellen](../quellen.md), dort auch die Gesamtpreise
inkl. Versand und Zoll. Die Tabellen sind nach Kosten sortiert
([`tools/kosten_tabellen.py`](../../../../tools/kosten_tabellen.py)).

## Wasserdichte BLE-Tags mit langer Laufzeit (Knopfzelle)

> ⚠️ **RECHERCHE:** Laufzeiten sind **Herstellerangaben** bei deren Standard-
> einstellungen, Preise vom 2026-12-20, ohne Versand/Zoll. Ware aus China
> zzgl. Einfuhrumsatzsteuer. Für das Pferd mindestens **IP67** wählen
> (Regen, Matsch, Wälzen). Mit 10 s Sendeintervall ([Tags → Batterielaufzeit](../../03-tags/README.md#batterielaufzeit-des-tags-schätzung)) halten
> CR2477-Tags meist länger als angegeben.

Sortiert nach dem günstigsten Euro-Preis (ohne Versand/Zoll; Gesamtpreise in den
[Preisquellen](../quellen.md)), Tags ohne Preis am Ende.

| Tag | Batterie | Laufzeit (Hersteller) | Schutz | Preis ca. | Bezugsquelle |
|---|---|---|---|---|---|
| ⚠️ DX-SMART DX-CP27 (DA14531) | CR2032 (ca. 210 mAh) | ca. 1 Jahr (bei 500 ms) | IP67 | 2,35–⁠2,51 US$ (≈ 2,00–⁠2,10 €) | AliExpress [73], Datenblatt [74], Amazon.com [75] – **für den ersten Test gut**, für Dauerbetrieb Laufzeit zu kurz, Batterie vermutlich nicht wechselbar ([Testaufbau](../../09-testaufbau/README.md#tag-dx-cp27)) |
| Holyiot nRF52810 wasserdicht (mit Beschleunigungssensor) | je nach Modell | je nach Modell | wasserdicht | 4–⁠9 US$ (≈ 3,40–⁠7,80 €); AliExpress 3,52–⁠7,42 US$ (≈ 3,00–⁠6,40 €) | Alibaba (China) [1][14], AliExpress [51][52][53] |
| AblueTech nRF52 Silikon-Beacon | CR2477/CR2450 | – | IP67 | 4,69 US$ (≈ 4,00 €) (ab 5 Stück) | bestsuppliers.com (China) [16] |
| Feasycom FSC-BP108B (DA14531, BLE 5.1) | wechselbar | bis 6 Jahre | IP67 | 8,50 US$ (≈ 7,30 €) | AliExpress [54], Amazon.de [55] |
| MOKOSmart H2A | CR2477 (1100 mAh) | bis 5 Jahre | nur IP65 | ca. 14 US$ (≈ 12 €) | ozrobotics.com [19] |
| MOKOSmart M2 Asset Beacon (nRF52811, Beschleunigungs- und Hallsensor) | CR2477 | > 3 Jahre | IP67 | ca. 15 US$ (≈ 13 €) | ozrobotics.com (Versand aus China) [18] |
| Lansitec B005 | 2 × CR2477 (2000 mAh) | 5 Jahre (bei 0 dBm, 0,5 s) | IP68 | 14,16 € | iot-shop.de (am 2026-12-21 nicht bestellbar) [24] |
| ⚠️ Holyiot 21011 | CR2032 | nur ca. 180 Tage | IP67 | ca. 15–⁠20 € | div. Händler – **zu kurze Laufzeit** [17] |
| Confidex Viking Slim (BLE 5.1, NFC) | CR2477 (1000 mAh) | – | IP67 | 25,90 € | shopnfc.com (EU, ca. 3 Wochen Lieferzeit) [22] |
| KKM K5 | CR2477 | 4 Jahre | IP67 | 23,32 £ (≈ 27 €) | BeaconZone (nur Firmenkunden) [20] |
| Wellcore W908 | CR2477 | – | wasserdicht | 25,18 £ (≈ 29 €) | BeaconZone (nur Firmenkunden, am 2026-12-21 ausverkauft) [21] |
| RuuviTag Pro | CR2477T | 12–24 Monate (sendet jede Sekunde) | IP67 | 49,90 € | ruuvi.com, Galaxus [25] |
| Blue Charm BC04P (Coded PHY, Bewegungssensor) | CR2477 | 4 Jahre | IP67 | 114,99 US$ (≈ 100 €) / 3 Stück; Amazon.de ca. 59–⁠63 € je Stück | Newegg [4], Amazon.de [56]; BC05 [57] |
| Minew E7 | – | – | IP67 | – | Galaxus (DE/CH) [23] |
| Minew E9 Dear Beacon | 1000-mAh-Knopfzelle | – | IP67 | – | Amazon.de [58] |

## Wiederaufladbare wasserdichte Tags

> Recherche 2026-12-21, Herstellerangaben, nicht getestet. Bewertung und
> Laufzeit mit Akku: [Tags → Wiederaufladbare Tags](../../03-tags/README.md#wiederaufladbare-wasserdichte-tags).

| Tag | Schutz | Akku / Laufzeit (Hersteller) | Preis ca. | Quelle |
|---|---|---|---|---|
| MOKOSmart LoRaWAN-/BLE-GPS-Tracker (Badge) | IP67 | Akku; GPS-Tracker, kein reiner Beacon | 65 US$ (≈ 57 €) | [ozrobotics.com](https://ozrobotics.com/shop/gps-tracker-lorawan-ble-rechargeable/) |
| BeaconZone W59 (Armband) | IP67 | Akku, bis 16 Monate je nach Einstellung, bis 100 m | – (nur Firmenkunden) | [beaconzone.co.uk](https://www.beaconzone.co.uk/W59Beacon) |
| Minew MWC01 (Badge, Kreditkartenformat) | IP67 | 270–320 mAh, magnetisches Laden | – | [minew.com](https://de.minew.com/product/mwc01-bluetooth-rechargeable-badge/) |
| Minew B8 (Armband) | IP67 (laut Händler) | Akku | – | über Händler |
| Minew B10 (Armband) | nur IP66 | 100 mAh Li-Ion | – | [beaconzone.co.uk](https://www.beaconzone.co.uk/B10) |

Übersicht wiederaufladbarer Beacons: [BeaconZone-Blog](https://www.beaconzone.co.uk/blog/?p=7997).

## Kaufempfehlung

- **Für einen ersten Test:** 2–3 MOKOSmart M2 (ca. 15 US$ (≈ 13 €), CR2477, IP67, Bewegungssensor)
  und ein paar billige AblueTech/Holyiot-CR2477-Tags aus China (unter 5 US$ (≈ 4,30 €)) bestellen
  und an Pferd und Halfter vergleichen.
- **Aus der EU, schnell lieferbar:** Confidex Viking Slim (25,90 €).
- **Lansitec B005** hat mit 2 × CR2477 die größte Batterie, aber keinen Preis und ist eher groß.
- **Nicht geeignet:** CR2032-Modelle (Laufzeit zu kurz), IP65 (nicht dauerhaft wasserdicht),
  RuuviTag (teuer, sendet fest jede Sekunde → kürzere Laufzeit).
- Bei billigen Tags vor dem Kauf prüfen: Sendeintervall per App einstellbar (Ziel 10 s),
  Batterie wechselbar, Öse oder Halter für die Befestigung am Halfter.
