# Erster Testaufbau mit vorhandenen Teilen

> ⚠️ **STATUS: RECHERCHE / PLANUNG** – nichts aufgebaut oder getestet. Stand: 2026-12-28.
> Zurück zur [Übersicht](../README.md). Was ein Aufbau mit neu gekauften Teilen
> kostet: [Preisrahmen](../08-kosten/rahmen.md).

Idee des Nutzers: Zuerst mit Teilen testen, die schon da sind, und nur die Tags
kaufen. Angefangen wird mit den **Hof-Stationen**, denn direkt am Gebäude sind
Strom (Steckdose) und WLAN-Reichweite am einfachsten. Die Koppel-Stationen mit
Yagi kommen erst danach.

## Was der Test zeigen soll

1. Läuft die Kette Tag → ESP-Proxy → Home Assistant → Bermuda überhaupt?
2. Unterscheidet Bermuda die Hof-Standorte (HO, HN, GS, siehe
   [Stationen](../06-stationen/README.md#phase-1-nur-gebäude)) sicher, oder springt
   das Pferd zwischen benachbarten Stationen hin und her?
3. Wie weit hört eine Station mit Platinenantenne einen Tag am Pferd?
   (Das Pferd schirmt mit seinem Körper ab, siehe [Tags](../03-tags/README.md).)
4. Halten Tag und Befestigung am Halfter, bleibt das Gehäuse dicht?
5. Wie stabil ist das Netz zu den Stationen über Tage (WLAN-Pegel, Ausfälle)?

## Aufbau

| Teil | Vorhanden | Hinweis |
|---|---|---|
| Home Assistant | Mini-PC, innen im Trockenen | Home Assistant mit ESPHome und Bermuda (über HACS) installieren. Ein Bluetooth-Adapter im PC kann zusätzlich als Station „Haus“ dienen. |
| Stationen | ESP32-C3, ESP32-C6, WT32-ETH01 | ESPHome-Vorlagen für alle drei, Auswahl je Station (unten) |
| Netz zu den Stationen | WLAN-Stick am Mini-PC oder alte TP-Link-Powerline-Adapter | Reihenfolge der Wahl unten |
| Gehäuse | wasserfeste Verteilerdosen | Hinweise unten |
| Strom | Steckdosen am Gebäude, USB-Netzteile | WT32-ETH01 braucht 5 V am Pin, siehe unten |
| Tags | **zu kaufen** | [DX-CP27 oder andere](#tags-kaufen) |

### Welches Board wohin

| Board | Netz | Vorteile | Nachteile | Am besten für |
|---|---|---|---|---|
| **WT32-ETH01** | LAN-Kabel, z. B. zu einem alten Powerline-Adapter mit LAN-Buchse | kein WLAN auf dem ESP, BLE hört fast die ganze Zeit (`window` 900 von 1000 ms) | ESP32 mit BLE 4.2 (kein Coded PHY, für die Tags hier egal); 5 V am Pin statt USB; erstes Flashen nur mit USB-Seriell-Adapter (IO0 beim Start auf GND) | Station mit Powerline-Adapter in der Nähe |
| **ESP32-C6** | WLAN | bewährte Vorlage, BLE 5, USB-C | WLAN und BLE teilen sich die Antenne (Koexistenz) | Station mit gutem WLAN |
| **ESP32-C3** | WLAN | BLE 5, klein | wie C6; viele **SuperMini**-Boards haben eine schwache Antenne. Verbindet sich ein C3 schlecht, `wlan_sendeleistung: 8.5dB` setzen (bekannte Abhilfe aus Erfahrungsberichten) | Station nahe am AP |

Alle drei haben nur eine Antenne auf der Platine. Für die Hof-Stationen ist das
richtig (kurze Reichweite gewollt), für die Koppeln braucht es später ein Board
mit Antennenanschluss und eine Yagi. Ein Board mit Platinenantenne an einer
Koppel-Station hört nur den Rand der Koppel.

**ESPHome-Vorlagen** (mit `esphome config`, ESPHome 2026.12.2, geprüft; noch nicht auf Hardware):
[`station-esp32c3-wifi.yaml`](../../../ha/esphome/common/station-esp32c3-wifi.yaml),
[`station-esp32c6-wifi.yaml`](../../../ha/esphome/common/station-esp32c6-wifi.yaml),
[`station-wt32-eth01-lan.yaml`](../../../ha/esphome/common/station-wt32-eth01-lan.yaml).
Welches Board an welcher Station steckt, steht in
[`tools/ha_config.py`](../../../tools/ha_config.py) unter `TESTAUFBAU`, z. B.:

```python
TESTAUFBAU = {"HO": ("wt32", "lan"), "HN": ("c3", "wlan"), "GS": ("c6", "wlan")}
```

Danach `python3 tools/ha_config.py` ausführen, die Dateien `ha/esphome/pferde-*.yaml`
werden neu erzeugt (Anleitung: [ha/README.md](../../../ha/README.md)).

### Netz zu den Stationen: in dieser Reihenfolge versuchen

1. **Vorhandenes WLAN** am Hof, wenn es die Station erreicht: nichts aufzubauen.
   Den Pegel zeigt jede Station als Sensor „WLAN-Signal“ (Ziel besser als −75 dBm).
2. **Alte TP-Link-Powerline-Adapter:**
   - Mit WLAN-Adapter: der ESP verbindet sich per WLAN mit dem Adapter.
   - Mit LAN-Adapter: der WT32-ETH01 hängt per Kabel am Adapter. Das ist die stabilste Variante.
   - Zu prüfen:
     - Alle Adapter müssen denselben Standard haben. HomePlug AV (200 Mbit) und AV2 (500/600/1200 Mbit) verstehen sich untereinander. Die ganz alten Adapter mit 14/85 Mbit (HomePlug 1.0/Turbo) verstehen sich nicht mit AV.
     - Die Adapter per Pair-Taste in ein gemeinsames Netz bringen.
     - Powerline geht nur im selben Stromnetz (gleicher Zähler).
     - Nicht hinter Mehrfachsteckern mit Überspannungsschutz einstecken, das schwächt das Signal.
     - Mehr dazu: [Stationen → Netzwerk](../06-stationen/README.md#netzwerk-für-die-ersten-versuche-powerline-wlan-statt-lan-kabel).
3. **WLAN-Stick am Mini-PC als Access Point:** nur für Stationen nahe am Haus.
   - Home Assistant OS kann kein eigenes WLAN aufspannen (kein offizieller Hotspot-Modus).
   - Das geht nur, wenn Home Assistant auf einem normalen Linux läuft (Docker/Container), z. B. mit `nmcli device wifi hotspot`.
   - Der Stick muss den AP-Modus können: `iw list` zeigt dann „AP“ unter „Supported interface modes“.
   - Ein USB-Stick im Haus reicht meist nur durch eine Wand. Ein USB-Verlängerungskabel ans Fenster hilft.

### Verteilerdosen als Gehäuse

- Kunststoff, kein Metall (Metall schirmt BLE und WLAN ab). IP65 oder besser.
- Kabel **von unten** durch eine Kabelverschraubung einführen, damit Wasser abtropft.
- Gegen Kondenswasser: ein kleines Loch an der tiefsten Stelle oder ein Druckausgleichselement.
- Nicht in die pralle Sonne hängen.
- Das ESP-Board nicht auf Metall oder direkt an die Wand legen. Die Antenne zeigt frei in den Bereich, den die Station hören soll (Platinenende mit Antenne nach oben oder zur Seite).
- Das USB-Netzteil bleibt in der Steckdose (meist innen oder unter Dach), nur das USB-Kabel geht in die Dose.
- Der WT32-ETH01 hat keine USB-Buchse:
  - Ein USB-Kabel aufschneiden und an 5V/GND anlöten, oder ein 5-V-Netzteil mit Klemmen verwenden.
  - Der Verbrauch liegt bei ca. 1 W (*Schätzung*).

## Tags kaufen

### Tag: DX-CP27

Der **DX-SMART DX-CP27** (auch PDDAXLQUE) ist ein kleiner iBeacon/Eddystone-Tag
mit Dialog/Renesas DA14531, CR2032-Zelle und IP67
([Datenblatt](http://en.szdx-smart.com/static/upload/2024/09/27/202409278359.pdf) [74]).

| Merkmal | DX-CP27 | Bewertung für uns |
|---|---|---|
| Funk | BLE 5.1, iBeacon und Eddystone, −19,5 bis +2,5 dBm | passt: Bermuda erkennt iBeacons, der ESPHome-Proxy leitet jedes Werbepaket weiter |
| Schutz | IP67, PC-Kunststoff | passt für draußen (Regen, Matsch) |
| Batterie | CR2032, ca. 210 mAh, Hersteller: ca. 1 Jahr bei 500 ms | für den **Test genug**, für den Dauerbetrieb zu kurz |
| Sendeintervall | 100–1500 ms (per App) | 10 s wie bei unserem Ziel geht laut Datenblatt nicht. Bei 1500 ms ca. 1,4 Jahre, bei 1000 ms ca. 1 Jahr (*Schätzung* mit [`tools/tag_laufzeit.py`](../../../tools/tag_laufzeit.py)) |
| Batteriewechsel | vermutlich nicht: Angebote nennen ihn „single use“ bzw. Einweg-Armband | Tag nach einem Jahr ersetzen (ca. 2 € je Stück) |
| Einstellung | App „DX-SMART“ (Android/iOS), Kennwort ab Werk laut Anleitung `dx1234` | **Kennwort ändern**, sonst kann jeder mit der App den Tag umstellen |
| Preis | AliExpress 2,35–2,51 US$ (≈ 2,00–2,10 €) je Stück [73]; amazon.com 3er-Pack [75], auf amazon.de nicht gefunden | sehr billig |
| ESPHome/Bermuda | kein Erfahrungsbericht gefunden | gleiche Chip-Familie wie der Feasycom FSC-BP108B; im Test mit nRF Connect prüfen, ob die MAC fest bleibt |

**Fazit:** Der DX-CP27 ist für den ersten Test geeignet, weil er billig, klein und
IP67 ist. Für den Dauerbetrieb ist ein Tag mit CR2477 besser: bei gleichem
Intervall hält er ca. 5-mal so lange, und das Intervall lässt sich länger einstellen.

### Kaufvorschlag für den Test

| Menge | Tag | Wofür | Gesamt ca. inkl. Versand/Zoll | Quelle |
|---|---|---|---|---|
| 5 | DX-CP27 (AliExpress) | billige Tags für mehrere Pferde und als Referenz am festen Ort | ca. 31–32 € (eine Sendung aus China) | [73] |
| 2 | Feasycom FSC-BP108B (DA14531, **CR2477**, wechselbar, bis 6 Jahre, IP67) | Vergleich: Kandidat für den Dauerbetrieb | ca. 36 € (eine Sendung) | AliExpress [54], Amazon.de [55] |
| 2 | Holyiot nRF52810 wasserdicht (CR2477) | zweiter Kandidat, mit ESPHome bekannt ([Tags](../03-tags/README.md#welche-tags-funktionieren-mit-esphome-und-bermuda)) | ca. 26–34 € (eine Sendung) | AliExpress [51][52] |
| optional 1 | Blue Charm BC04P (Amazon.de) | schnell lieferbar, mit Bermuda/ESPresense bekannt, aber teuer | ca. 64–68 € | Amazon.de [56] |

Zusammen ca. 95–100 € ohne den Blue Charm. Die Gesamtpreise sind nach den Regeln der [Preisquellen](../08-kosten/quellen.md)
gerechnet (aus China: Versand 8 €, 3 € Zoll, 19 % Einfuhrumsatzsteuer, ca. 6 € Gebühr).
Mehrere Tags beim selben Händler in einer Bestellung kosten nur einmal Versand.
Die Shopseiten waren von hier nicht erreichbar, Preise vor dem Kauf prüfen.

**Befestigung am Halfter:** mit Kabelbinder durch die Öse oder in einer
vernähten Lederschlaufe. Der Tag sollte nicht lose baumeln: Pferde kauen, und
eine verschluckte Knopfzelle ist gefährlich.

## Ablauf

1. Home Assistant, ESPHome und Bermuda auf dem Mini-PC installieren.
2. Eine Station im Haus flashen, einen Tag daneben legen: erscheint er in Bermuda?
3. Hof-Stationen HO, HN, GS montieren. In Home Assistant liegt jeder Proxy in seinem Bereich, sonst ordnet Bermuda falsch zu.
4. Einen Tag fest an jede Station legen (Referenz) und mit einem Tag am Halfter den Hof ablaufen. RSSI und Bereich in Home Assistant aufzeichnen.
5. Erst dann Tags an die Pferde, mehrere Tage laufen lassen, Ausfälle notieren.
6. Danach Koppel-Stationen mit Yagi ([Preisrahmen](../08-kosten/rahmen.md)).

## Quellen

- DX-CP27: [Datenblatt V1.1](http://en.szdx-smart.com/static/upload/2024/09/27/202409278359.pdf),
  [AliExpress](https://www.aliexpress.com/item/1005009840248231.html),
  [Amazon.com](https://www.amazon.com/PDDAXLQUE-DX-CP27-Management-Positioning-Waterproof/dp/B0DMN89YKN),
  [Anleitung (manuals.plus)](https://manuals.plus/pddaxlque/dx-cp27-bluetooth-beacon-manual)
- WT32-ETH01 mit ESPHome: [Bluetooth-Proxy (ESPHome)](https://esphome.io/components/bluetooth_proxy/),
  [HA-Forum: ESPHome auf dem WT32-ETH01](https://community.home-assistant.io/t/how-i-installed-esphome-on-the-wt32-eth01/359027),
  [HA-Forum: Bluetooth-Proxy auf dem WT32-ETH01](https://community.home-assistant.io/t/problems-programming-esphome-bluetooth-proxy-on-wt32-eth01/707867)
