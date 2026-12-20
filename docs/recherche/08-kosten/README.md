# Preise und Kosten

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


> ⚠️ **RECHERCHE / RICHTWERTE:** Die Preise stammen von Shop- und Newsseiten, die
> bei der Recherche am 2026-12-20 gefunden wurden. Manche Angebote sind älter.
> Preise schwanken, Versand und Zoll sind meist nicht enthalten. Mit *Schätzung*
> markierte Werte habe ich ohne konkrete Fundstelle angesetzt.

### Komponenten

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
| Luftbild, Flurstücke, Relief (Bayern OpenData) | 0 € | CC BY 4.0 | [Geodaten](../05-gelaende/geodaten.md) |

### Grobe Gesamtkosten (Schätzung)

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

**Variante [„Gebäude + Zaunpfosten“](../06-stationen/README.md), Schätzung:**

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

### Quellen zu den Preisen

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
