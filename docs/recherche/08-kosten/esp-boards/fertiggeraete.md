# Fertige ESP32-Stationen mit Gehäuse und Stromversorgung

Zurück zur [Kostenübersicht](../README.md) · einzelne Boards: [ESP-Boards](README.md)

> ⚠️ **STATUS: RECHERCHE** – nichts gekauft oder getestet. Preise wie am
> 2026-12-21 bei der Websuche gefunden, ohne Versand. Sie stammen teils aus
> Suchergebnissen und Berichten, nicht aus einer Live-Abfrage der Shops. Vor dem
> Kauf auf der Bestellseite prüfen. Euro-Werte in Klammern sind grob umgerechnet
> (1 US$ ≈ 0,87 €, 1 £ ≈ 1,15 €, 1 AU$ ≈ 0,57 €, Schätzung). Die Nummern [n] verweisen auf die
> [Preisquellen](../quellen.md).

Gesucht sind Geräte, die man **ohne Basteln** als BLE-Empfangsstation aufhängen kann:
ESP32 (oder vergleichbar) mit Gehäuse für draußen und eigener Stromversorgung.

**Wichtigste Einschränkung:** Fast alle Fertiggeräte haben nur eine **eingebaute
Leiterplattenantenne**. Die Stationen N1, N2, OF und ON aus [Phase 1](../../06-stationen/README.md#phase-1-nur-gebäude)
brauchen aber eine **externe Yagi- oder Panel-Antenne** für die großen Entfernungen.
Fertiggeräte passen daher für die **Hof-Stationen HO, HN und GS** (Futterstationen,
Liegebereich Garage) und andere kurze Entfernungen. Die einzige Fertiglösung mit
Antennenanschluss in dieser Liste ist das Olimex ESP32-POE-ISO-**EA**.

## 1. Netzbetrieb 230 V

| Gerät | Chip / Firmware | Gehäuse | Strom | Antenne | Preis ca. | Bestellen |
|---|---|---|---|---|---|---|
| **Olimex ESP32-POE-ISO(-EA)** + Olimex-Box | ESP32, **ESPHome direkt** (in der ESPHome-Projektliste als Bluetooth-Proxy) | Kunststoffbox 8,50 € [36], **ohne IP-Angabe** → für draußen in eine IP65-Dose setzen | PoE (Injektor oder PoE-Switch an 230 V), LAN-Kabel bis zur Station | **EA-Variante: externer Antennenanschluss** | Board 24,95 € [35] + Box 8,50 € [36] | [olimex.com Board](https://www.olimex.com/Products/IoT/ESP32/ESP32-POE-ISO/), [olimex.com Box](https://olimex.com/Products/IoT/ESP32/BOX-ESP32-POE-ISO) |
| **Shelly 1 Gen3** + **Sonoff R2 Box IP66** | vermutlich ESP32-C3-Ableger (für 1 Mini Gen3 und 1PM Gen3 bestätigt), Shelly-Firmware; ESPHome nur mit Löten | IP66-Box 152 × 100 × 48 mm (6,90 €) [34] | 230 V direkt am Gerät (Elektrofachkraft!) | intern | 18,45 € beim Hersteller [32], im Preisvergleich ca. 10–⁠22 € [33]; mit Box ca. 17–⁠29 € | [shelly.com](https://shelly.com/de/products/shelly-1-gen3), [geizhals.de](https://geizhals.de/shelly-1-gen3-a3201743.html), [Box bei berrybase.de](https://www.berrybase.de/sonoff-r2-box-wasserdichtes-ip66-gehaeuse-aus-pc-v0-transparent-152-x-100-x-48-mm) |
| **Shelly Outdoor Plug S Gen3** (Zwischenstecker) | vermutlich ESP32-C3-Ableger (für den Innen-Plug S Gen3 in der ESPHome-Datenbank bestätigt [31]), Shelly-Firmware mit BLE-Gateway; ESPHome nur nach Öffnen und Löten | **IP44** (Spritzwasser) | 230 V über Außensteckdose | intern | 30,82 € beim Hersteller [29], im Preisvergleich ab ca. 15–⁠19 € [30] | [shelly.com](https://www.shelly.com/de/products/shelly-outdoor-plug-s-gen3), [heise Preisvergleich](https://preisvergleich.heise.de/shelly-outdoor-plug-s-gen3-a3414365.html) |
| GL.iNet GL-S10 BLE-Gateway | eigene Firmware | Kunststoff, **nur innen** | PoE oder USB | intern | 59,90 € netto [37] | [store-eu.gl-inet.com](https://store-eu.gl-inet.com/products/gl-s10-bluetooth-iot-gateway) |

Nicht geeignet: **Shelly Plus Uni** (nur 8–24 V AC / 9–28 V DC, kein Gehäuse),
**Minew MG6** (laut Hersteller nur für innen, ca. 101 € netto), **April Brother
BLE Gateway V4** (nRF52, kein IP-Schutz, ca. 79 £ (≈ 91 €) netto).

**Hinweise:**
- **Shelly ohne Umflashen:** Die Shelly-Firmware kann BLE-Pakete weiterleiten
  (BLE-Gateway). In einem Forum heißt es aber, ein Shelly sei kein vollwertiger
  Bluetooth-Proxy. Für die Ortung reicht passives Mithören der Tags mit RSSI.
  Ob das mit fremden Beacons klappt, muss ein Test zeigen.
- **Shelly mit ESPHome:** Dazu muss man das Gerät öffnen und über UART flashen.
  Beim Outdoor Plug kann danach die Dichtung (IP44) leiden. Ein Forumsbericht
  nennt Bootschleifen mit aktivem Bluetooth-Proxy. Empfohlen wird das
  Framework esp-idf statt Arduino. Der ESP32-C3 hat nur einen Kern, daher ist
  WLAN und BLE gleichzeitig knapp.
- **230 V selbst anschließen** (Shelly 1 in der IP66-Box) darf nur eine
  Elektrofachkraft. Einfacher ist der Outdoor-Zwischenstecker an einer
  vorhandenen Außensteckdose.
- **Ethernet statt WLAN** (Olimex mit PoE) entlastet das Funkmodul. ESPHome
  empfiehlt das für Bluetooth-Proxys ausdrücklich. Für die ersten Versuche ist
  LAN-Kabel aber zu aufwendig: dann WLAN über Powerline-WLAN-APs nahe der
  Station ([Stationen](../../06-stationen/README.md#netzwerk-für-die-ersten-versuche-powerline-wlan-statt-lan-kabel)).
- **Kondenswasser:** Ein Netzteil in einer dicht geschlossenen Dose kann zu
  Kondensat führen. Besser ist eine Dose mit Druckausgleichselement.

**Empfehlung Phase 1:**
- HO, HN, GS (Hof, Futterstationen/Liegebereich Garage): ESP32-C6 mit Platinenantenne und
  USB-Netzteil (ESPHome-Konfiguration in [ha/](../../../../ha/README.md)) oder ein Shelly
  mit eingebauter Antenne.
- N1, N2, OF, ON (Yagi/Panel): Olimex ESP32-POE-ISO-EA [49] in einer
  IP65-Dose. Erste Versuche: USB-Netzteil [50] und WLAN über einen
  Powerline-WLAN-AP [45][46]; später LAN/PoE ohne neue Hardware. Alternativ ein
  ESP32-S3 mit u.FL ([ESP-Boards](README.md)).

## 2. Solarbetrieb (mit Panel und Akku)

| Gerät | Chip / Firmware | Gehäuse | Panel / Akku | Antenne | Preis ca. | Bestellen |
|---|---|---|---|---|---|---|
| LILYGO T-Solar Kit | für LILYGO-Boards (z. B. T-Beam) | **nur spritzwassergeschützt** | Panel + Laderegler, ohne Akku | – | 25,34 US$ (≈ 22 €) beim Hersteller (ausverkauft) [41], 61,55 € in der EU [42] | [lilygo.cc](https://lilygo.cc/products/t-solar-kit), [openelab.io](https://openelab.io/products/lilygo-t-solar-kit-charging-expansion-board) |
| RAK WisMesh Unify Enclosure (Solar-Variante) | nur Gehäuse, ESP32 selbst einbauen | **IP65** | Solarpanel im Gehäuse, Akku/Laderegler selbst | Varianten mit eingebauten Antennen | 29–⁠52 US$ (≈ 25–⁠45 €) je nach Variante [43] | [store.rakwireless.com](https://store.rakwireless.com/products/wismesh-unify-enclosure) |
| **Heltec Solar Kit für Dev-Boards** | für Heltec V3/V4 (ESP32-S3 + LoRa), T114, Wireless Tracker; Board **nicht** dabei | wasserdicht (Händler nennt IP67) | **5-W-Panel**, Halter für 1–4 × 18650 (ohne Akkus) | Anschlüsse für LoRa + 2,4 GHz | 42,94–⁠45,20 US$ (≈ 37–⁠39 €) beim Hersteller [40], 108,90 € in der EU (868 MHz) [39] | [heltec.org](https://heltec.org/product-category/solar), [openelab.io](https://openelab.io/de/products/heltec-waterproof-solar-kit-outdoor-meshtastic-meshcore-2-4g-lora) |
| **SN1 Solar Node** (Granz Scientific) | ESP32-C3, **ESPHome vorinstalliert** | **IP67** | kleines Panel im Deckel, 1–2 × 18650 (Akkus **nicht** dabei, nur Button-Top) | intern | **49,99 US$ (≈ 43 €)** (Tindie) [38] | über Tindie, siehe [Bericht mit Link](https://www.cnx-software.com/2026/04/07/sn1-solar-node-an-esp32-c3-based-board-with-ip67-enclosure-solar-charging-esphome-firmware/) |
| DFRobot Outdoor Solar Power Kit | nur Stromversorgung, kein ESP32 | wasserdichtes Gehäuse | **10-W-Panel**, 18650-Halter, 5-V- und 12-V-Ausgang | – | 74,65 AU$ (≈ 43 €) [44] | [core-electronics.com.au](https://core-electronics.com.au/catalog/product/view/sku/KIT0210) |

**Hinweise:**
- **Panelgröße im Winter:** Das Panel im Deckel des SN1 ist klein. Es reicht
  sicher nur für den **Intervallbetrieb** (kurz scannen, dann Deep-Sleep), siehe
  [Stromversorgung](../../04-stromversorgung/README.md). Für Dauerbetrieb mit
  WLAN und BLE-Scan braucht man eher 20–30 W ([Zubehör → Strom](../zubehoer/README.md#strom)).
  Das 5-W-Panel des Heltec-Kits und das 10-W-Panel von DFRobot liegen dazwischen.
- **Akkus:** Bei keinem Kit sind 18650-Zellen dabei. 18650 laden unter 0 °C
  nicht gut. Für den Winter ist LiFePO4 robuster, das gibt es aber in den Kits nicht.
- **Antenne:** Alle Solar-Fertiglösungen haben interne oder kurze Antennen.
  Für die Feldstation P1 (Rundstrahler am Koppelzaun) passt das.
- **Am wenigsten Bastelarbeit:** SN1 Solar Node (ESPHome vorinstalliert, nur
  Akkus einsetzen). Mehr Panelleistung: Heltec-Kit mit Heltec V3/V4 (ESP32-S3).

## Quellen

Siehe [Preisquellen 29–44](../quellen.md) sowie:
- ESPHome Ready-Made Projects (Bluetooth): https://esphome.io/projects/?type=bluetooth
- ESPHome Bluetooth Proxy (Ethernet empfohlen): https://esphome.io/components/bluetooth_proxy/
- Home-Assistant-Forum: Shelly Plus Plug S – ESPHOME: https://community.home-assistant.io/t/shelly-plus-plug-s-esphome/544316
- simon42-Forum: ESP Home für draußen: https://community.simon42.com/t/esp-home-fuer-draussen/89901
- Shelly Plus Uni (Versorgung): https://www.shelly.com/de/products/shelly-plus-uni
- Minew MG6 (nur innen): https://www.minew.com/bn/product/mg6-4g-bluetooth-stellar-gateway
- April Brother BLE Gateway V4: https://www.beaconzone.co.uk/BLEGatewayV4
- LoxForum, Kondensat in IP65-Dosen: https://www.loxforum.com/forum/hardware-zubehör-sensorik/440259-outdoorgehäuse-für-netzteil-und-dali2air
