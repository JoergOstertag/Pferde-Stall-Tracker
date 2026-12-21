# Tag am Pferd: Laufzeit und Marktübersicht

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

Quellennummern [n] in der Marktübersicht: siehe [Preisquellen](../08-kosten/README.md#quellen-zu-den-preisen).

### Batterielaufzeit des Tags (Schätzung)

> ⚠️ **SCHÄTZUNG:** Berechnet mit [`tools/tag_laufzeit.py`](../../../tools/tag_laufzeit.py).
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

### Marktübersicht wasserdichte BLE-Tags mit langer Laufzeit

> ⚠️ **RECHERCHE:** Laufzeiten sind **Herstellerangaben** bei deren Standard-
> einstellungen, Preise vom 2026-12-20, ohne Versand/Zoll. Ware aus China
> zzgl. Einfuhrumsatzsteuer. Für das Pferd mindestens **IP67** wählen
> (Regen, Matsch, Wälzen). Mit 10 s Sendeintervall ([Tags → Batterielaufzeit](../03-tags/README.md)) halten
> CR2477-Tags meist länger als angegeben.

Sortiert nach dem günstigsten Euro-Preis (ohne Versand/Zoll; Gesamtpreise in den
[Preisquellen](../08-kosten/README.md#quellen-zu-den-preisen)), Tags ohne Preis am Ende.

| Tag | Batterie | Laufzeit (Hersteller) | Schutz | Preis ca. | Bezugsquelle |
|---|---|---|---|---|---|
| Holyiot nRF52810 wasserdicht (mit Beschleunigungssensor) | je nach Modell | je nach Modell | wasserdicht | 4–⁠9 US$ (≈ 3,40–⁠7,80 €); AliExpress 3,52–⁠7,42 US$ (≈ 3,00–⁠6,40 €) | Alibaba (China) [1][14], AliExpress [51][52][53] |
| AblueTech nRF52 Silikon-Beacon | CR2477/CR2450 | – | IP67 | 4,69 US$ (≈ 4,00 €) (ab 5 Stück) | bestsuppliers.com (China) [16] |
| Feasycom FSC-BP108B (DA14531, BLE 5.1) | wechselbar | bis 6 Jahre | IP67 | 8,50 US$ (≈ 7,30 €) | AliExpress [54], Amazon.de [55] |
| MOKOSmart H2A | CR2477 (1100 mAh) | bis 5 Jahre | nur IP65 | ca. 14 US$ (≈ 12 €) | ozrobotics.com [19] |
| MOKOSmart M2 Asset Beacon (nRF52811, Beschleunigungs- und Hallsensor) | CR2477 | > 3 Jahre | IP67 | ca. 15 US$ (≈ 13 €) | ozrobotics.com (Versand aus China) [18] |
| ⚠️ Holyiot 21011 | CR2032 | nur ca. 180 Tage | IP67 | ca. 15–⁠20 € | div. Händler – **zu kurze Laufzeit** [17] |
| Confidex Viking Slim (BLE 5.1, NFC) | CR2477 (1000 mAh) | – | IP67 | 25,90 € | shopnfc.com (EU, ca. 3 Wochen Lieferzeit) [22] |
| KKM K5 | CR2477 | 4 Jahre | IP67 | 23,32 £ (≈ 27 €) | BeaconZone (nur Firmenkunden) [20] |
| Wellcore W908 | CR2477 | – | wasserdicht | 25,18 £ (≈ 29 €) | BeaconZone (nur Firmenkunden) [21] |
| RuuviTag Pro | CR2477T | 12–24 Monate (sendet jede Sekunde) | IP67 | 49,90 € | ruuvi.com, Galaxus [25] |
| Blue Charm BC04P (Coded PHY, Bewegungssensor) | CR2477 | 4 Jahre | IP67 | 114,99 US$ (≈ 100 €) / 3 Stück; Amazon.de ca. 59–⁠63 € je Stück | Newegg [4], Amazon.de [56]; BC05 [57] |
| Minew E7 | – | – | IP67 | – | Galaxus (DE/CH) [23] |
| Lansitec B005 | 2 × CR2477 (2000 mAh) | 5 Jahre (bei 0 dBm, 0,5 s) | IP68 | – | iot-shop.de [24] |
| Minew E9 Dear Beacon | 1000-mAh-Knopfzelle | – | IP67 | – | Amazon.de [58] |

### Wiederaufladbare wasserdichte Tags

> Recherche 2026-12-21, Herstellerangaben, nicht getestet.

Es gibt sie, aber nur wenige. Meist sind es Armbänder oder Ausweiskarten für
Personen, die per USB-Clip oder Magnet geladen werden:

| Tag | Schutz | Akku / Laufzeit (Hersteller) | Preis ca. | Quelle |
|---|---|---|---|---|
| MOKOSmart LoRaWAN-/BLE-GPS-Tracker (Badge) | IP67 | Akku; GPS-Tracker, kein reiner Beacon | 65 US$ (≈ 57 €) | [ozrobotics.com](https://ozrobotics.com/shop/gps-tracker-lorawan-ble-rechargeable/) |
| BeaconZone W59 (Armband) | IP67 | Akku, bis 16 Monate je nach Einstellung, bis 100 m | – (nur Firmenkunden) | [beaconzone.co.uk](https://www.beaconzone.co.uk/W59Beacon) |
| Minew MWC01 (Badge, Kreditkartenformat) | IP67 | 270–320 mAh, magnetisches Laden | – | [minew.com](https://de.minew.com/product/mwc01-bluetooth-rechargeable-badge/) |
| Minew B8 (Armband) | IP67 (laut Händler) | Akku | – | über Händler |
| Minew B10 (Armband) | nur IP66 | 100 mAh Li-Ion | – | [beaconzone.co.uk](https://www.beaconzone.co.uk/B10) |

Übersicht wiederaufladbarer Beacons: [BeaconZone-Blog](https://www.beaconzone.co.uk/blog/?p=7997).

**Laufzeit mit Akku** (geschätzt mit [`tools/tag_laufzeit.py`](../../../tools/tag_laufzeit.py),
1M-PHY, 8 µA Ruhestrom wegen Lade- und Schutzschaltung, 70 % nutzbar,
wegen Selbstentladung höchstens 2 Jahre angesetzt):

| Akku | Sendeintervall 1 s | Sendeintervall 10 s |
|---|---|---|
| 100 mAh | ca. 4 Monate | ca. 10 Monate |
| 270–320 mAh | ca. 11–13 Monate | ca. 2 Jahre (begrenzt durch Selbstentladung) |
| zum Vergleich: CR2477 (1000 mAh, nicht ladbar) | | bis 10 Jahre |

**Bewertung für Pferde:**
- **Nachteil:** Zum Laden muss der Tag vom Halfter ab. Bei mehreren Pferden
  heißt das regelmäßiges Einsammeln. Lithium-Akkus dürfen unter 0 °C nicht geladen
  werden, im Winter also nur drinnen. Akkus altern auch, wenn man sie nicht benutzt.
- **Vorteil:** Kein Batteriewechsel, und Ladestand sowie Laden sind einfach.
- **Empfehlung:** Für Phase 1 bleibt ein **CR2477-Tag mit 10 s Sendeintervall**
  besser: mehrere Jahre ohne Eingriff, und der Batteriewechsel kostet ca. 1–2 €.
  Ein Akku-Tag lohnt sich nur, wenn man ihn ohnehin regelmäßig abnimmt,
  z. B. Halfter nur beim Weidegang.

**Einordnung für das Projekt:**
- **Für einen ersten Test:** 2–3 MOKOSmart M2 (ca. 15 US$ (≈ 13 €), CR2477, IP67, Bewegungssensor)
  und ein paar billige AblueTech/Holyiot-CR2477-Tags aus China (unter 5 US$ (≈ 4,30 €)) bestellen
  und an Pferd und Halfter vergleichen.
- **Aus der EU, schnell lieferbar:** Confidex Viking Slim (25,90 €).
- **Lansitec B005** hat mit 2 × CR2477 die größte Batterie, aber keinen Preis und ist eher groß.
- **Nicht geeignet:** CR2032-Modelle (Laufzeit zu kurz), IP65 (nicht dauerhaft wasserdicht),
  RuuviTag (teuer, sendet fest jede Sekunde → kürzere Laufzeit).
- Bei billigen Tags vor dem Kauf prüfen: Sendeintervall per App einstellbar (Ziel 10 s),
  Batterie wechselbar, Öse oder Halter für die Befestigung am Halfter.
