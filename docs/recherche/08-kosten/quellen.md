# Preisquellen

> ⚠️ **STATUS: RECHERCHE** – Preise wie bei der Recherche gefunden, nicht tagesaktuell.
> Zurück zur [Kostenübersicht](README.md).

## So wird gerechnet
Spalte „Preis“: wie bei der Recherche am 2026-12-20 gefunden, ohne Versand und Zoll.
Quellen 51–58 (AliExpress, Amazon): am 2026-12-21 aus Suchergebnissen übernommen,
die Shopseiten selbst ließen sich von hier nicht öffnen. Preise dort schwanken
stark (Aktionen, Neukundenrabatt) und gelten oft ohne Batterie: vor dem Kauf prüfen.
**Nachprüfung 2026-12-21:** alle Quellen erneut gesucht. Die Shopseiten ließen sich von
hier nicht öffnen, die Preise stammen aus Suchergebnissen (Erfassungsdatum der
Suchmaschine unbekannt). Neu am 2026-12-28 für den Produktivbetrieb: [65]–[72]; für den Testaufbau: DX-CP27 [73]–[75] (Home Assistant, USV, PoE-Switch, LAN-Kabel, Leerrohr, Überspannungsschutz). Geändert: [8], [9], [11], [12], [24], [26], [27], [28],
[32], [33], [45], [50], [59], [62], neu [64]; ausverkauft: [5], [21], [24].
„–“ = auf der Seite kein Preis gefunden. Euro-Werte in Klammern umgerechnet mit
1 US$ ≈ 0,87 €, 1 £ ≈ 1,15 €, 1 AU$ ≈ 0,57 € (*Schätzung*, nicht tagesaktuell; `tools/preise_euro.py`). Die Nummern [n] in allen Kosten-Seiten verweisen hierher.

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

Sortierung: je Kategorie nach dem Gesamtpreis inkl. Versand und Zoll
([`tools/kosten_tabellen.py`](../../../tools/kosten_tabellen.py)), Zeilen ohne Preis am Ende.

## Alle Quellen

