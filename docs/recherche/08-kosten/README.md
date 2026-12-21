# Preise und Kosten

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


> ⚠️ **RECHERCHE / RICHTWERTE:** Die Preise stammen von Shop- und Newsseiten, die
> bei der Recherche am 2026-12-20 gefunden wurden. Manche Angebote sind älter.
> Preise schwanken. Versand und Zoll sind in der Spalte „Gesamt ca.“ der
> [Preisquellen](#quellen-zu-den-preisen) eingerechnet, in den übrigen Tabellen nicht. Mit *Schätzung*
> markierte Werte habe ich ohne konkrete Fundstelle angesetzt.

**Sortierung:** Alle Tabellen sind innerhalb jeder Kategorie **nach Kosten
aufsteigend** sortiert, die Preisquellen nach dem Gesamtpreis inkl. Versand und
Zoll. Zeilen ohne Preis stehen am Ende der Kategorie. Preisangaben werden nicht
umbrochen, die Tabellen sind deshalb breiter (auf GitHub seitlich scrollen).
Sortiert mit [`tools/kosten_tabellen.py`](../../../tools/kosten_tabellen.py).

### Komponenten

| Komponente | Preis ca. | Bemerkung | Quelle |
|---|---|---|---|
| **Tag am Pferd** |  |  |  |
| Holyiot nRF52810-Tag bei AliExpress | 3,52–⁠7,42 US$ (≈ 3,00–⁠6,40 €) | Endkunden, Einzelstück möglich; Batterietyp prüfen | [51][52] |
| **Empfehlung:** Holyiot BLE-Beacon, wasserdicht | 4–⁠8 US$ (≈ 3,40–⁠6,90 €) | Alibaba-Preis; Batterietyp (CR2477 bevorzugt) und einstellbares Intervall vor Kauf prüfen | [1] |
| Wasserdichter nRF52810-Beacon mit Beschleunigungssensor | ab 4,28 US$ (≈ 3,70 €) (ab 2 Stück) | Batterietyp prüfen | [14] |
| Feasycom FSC-BP108B (IP67, Batterie wechselbar) | 8,50 US$ (≈ 7,30 €) (AliExpress) | Endkunden; Amazon.de ohne Preis | [54][55] |
| Eigenbau: nRF52-Modul + CR2477-Halter + 3D-gedrucktes Gehäuse | ca. 10–⁠15 € | *Schätzung*; volle Kontrolle über Intervall und PHY; Modul z. B. nRF52840 für 8,95 US$ (≈ 7,70 €) | [15] |
| Minew MBM01 Ultra-Long-Range (nRF52833/840, Coded PHY, IP67) | ca. 25 US$ (≈ 22 €) (2 Stück für 51 US$ (≈ 44 €)) | Hersteller nennt bis 600 m Reichweite und bis 10 Jahre Laufzeit; für häufigen Verlust eher zu teuer | [2][3] |
| Blue Charm BC04P (Coded PHY, Bewegungssensor, CR2477) | ca. 38 US$ (≈ 33 €) (3er-Pack 114,99 US$ (≈ 100 €)) | Hersteller nennt 4 Jahre Laufzeit; für häufigen Verlust eher zu teuer | [4] |
| Blue Charm BC04P bei Amazon.de | ca. 59–⁠63 € je Stück | Lieferung aus DE, kein Zoll | [56] |
| Rodsum AC-BLE-T110G (nRF52840, Coded PHY) | 56 £ (≈ 64 €) | nur für Firmenkunden | [5] |
| **Stationen (Boards und Fertiggeräte)** |  |  |  |
| ESP32-C3 SuperMini | 2,50–⁠5 € | sehr billig, kleine Antenne → besser eine Variante mit externer Antenne | [6] |
| **Fertige Netzstation:** Shelly Outdoor Plug S Gen3 (IP44, 230 V) | ca. 15–⁠31 € | interne Antenne → nur Stall/kurze Wege | [29][30] |
| **Fertige Netzstation:** Shelly 1 Gen3 + Sonoff-IP66-Box | ca. 17–⁠29 € | 230 V-Anschluss durch Elektrofachkraft | [32][33][34] |
| ESP32-S3 PowerFeather (Solar-/Akku-Management) | 30 US$ (≈ 26 €) (+ kleines Solarpanel 22 US$ (≈ 19 €)) | für den Intervallbetrieb | [7] |
| **Fertige Netzstation:** Olimex ESP32-POE-ISO(-EA) + Box | ca. 33 € | PoE, ESPHome, EA-Variante mit Antennenanschluss | [35][36] |
| Heltec Solar Kit (5-W-Panel, 1–4 × 18650, wasserdicht), ohne Board | 42,94–⁠45,20 US$ (≈ 37–⁠39 €) / 108,90 € (EU) | für Heltec V3/V4 (ESP32-S3) | [39][40] |
| SN1 Solar Node (ESP32-C3, IP67, Panel im Deckel, ESPHome) | 49,99 US$ (≈ 43 €) | fertig, ohne 18650-Akkus; Panel klein → Intervallbetrieb | [38] |
| **Strom und Gehäuse** |  |  |  |
| USB-Netzteil 5 V (Markenware) | ca. 7,50–⁠13 € | Strom für eine Station an 230 V, ohne Elektroinstallation | [50] |
| Gehäuse IP65, 12→5-V-Wandler, Kabel, Halterung | 20–⁠30 € | *Schätzung* | – |
| Solarmodul 30 W, 12 V | 23–⁠116 € | günstiger Einzelhandel bis Markenware | [8][9] |
| LiFePO4 12 V 12 Ah | ca. 35–⁠56 € |  | [11][12] |
| Solarset 30 W mit Laderegler | 245 € (Baumarkt) | auch deutlich günstigere Sets erhältlich | [10] |
| **Netzwerk** |  |  |  |
| Powerline-Set nur LAN | ab ca. 36 € | Alternative: Olimex per LAN am Adapter, WLAN entfällt | [48] |
| TP-Link CPE210 (Outdoor-AP 2,4 GHz, 9 dBi, PoE) | ca. 39–⁠45 € | für Richtfunk vom Hof entlang des Feldwegs | [13] |
| Powerline-Set mit WLAN-AP (Basis am Router + AP an der Steckdose nahe der Station) | ca. 50–⁠97 € je Set mit 1 AP, ab 80 € mit 2 APs | **erste Versuche ohne LAN-Kabel**; Stationen per WLAN | [45][46][47] |
| **Geodaten** |  |  |  |
| Luftbild, Flurstücke, Relief (Bayern OpenData) | 0 € | CC BY 4.0 | [Geodaten](../05-gelaende/geodaten.md) |

Marktübersicht der Tags mit Kaufempfehlung: [Marktübersicht Tags](tags/README.md).
Übersicht aller Fertiggeräte (230 V und Solar): [Fertige ESP32-Stationen](../06-stationen/fertiggeraete.md).

### Grobe Gesamtkosten (Schätzung)

Annahme: 9 Zonen, 8 Stationen (S1, S7, S9 mit Netzstrom an Gebäuden, 5 mit Solar), 2 × CPE210.
Mit Richtantennen an den Gebäuden statt Solarstationen wird es deutlich günstiger
(je Richtung ca. 25–45 €: ESP32 mit Antennenanschluss + 2,4-GHz-Richtantenne, *Schätzung*).
Wegen 1M-PHY am Tag ggf. 1–3 weitere Solarstationen (je ca. 60–120 €).

| Posten | Variante Dauerbetrieb | Variante Intervallbetrieb |
|---|---|---|
| **Je Stück** |  |  |
| Solarstation je Stück | ca. 100–⁠120 € (ESP32 + 30-W-Modul + Regler + LiFePO4 + Gehäuse) | ca. 60–⁠80 € (PowerFeather + kleines Panel + 18650 + Gehäuse) |
| **Anlage** |  |  |
| 3 Netzstationen an Gebäuden (S1, S7, S9; ESP32 + Netzteil + Gehäuse) | ca. 60–⁠90 € | ca. 60–⁠90 € |
| 2 × Outdoor-AP CPE210 | ca. 80–⁠90 € | ca. 80–⁠90 € |
| 5 Solarstationen (S2–S6) | ca. 500–⁠600 € | ca. 300–⁠400 € |
| **Summe ohne Tags** | **ca. 640–780 €** | **ca. 440–580 €** |
| **Zusätzlich je Pferd** |  |  |
| Tag je Pferd (Empfehlung: billiger Beacon oder Eigenbau) | ca. 5–⁠15 € | ca. 5–⁠15 € |

**Variante [„Gebäude + Zaunpfosten“](../06-stationen/README.md), Schätzung:**

| Posten | Preis ca. |
|---|---|
| **Einzelteile je Station** |  |
| Panel-Antenne 9 dBi / Rundstrahler 5 dBi + Adapterkabel | ca. 10–⁠25 € (*Schätzung*) |
| ESP32-S3 mit u.FL-Anschluss (z. B. TinyS3/FeatherS3) | 13–⁠15 € netto [26] |
| Netzteil, Gehäuse, Halterung je Station | ca. 15 € (*Schätzung*) |
| Yagi 2,4 GHz, ca. 14 dBi | ca. 30–⁠48 € [27][28] |
| **Stationen gesamt** |  |
| 1 × Solarstation am Koppelzaun (P1) | ca. 60–⁠120 € |
| 2 × Rundstrahl-Station (G2, G8) | ca. 70–⁠90 € |
| 3 × Panel-Station (G4, G6, G7) | ca. 120–⁠165 € |
| 3 × Yagi-Station (G1, G3, G5) | ca. 180–⁠240 € |
| **Summe ohne Tags** | **ca. 430–615 €** (keine Outdoor-APs nötig) |

Am meisten sparen lässt sich bei der Stromversorgung der Stationen. Ein
Praxistest mit 1–2 Stationen (ca. 50–150 €) klärt, ob der Intervallbetrieb reicht.

### Phase 1 für die ersten Versuche: ohne LAN-Kabel (Schätzung)

Annahme: die 7 Phase-1-Stationen ([Stationen](../06-stationen/README.md)) mit
Strom aus vorhandenen 230-V-Steckdosen an den Gebäuden und WLAN über
**4 Powerline-WLAN-APs** (AP-West, AP-Halle, AP-Hof-Nord, AP-Garage). Preise
inkl. Versand (Spalte „Gesamt ca.“ der Quellen), alles grob.

| Posten | Preis ca. |
|---|---|
| 3 × ESP32-C6-Board (HO, HN, GS) | ca. 25–⁠40 € (*Schätzung*) |
| 7 × Gehäuse IP65/IP66 mit Kabelverschraubung | ca. 50–⁠60 € [34] |
| 7 × USB-Netzteil 5 V | ca. 55–⁠95 € [50] |
| 3 × Yagi + 1 × Panel-Antenne mit Adapterkabel | ca. 115–⁠185 € [27][28] |
| 4 × Olimex ESP32-POE-ISO-EA (N1, N2, OF, ON), eine Bestellung | ca. 140 € [49] |
| 2 × Powerline-Set mit 2 WLAN-APs (= 4 APs, 2 Basen, eine davon Reserve) | ca. 165–⁠175 € [46] |
| **Summe ohne Tags** | **ca. 550–695 €** |

Gibt es am Hof schon WLAN, das HN und GS erreicht, fallen AP-Hof-Nord und
AP-Garage weg (dann reicht ein Set mit 2 APs, ca. 80–90 €). Für einen ersten
Versuch mit **einer** Koppel-Station und **einer** Hof-Station genügt ein Set
mit einem AP: zusammen ca. 150–200 €.

### Quellen zu den Preisen

Spalte „Preis“: wie bei der Recherche am 2026-12-20 gefunden, ohne Versand und Zoll.
Quellen 51–58 (AliExpress, Amazon): am 2026-12-21 aus Suchergebnissen übernommen,
die Shopseiten selbst ließen sich von hier nicht öffnen. Preise dort schwanken
stark (Aktionen, Neukundenrabatt) und gelten oft ohne Batterie: vor dem Kauf prüfen.
„–“ = auf der Seite kein Preis gefunden. Euro-Werte in Klammern umgerechnet mit
1 US$ ≈ 0,87 €, 1 £ ≈ 1,15 €, 1 AU$ ≈ 0,57 € (*Schätzung*, nicht tagesaktuell; `tools/preise_euro.py`). Die Nummern [n] verweisen aus den
Tabellen oben, aus der [Marktübersicht Tags](tags/README.md) und aus den
[Fertiggeräten](../06-stationen/fertiggeraete.md) hierher.

**Gesamtpreis inkl. Versand und Zoll** (Spalte „Gesamt ca.“, berechnet mit
[`tools/preise_gesamt.py`](../../../tools/preise_gesamt.py)) für **eine Bestellung**
der angegebenen Menge nach Deutschland. In Klammern steht die Herkunft des Händlers:
- **DE/EU:** Preis brutto + Versand (Schätzung 5 € DE, 8 € EU). Nettopreise + 19 % MwSt.
- **Nicht-EU (CN, US, UK, IN, AU):** seit 1.7.2026 **3 € Zoll je Warenart** bei
  Sendungen unter 150 € ([IHK](https://www.ihk.de/rhein-neckar/international/export-import/einfuhr/zoelle-fuer-kleinsendungen-aus-drittstaaten-seit-1-juli-2026--4882662),
  [EU-Kommission](https://commission.europa.eu/news-and-media/news/ensuring-fairness-and-safety-eur3-customs-duty-low-value-parcels-2026-06-29_de)),
  dazu **19 % Einfuhrumsatzsteuer** auf Ware + Versand + Zoll und ca. **6 €
  Bearbeitungsgebühr** des Paketdienstes (*Schätzung*). Versand (*Schätzung*):
  CN 8 €, UK 15 €, IN 15 €, US 20 €, AU 25 €.
- **Mehrere Stück in einer Sendung** verteilen Versand, Zoll und Gebühr. Beispiel:
  10 billige Tags aus China zu je 4 € kosten (40 + 8 + 3) × 1,19 + 6 ≈ **67 €**, also
  ca. **6,70 € je Tag** statt ca. 23 € bei Einzelbestellung.

| Nr. | Produkt | Preis | Gesamt ca. inkl. Versand/Zoll | Einheit / Bemerkung | Händler | Link |
| --- | --- | --- | --- | --- | --- | --- |
| **Tags** |  |  |  |  |  |  |
| 1 | Holyiot BLE-Beacon, wasserdicht, Long Range | 4–⁠8 US$ (≈ 3,40–⁠6,90 €) | 23–⁠27 € (CN) | je Stück, Alibaba-Staffelpreis | Alibaba (China) | [alibaba.com](https://www.alibaba.com/product-introduction/Holyiot-Location-Tracking-Waterproof-Long-Range_1600851889229.html) |
| 14 | Wasserdichter nRF52810-Beacon (BLE 5.0) mit Beschleunigungssensor | ab 4,28 US$ (≈ 3,70 €) | 23 € (CN) | je Stück, ab 2 Stück | bestsuppliers (China) | [bestsuppliers.com](https://bestsuppliers.com/products/tngquwwfuhbr/waterproof-iot-programmable-bluetooth-beacon-accelerometer-indooroutdoor-nrf52810-ble-50-beacon) |
| 51 | Holyiot NRF52810 Beacon Tag (iBeacon/Eddystone) | 3,52 US$ (≈ 3,00 €) | 23 € (CN) | je Stück, Aktionspreis (sonst 9,52 US$ (≈ 8,20 €)); Batterie und Schutzart laut Angebot prüfen | AliExpress (Holyiot) | [de.aliexpress.com](https://de.aliexpress.com/item/1005006640569689.html) |
| 16 | AblueTech nRF52 Silikon-Beacon (CR2477/CR2450, IP67) | 4,69 US$ (≈ 4,00 €) | 24 € (CN) | je Stück, ab 5 Stück | bestsuppliers (China) | [bestsuppliers.com](https://bestsuppliers.com/products/vrwuwsygotog/nrf52-silicon-ble-beacon-waterproof-message-push-bluetooth-beacon-tracker-5) |
| 52 | Holyiot NRF52810 Beacon Tag mit Beschleunigungssensor | 7,42 US$ (≈ 6,40 €) | 27 € (CN) | je Stück, Holyiot Official Store; Batterie prüfen | AliExpress (Holyiot) | [aliexpress.us](https://www.aliexpress.us/item/3256804044678438.html) |
| 54 | Feasycom FSC-BP108B (DA14531, IP67, Batterie wechselbar, bis 6 Jahre laut Hersteller) | 8,50 US$ (≈ 7,30 €) | 28 € (CN) | je Stück, FEASYCOM Official Store, über 1000 verkauft | AliExpress (Feasycom) | [aliexpress.com](https://www.aliexpress.com/item/1005008726520666.html) |
| 19 | MOKOSmart H2A (CR2477, nur IP65) | ca. 14 US$ (≈ 12 €) | 33 € (CN) | je Stück | ozrobotics | [ozrobotics.com](https://ozrobotics.com/shop/location-navigation-beacon/) |
| 22 | Confidex Viking Slim (BLE 5.1, NFC, CR2477, IP67) | 25,90 € | 34 € (EU) | je Stück, EU, ca. 3 Wochen Lieferzeit | shopnfc | [shopnfc.com](https://shopnfc.com/en/bluetooth-low-energy/498-confidex-viking-slim-bluetooth-low-energy-beacon-ip67.html) |
| 18 | MOKOSmart M2 Asset Beacon (nRF52811, CR2477, IP67) | ca. 15 US$ (≈ 13 €) | 35 € (CN) | je Stück, Versand aus China | ozrobotics | [ozrobotics.com](https://ozrobotics.com/shop/waterproof-asset-tracking-beacon/) |
| 17 | Holyiot 21011 (CR2032, nur ca. 180 Tage Laufzeit) | ca. 15–⁠20 € | 45–⁠51 € (IN) | je Stück, div. Händler | electropi (Indien) | [electropi.in](https://www.electropi.in/holyiot-21011-nrf52810-portable-iot-device-outdoor-ibeacon-tracking-without-ear) |
| 25 | RuuviTag Pro (CR2477T, IP67) | 49,90 € | 58 € (EU) | je Stück | Ruuvi, Galaxus | [ruuvi.com](https://ruuvi.com/ruuvitag-pro/) |
| 20 | KKM K5 (CR2477, IP67) | 23,32 £ (≈ 27 €) | 60 € (UK) | je Stück, nur Firmenkunden | BeaconZone (UK) | [beaconzone.co.uk](https://www.beaconzone.co.uk/K5Beacon) |
| 21 | Wellcore W908 (CR2477, wasserdicht) | 25,18 £ (≈ 29 €) | 62 € (UK) | je Stück, nur Firmenkunden | BeaconZone (UK) | [beaconzone.co.uk](https://www.beaconzone.co.uk/wellcore) |
| 56 | Blue Charm BC04P-MultiBeacon (Coded PHY, CR2477, IP67) | 58,93–⁠63,07 € | 64–⁠68 € (DE) | je Stück, Angebote verschiedener Verkäufer | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0BMY36FQ1) |
| 2 | Minew MBM01 Ultra-Long-Range | 51 US$ (≈ 44 €) | 86 € (US) | 2 Stück (ca. 25 US$ (≈ 22 €) je Stück) | Walmart (USA) | [walmart.com](https://www.walmart.com/c/kp/nrf52840-module) |
| 5 | Rodsum AC-BLE-T110G (nRF52840, Coded PHY) | 56 £ (≈ 64 €) | 104 € (UK) | je Stück, nur Firmenkunden | BeaconZone (UK) | [beaconzone.co.uk](https://www.beaconzone.co.uk/AC-BLE-T110G) |
| 4 | Blue Charm BC04P-MultiBeacon (Coded PHY, CR2477) | 114,99 US$ (≈ 100 €) | 152 € (US) | 3er-Pack (ca. 38 US$ (≈ 33 €) je Stück) | Newegg (USA) | [newegg.com](https://www.newegg.com/p/0Z2-06S3-00CV1) |
| 3 | Minew MBM01 (Herstellerseite, Datenblatt) | – | – | Herstellerangaben: bis 600 m, bis 10 Jahre | Minew | [minew.com](https://www.minew.com/product/mbm01-ultra-long-range-beacon/) |
| 23 | Minew E7 (IP67) | – | – |  | Galaxus (DE/CH) | [galaxus.de](https://www.galaxus.de/en/s1/product/minew-technologies-e7-no-sensor-location-beacon-ibeacon-and-eddystone-home-automation-22566524) |
| 24 | Lansitec B005 (2 × CR2477, IP68) | – | – |  | iot-shop.de | [iot-shop.de](https://iot-shop.de/en/shop/la-100-02395-lansitec-100-02395-b005-bluetooth-beacon-7148) |
| 53 | NRF52810 Beacon wasserdicht, Long Range, mit Batterie | – | – | Preis nicht lesbar; mit/ohne CR2477 wählbar laut Angebot | AliExpress | [aliexpress.us](https://www.aliexpress.us/item/3256806775136069.html) |
| 55 | Feasycom FSC-BP108B | – | – | Preis auf amazon.de nicht gefunden (Amazon Australien 42,25 AU$ (≈ 24 €)) | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0DXV4S68Z) |
| 57 | Blue Charm BC05-MultiBeacon (CR2477, IP67, Bewegungssensor) | – | – | Preis nicht gefunden | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0CLN34NHK) |
| 58 | Minew E9 Dear Beacon (IP67, 1000-mAh-Knopfzelle) | – | – | Preis nicht gefunden (chin. Händler ca. 12 US$ (≈ 10 €)) | Amazon.de | [amazon.de](https://www.amazon.de/dp/B08L81MNKY) |
| **Eigenbau-Tag** |  |  |  |  |  |  |
| 15 | Nordic nRF52840 BLE-Modul (MDBT50Q-1MV2) | 8,95 US$ (≈ 7,70 €) | 43 € (US) | je Stück | SparkFun (USA) | [sparkfun.com](https://www.sparkfun.com/products/21605) |
| **ESP32-Boards für Stationen** |  |  |  |  |  |  |
| 6 | ESP32-C3 SuperMini | 2,50–⁠5 € | 7,50–⁠10 € (DE) | je Stück | eBay (z. B. Brauer-Elektronik) | [ebay.de](https://www.ebay.de/itm/305643662394) |
| 26 | TinyS3 / FeatherS3 (ESP32-S3 mit u.FL) | 13–⁠15 € | 20–⁠23 € (DE) | je Stück, netto | EXP Tech | [exp-tech.de](https://exp-tech.de/en/products/tinys3-esp32-s3-with-u-fl) |
| 49 | Olimex ESP32-POE-ISO-EA (u.FL-Antennenanschluss) | 32,65 € | 41 € (EU) | je Stück, inkl. MwSt. | Tinytronics (NL) | [tinytronics.nl](https://www.tinytronics.nl/nl/development-boards/microcontroller-boards/met-wi-fi/olimex-esp32-poe-iso-ea) |
| 7 | ESP32-S3 PowerFeather | 30 US$ (≈ 26 €) | 64 € (US) | Board; passendes kleines Solarpanel 22 US$ (≈ 19 €) | CNX Software (Bericht) | [cnx-software.com](https://www.cnx-software.com/2024/04/19/esp32-s3-powerfeather-board-supports-up-to-18v-dc-for-solar-panel-input/) |
| **Fertiggeräte 230 V (siehe [Fertiggeräte](../06-stationen/fertiggeraete.md))** |  |  |  |  |  |  |
| 34 | Sonoff R2 Box, IP66, 152 × 100 × 48 mm | 6,90 € | 12 € (DE) | je Stück | BerryBase | [berrybase.de](https://www.berrybase.de/sonoff-r2-box-wasserdichtes-ip66-gehaeuse-aus-pc-v0-transparent-152-x-100-x-48-mm) |
| 33 | Shelly 1 Gen3 | ca. 10–⁠22 € | 15–⁠27 € (DE) | Spanne der Händler | Geizhals | [geizhals.de](https://geizhals.de/shelly-1-gen3-a3201743.html) |
| 36 | Olimex BOX-ESP32-POE-ISO (Kunststoff, ohne IP-Angabe) | 8,50 € | 16 € (EU) | je Stück | Olimex | [olimex.com](https://olimex.com/Products/IoT/ESP32/BOX-ESP32-POE-ISO) |
| 30 | Shelly Outdoor Plug S Gen3 | ab ca. 15,19 € | 20 € (DE) | günstigstes Angebot, meist 17–19 € | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/shelly-outdoor-plug-s-gen3-a3414365.html) |
| 32 | Shelly 1 Gen3 (230 V, BLE) | 18,45 € | 26 € (EU) | je Stück, Herstellershop | Shelly | [shelly.com](https://shelly.com/de/products/shelly-1-gen3) |
| 35 | Olimex ESP32-POE-ISO | 24,95 € | 33 € (EU) | je Stück, Herstellershop | Olimex | [olimex.com](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/) |
| 29 | Shelly Outdoor Plug S Gen3 (IP44, BLE-Gateway) | 30,82 € | 39 € (EU) | je Stück, Herstellershop | Shelly | [shelly.com](https://www.shelly.com/de/products/shelly-outdoor-plug-s-gen3) |
| 37 | GL.iNet GL-S10 BLE-Gateway (nur innen, PoE) | 59,90 € | 79 € (EU) | netto | GL.iNet EU-Shop | [store-eu.gl-inet.com](https://store-eu.gl-inet.com/products/gl-s10-bluetooth-iot-gateway) |
| 31 | Shelly Plug S Gen3 (ESPHome-Gerätedatenbank, Flash-Hinweise) | – | – | nur Info | ESPHome | [devices.esphome.io](https://devices.esphome.io/devices/Shelly-Plug-S-Gen3) |
| **Fertiggeräte Solar** |  |  |  |  |  |  |
| 41 | LILYGO T-Solar Kit (spritzwassergeschützt) | 25,34 US$ (≈ 22 €) | 45 € (CN) | ausverkauft | LILYGO | [lilygo.cc](https://lilygo.cc/products/t-solar-kit) |
| 43 | RAK WisMesh Unify Enclosure (IP65, Solar-Variante) | 29–⁠52 US$ (≈ 25–⁠45 €) | 49–⁠73 € (CN) | je nach Variante | RAKwireless | [store.rakwireless.com](https://store.rakwireless.com/products/wismesh-unify-enclosure) |
| 40 | Heltec Solar Kit für Dev-Boards | 42,94–⁠45,20 US$ (≈ 37–⁠39 €) | 63–⁠66 € (CN) | je Stück, Herstellershop | Heltec | [heltec.org](https://heltec.org/product-category/solar) |
| 42 | LILYGO T-Solar Kit | 61,55 € | 70 € (EU) | inkl. MwSt. | openelab (EU) | [openelab.io](https://openelab.io/products/lilygo-t-solar-kit-charging-expansion-board) |
| 38 | SN1 Solar Node (ESP32-C3, IP67, ESPHome) | 49,99 US$ (≈ 43 €) | 85 € (US) | je Stück, ohne Akkus, über Tindie | CNX Software (Bericht) | [cnx-software.com](https://www.cnx-software.com/2026/04/07/sn1-solar-node-an-esp32-c3-based-board-with-ip67-enclosure-solar-charging-esphome-firmware/) |
| 44 | DFRobot Outdoor Solar Power Kit 10 W (KIT0210) | 74,65 AU$ (≈ 43 €) | 90 € (AU) | inkl. GST | Core Electronics (AU) | [core-electronics.com.au](https://core-electronics.com.au/catalog/product/view/sku/KIT0210) |
| 39 | Heltec Solar Kit 868 MHz (5-W-Panel, ohne Board/Akkus) | 108,90 € | 117 € (EU) | je Stück | openelab (EU) | [openelab.io](https://openelab.io/de/products/heltec-waterproof-solar-kit-outdoor-meshtastic-meshcore-2-4g-lora) |
| **Antennen** |  |  |  |  |  |  |
| 27 | Yagi-Richtantenne 2,4 GHz, 10 Elemente, 14,5 dBi | ca. 30–⁠48 € | 35–⁠53 € (DE) | Spanne zusammen mit [28] | eBay | [ebay.de](https://www.ebay.de/itm/134424961399) |
| 28 | LPRS YAGI-14-2.4G | ca. 30–⁠48 € | 35–⁠53 € (DE) | Spanne zusammen mit [27] | RS Online (DE) | [de.rs-online.com](https://de.rs-online.com/web/p/wifi-antennen/7839634) |
| **Strom: Netzteil, Solar, Akku** |  |  |  |  |  |  |
| 50 | Raspberry Pi 15W USB-C Netzteil (Markennetzteil 5 V) | 7,50–⁠12,99 € | 12–⁠18 € (DE) | je Stück, Preisvergleich | Geizhals | [geizhals.de](https://geizhals.de/2081988) |
| 8 | Solarmodul 12 V 30 W monokristallin | 23–⁠116 € | 28–⁠121 € (DE) | Spanne zusammen mit [9], günstiger Einzelhandel | aceflex | [aceflex.de](https://www.aceflex.de/produkt/solarmodul-12v-30watt-monokristallin/) |
| 9 | Seeit Solarmodul 30 W | 23–⁠116 € | 31–⁠124 € (EU) | Spanne zusammen mit [8], Markenware | RS Online (AT) | [at.rs-online.com](https://at.rs-online.com/web/p/solarpanels/2864039) |
| 11 | Q-Batteries LiFePO4 12,8 V 12 Ah | ca. 35–⁠56 € | 40–⁠61 € (DE) | Spanne zusammen mit [12] | eBay | [ebay.de](https://www.ebay.de/itm/306398716624) |
| 12 | Anvolan LiFePO4 12 V 7/10/20 Ah | ca. 35–⁠56 € | 40–⁠61 € (DE) | Spanne zusammen mit [11] | eBay (Anvolan-Shop) | [ebay.de](https://www.ebay.de/str/anvolanbrandstore/Computer-Tablets-Netzwerk/_i.html) |
| 10 | Sunset Solarmodul-Set PV30 (mit Laderegler) | 245 € | 250 € (DE) | Set | Bauhaus | [bauhaus.info](https://www.bauhaus.info/solarstrom-photovoltaik/sunset-solarmodul-set-pv10/p/21890707) |
| **Netzwerk (Powerline, Outdoor-AP)** |  |  |  |  |  |  |
| 48 | TP-Link TL-PA4010 KIT (Powerline nur LAN, 2 Adapter) | ab 36,21 € | 41 € (DE) | Set, für LAN statt WLAN an der Station | guenstiger.de | [guenstiger.de](https://www.guenstiger.de/Produkt/TP_Link/TL_PA4010KIT.html) |
| 13 | TP-Link Pharos CPE210 (Outdoor-AP 2,4 GHz, 9 dBi, PoE) | ca. 39–⁠45 € | 44–⁠50 € (DE) | je Stück, Preisvergleich | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/tp-link-pharos-cpe210-a1189570.html) |
| 45 | TP-Link TL-WPA4220 KIT (Powerline-Set: Basis am Router + 1 WLAN-AP 2,4 GHz) | 49,99–⁠69,95 € | 55–⁠75 € (DE) | Set, Preisvergleich; Modell von 2013 | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/tp-link-av500-powerline-extender-starter-kit-tl-wpa4220kit-a952791.html) |
| 46 | TP-Link TL-WPA4220T KIT (Basis + 2 WLAN-APs) | ab 79,99 € | 85 € (DE) | Set, Preisvergleich | testberichte.de | [testberichte.de](https://www.testberichte.de/elektronik/tp-link-tl-wpa4220t-kit-netzwerk-adapter.html) |
| 47 | devolo Magic 1 WiFi mini Starter Kit (Basis + 1 WLAN-AP) | ab 96,90 € | 102 € (DE) | Set, Preisvergleich | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/devolo-magic-1-wifi-mini-starter-kit-8561-8568-a2154711.html) |

Bei [8]/[9] und [11]/[12] wurde nur die gemeinsame Preisspanne notiert, nicht
der Einzelpreis je Händler.