| Nr. | Produkt | Preis | Gesamt ca. inkl. Versand/Zoll | Einheit / Bemerkung | Händler | Link |
| --- | --- | --- | --- | --- | --- | --- |
| **Tags** |  |  |  |  |  |  |
| 24 | Lansitec B005 (2 × CR2477, IP68) | 14,16 € | 19 € (DE) | je Stück, inkl. MwSt.; am 2026-12-21 nicht bestellbar | iot-shop.de | [iot-shop.de](https://iot-shop.de/en/shop/la-100-02395-lansitec-100-02395-b005-bluetooth-beacon-7148) |
| 73 | DX-SMART DX-CP27 (DA14531, CR2032, IP67, iBeacon/Eddystone) | 2,35–⁠2,51 US$ (≈ 2,00–⁠2,10 €) | 21 € (CN) | je Stück, zwei Händler (Streichpreis 18,70 US$ (≈ 16 €)) | AliExpress | [aliexpress.com](https://www.aliexpress.com/item/1005009840248231.html) |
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
| 21 | Wellcore W908 (CR2477, wasserdicht) | 25,18 £ (≈ 29 €) | 62 € (UK) | je Stück, nur Firmenkunden; am 2026-12-21 ausverkauft | BeaconZone (UK) | [beaconzone.co.uk](https://www.beaconzone.co.uk/wellcore) |
| 56 | Blue Charm BC04P-MultiBeacon (Coded PHY, CR2477, IP67) | 58,93–⁠63,07 € | 64–⁠68 € (DE) | je Stück, Angebote verschiedener Verkäufer | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0BMY36FQ1) |
| 2 | Minew MBM01 Ultra-Long-Range | 51 US$ (≈ 44 €) | 86 € (US) | 2 Stück (ca. 25 US$ (≈ 22 €) je Stück); am 2026-12-21 dort nicht mehr gefunden (BeaconZone UK: 56,70 £ (≈ 65 €) je Stück) | Walmart (USA) | [walmart.com](https://www.walmart.com/c/kp/nrf52840-module) |
| 5 | Rodsum AC-BLE-T110G (nRF52840, Coded PHY) | 56 £ (≈ 64 €) | 104 € (UK) | je Stück, nur Firmenkunden; am 2026-12-21 ausverkauft | BeaconZone (UK) | [beaconzone.co.uk](https://www.beaconzone.co.uk/AC-BLE-T110G) |
| 4 | Blue Charm BC04P-MultiBeacon (Coded PHY, CR2477) | 114,99 US$ (≈ 100 €) | 152 € (US) | 3er-Pack (ca. 38 US$ (≈ 33 €) je Stück) | Newegg (USA) | [newegg.com](https://www.newegg.com/p/0Z2-06S3-00CV1) |
| 3 | Minew MBM01 (Herstellerseite, Datenblatt) | – | – | Herstellerangaben: bis 600 m, bis 10 Jahre | Minew | [minew.com](https://www.minew.com/product/mbm01-ultra-long-range-beacon/) |
| 23 | Minew E7 (IP67) | – | – |  | Galaxus (DE/CH) | [galaxus.de](https://www.galaxus.de/en/s1/product/minew-technologies-e7-no-sensor-location-beacon-ibeacon-and-eddystone-home-automation-22566524) |
| 53 | NRF52810 Beacon wasserdicht, Long Range, mit Batterie | – | – | Preis nicht lesbar; mit/ohne CR2477 wählbar laut Angebot | AliExpress | [aliexpress.us](https://www.aliexpress.us/item/3256806775136069.html) |
| 55 | Feasycom FSC-BP108B | – | – | Preis auf amazon.de nicht gefunden (Amazon Australien 42,25 AU$ (≈ 24 €)) | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0DXV4S68Z) |
| 57 | Blue Charm BC05-MultiBeacon (CR2477, IP67, Bewegungssensor) | – | – | Preis nicht gefunden | Amazon.de | [amazon.de](https://www.amazon.de/dp/B0CLN34NHK) |
| 58 | Minew E9 Dear Beacon (IP67, 1000-mAh-Knopfzelle) | – | – | Preis nicht gefunden (chin. Händler ca. 12 US$ (≈ 10 €)) | Amazon.de | [amazon.de](https://www.amazon.de/dp/B08L81MNKY) |
| 74 | DX-CP27 Datenblatt V1.1 (Hersteller Shenzhen DX-Smart) | – | – | nur Info: CR2032 ca. 210 mAh, ca. 1 Jahr bei 500 ms, Intervall 100–1500 ms, −19,5 bis +2,5 dBm, IP67 | DX-Smart | [szdx-smart.com](http://en.szdx-smart.com/static/upload/2024/09/27/202409278359.pdf) |
| 75 | PDDAXLQUE DX-CP27, 3er-Pack | – | – | Preis nicht gefunden; nur amazon.com, auf amazon.de nicht gefunden | Amazon.com | [amazon.com](https://www.amazon.com/PDDAXLQUE-DX-CP27-Management-Positioning-Waterproof/dp/B0DMN89YKN) |
| **Eigenbau-Tag** |  |  |  |  |  |  |
| 15 | Nordic nRF52840 BLE-Modul (MDBT50Q-1MV2) | 8,95 US$ (≈ 7,70 €) | 43 € (US) | je Stück | SparkFun (USA) | [sparkfun.com](https://www.sparkfun.com/products/21605) |
| **ESP32-Boards für Stationen** |  |  |  |  |  |  |
| 6 | ESP32-C3 SuperMini | 2,50–⁠5 € | 7,50–⁠10 € (DE) | je Stück | eBay (z. B. Brauer-Elektronik) | [ebay.de](https://www.ebay.de/itm/305643662394) |
| 60 | Waveshare ESP32-C6 Mini (mit Stiftleisten, Platinenantenne) | 8,90 € | 14 € (DE) | je Stück | BerryBase | [berrybase.de](https://www.berrybase.de/en/waveshare-esp32-c6-mini-risc-v-32-bit-single-core-160mhz-wifi-6-bt5-zigbee-3-thread-with-header) |
| 59 | Espressif ESP32-C6-DevKitC-1-N8 (Platinenantenne) | 7,53 € | 14 € (DE) | je Stück, vermutlich netto (Mouser-Katalogpreise ohne MwSt.), Versand ab ca. 50 € frei | Mouser (DE) | [mouser.de](https://www.mouser.de/en/c/embedded-solutions/engineering-tools/rf-wireless-development-tools/?q=esp32) |
| 61 | ESP32-C6 SuperMini (mit Stiftleisten, Platinenantenne) | 6,75 € | 15 € (EU) | je Stück, inkl. MwSt. | Tinytronics (NL) | [tinytronics.nl](https://www.tinytronics.nl/en/development-boards/microcontroller-boards/with-wi-fi/esp32-c6-supermini-development-board-with-soldered-headers) |
| 64 | Seeed XIAO ESP32C6 (Keramikantenne + u.FL) | 8,25 € | 16 € (EU) | je Stück, inkl. MwSt. | Tinytronics (NL) | [tinytronics.nl](https://www.tinytronics.nl/en/development-boards/microcontroller-boards/with-wi-fi/seeed-studio-xiao-esp32-c6) |
| 26 | TinyS3 / FeatherS3 (ESP32-S3 mit u.FL) | 13,22 € | 21 € (DE) | je Stück, netto; Restbestand, sonst ausgelaufen (Nachfolger TinyS3[D]) | EXP Tech | [exp-tech.de](https://exp-tech.de/en/products/tinys3-esp32-s3-with-u-fl) |
| 62 | Seeed XIAO ESP32C6 (Keramikantenne + u.FL, per GPIO umschaltbar) | 5,20 US$ (≈ 4,50 €) | 24 € (CN) | je Stück, ohne MwSt., Herstellershop | Seeed Studio (CN) | [seeedstudio.com](https://www.seeedstudio.com/Seeed-Studio-XIAO-ESP32C6-p-5884.html) |
| 63 | ESP32-DevKitC mit WROOM-32U (u.FL, ohne Antenne) | 3,98 € | 24 € (CN) | je Stück, eBay-Händler, Versand vermutlich aus China | eBay | [ebay.de](https://www.ebay.de/itm/164309377584) |
| 49 | Olimex ESP32-POE-ISO-EA (u.FL-Antennenanschluss) | 32,65 € | 41 € (EU) | je Stück, inkl. MwSt. | Tinytronics (NL) | [tinytronics.nl](https://www.tinytronics.nl/nl/development-boards/microcontroller-boards/met-wi-fi/olimex-esp32-poe-iso-ea) |
| 7 | ESP32-S3 PowerFeather | 30 US$ (≈ 26 €) | 64 € (US) | Board; passendes kleines Solarpanel 22 US$ (≈ 19 €) | CNX Software (Bericht) | [cnx-software.com](https://www.cnx-software.com/2024/04/19/esp32-s3-powerfeather-board-supports-up-to-18v-dc-for-solar-panel-input/) |
| **Fertiggeräte 230 V (siehe [Fertiggeräte](esp-boards/fertiggeraete.md))** |  |  |  |  |  |  |
| 34 | Sonoff R2 Box, IP66, 152 × 100 × 48 mm | 6,90 € | 12 € (DE) | je Stück | BerryBase | [berrybase.de](https://www.berrybase.de/sonoff-r2-box-wasserdichtes-ip66-gehaeuse-aus-pc-v0-transparent-152-x-100-x-48-mm) |
| 33 | Shelly 1 Gen3 | ab 10,21 € | 15 € (DE) | günstigstes Angebot, weitere 18,90–21,99 € | Geizhals | [geizhals.de](https://geizhals.de/shelly-1-gen3-a3201743.html) |
| 36 | Olimex BOX-ESP32-POE-ISO (Kunststoff, ohne IP-Angabe) | 8,50 € | 16 € (EU) | je Stück | Olimex | [olimex.com](https://olimex.com/Products/IoT/ESP32/BOX-ESP32-POE-ISO) |
| 30 | Shelly Outdoor Plug S Gen3 | ab ca. 15,19 € | 20 € (DE) | günstigstes Angebot, meist 17–19 € | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/shelly-outdoor-plug-s-gen3-a3414365.html) |
| 32 | Shelly 1 Gen3 (230 V, BLE) | 13,99 € | 22 € (EU) | je Stück, Herstellershop | Shelly | [shelly.com](https://shelly.com/de/products/shelly-1-gen3) |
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
| 27 | Yagi-Richtantenne 2,4 GHz, 10 Elemente, 14,5 dBi | 29,90 € | 35 € (DE) | je Stück, Preisvorschlag möglich | eBay | [ebay.de](https://www.ebay.de/itm/134424961399) |
| 28 | LPRS YAGI-14-2.4G | 47,61 € | 53 € (DE) | je Stück, inkl. MwSt. (40,01 € netto), Mengenrabatt ab 3 Stück | RS Online (DE) | [de.rs-online.com](https://de.rs-online.com/web/p/wifi-antennen/7839634) |
| **Strom: Netzteil, Solar, Akku** |  |  |  |  |  |  |
| 50 | Raspberry Pi 15W USB-C Netzteil (Markennetzteil 5 V) | 7,50–⁠8,95 € | 12–⁠14 € (DE) | je Stück, Preisvergleich bzw. iFixit | Geizhals | [geizhals.de](https://geizhals.de/2081988) |
| 8 | Solarmodul 12 V 30 W monokristallin | 22,90 € | 28 € (DE) | je Stück, günstiger Einzelhandel | aceflex | [aceflex.de](https://www.aceflex.de/produkt/solarmodul-12v-30watt-monokristallin/) |
| 12 | Anvolan LiFePO4 12 V 7/10/20 Ah | ab 25,99 € | 31 € (DE) | je Stück, 10-Ah-Variante; Preis der Variante im Angebot nicht sicher zugeordnet | eBay (Anvolan-Shop) | [ebay.de](https://www.ebay.de/itm/388013231013) |
| 11 | Q-Batteries LiFePO4 12,8 V 12 Ah | 56,10 € | 61 € (DE) | je Stück | eBay | [ebay.de](https://www.ebay.de/itm/306398716624) |
| 9 | Seeit Solarmodul 30 W | 110,58 € | 119 € (EU) | je Stück, inkl. MwSt. (89,90 € netto), Markenware | RS Online (IE) | [ie.rs-online.com](https://ie.rs-online.com/web/p/solar-panels/2864039) |
| 10 | Sunset Solarmodul-Set PV30 (mit Laderegler) | 245 € | 250 € (DE) | Set | Bauhaus | [bauhaus.info](https://www.bauhaus.info/solarstrom-photovoltaik/sunset-solarmodul-set-pv10/p/21890707) |
| **Netzwerk (Powerline, Outdoor-AP, LAN/PoE)** |  |  |  |  |  |  |
| 71 | Ubiquiti ETH-SP-G2 (Überspannungsschutz LAN/PoE, außen) | 12,39 € | 17 € (DE) | je Stück, Aktionspreis (sonst 14,88 €) | Alternate | [alternate.de](https://www.alternate.de/Ubiquiti/Ethernet-Surge-Protector-Gen-2-Überspannungsschutz/html/product/1417963) |
| 48 | TP-Link TL-PA4010 KIT (Powerline nur LAN, 2 Adapter) | ab 36,21 € | 41 € (DE) | Set, für LAN statt WLAN an der Station | guenstiger.de | [guenstiger.de](https://www.guenstiger.de/Produkt/TP_Link/TL_PA4010KIT.html) |
| 13 | TP-Link Pharos CPE210 (Outdoor-AP 2,4 GHz, 9 dBi, PoE) | ca. 39–⁠45 € | 44–⁠50 € (DE) | je Stück, Preisvergleich | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/tp-link-pharos-cpe210-a1189570.html) |
| 68 | TP-Link TL-SG1008P (8 Ports, davon 4 PoE+, 55 W) | 38,77–⁠45,90 € | 44–⁠51 € (DE) | je Stück, Preisvergleich; Produktivbetrieb mit LAN | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/tp-link-tl-sg1000-desktop-gigabit-switch-tl-sg1008p-a903717.html) |
| 45 | TP-Link TL-WPA4220 KIT (Powerline-Set: Basis am Router + 1 WLAN-AP 2,4 GHz) | 65,04–⁠68,99 € | 70–⁠74 € (DE) | Set; Modell von 2013 | eBay / Kaufland | [ebay.de](https://www.ebay.de/p/14068541790) |
| 70 | Fränkische Kabuflex R plus 50 (Kabelschutzrohr Erdverlegung, 450 N), 50 m | 69,99 € | 75 € (DE) | Rolle mit Einzugsschnur; nur bei Erdverlegung | Büromarkt AG | [bueromarkt-ag.de](https://www.bueromarkt-ag.de/leerrohr,m-laenge:50_m.html) |
| 46 | TP-Link TL-WPA4220T KIT (Basis + 2 WLAN-APs) | ab 79,99 € | 85 € (DE) | Set, Preisvergleich | testberichte.de | [testberichte.de](https://www.testberichte.de/elektronik/tp-link-tl-wpa4220t-kit-netzwerk-adapter.html) |
| 69 | Cat7-Verlegekabel S/FTP outdoor, 100 m | 89,90 € | 95 € (DE) | Rolle, Kupfer; andere Angebote ca. 68–128 € | eBay (hb-digital) | [ebay.de](https://www.ebay.de/p/6045977854) |
| 47 | devolo Magic 1 WiFi mini Starter Kit (Basis + 1 WLAN-AP) | ab 96,90 € | 102 € (DE) | Set, Preisvergleich | heise Preisvergleich | [preisvergleich.heise.de](https://preisvergleich.heise.de/devolo-magic-1-wifi-mini-starter-kit-8561-8568-a2154711.html) |
| **Home Assistant und Absicherung** |  |  |  |  |  |  |
| 72 | APC Back-UPS BX750MI-GR (USV 750 VA, Schuko) | ab 84,89 € | 90 € (DE) | je Stück, Preisvergleich, bis ca. 154 € | guenstiger.de | [guenstiger.de](https://www.guenstiger.de/Produkt/APC/Back_UPS_BX_750VA_BX750MI_GR.html) |
| 66 | Raspberry Pi 5, 8 GB (nur Platine) | 85,00 € | 93 € (EU) | je Stück; dazu Netzteil, Gehäuse, SSD/SD-Karte | Olimex | [olimex.com](https://olimex.com/Products/RaspberryPi/RPi5-8GB) |
| 65 | Home Assistant Green | 179,90 € | 185 € (DE) | je Stück, Herstellerpreis 179 €; zweimal verteuert (Start 2023: 99 US$ (≈ 86 €)) | Shelly-Shop | [shelly.com](https://www.shelly.com/de/products/home-assistant-green) |
| 67 | Mini-PC Intel N100, 16 GB RAM, 512 GB SSD (AWOW AK10) | 254,15 € | 259 € (DE) | Angebot vom 2026-12-10 (UVP 299 €); andere N100-Mini-PCs ca. 340–455 € | Amazon.de (Bericht PC-Welt) | [pcwelt.de](https://www.pcwelt.de/article/3309749/mini-pc-awow-ak10-amazon-angebot-deal-rabatt.html) |
