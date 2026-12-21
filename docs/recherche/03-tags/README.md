# Tag am Pferd: Batterielaufzeit und Bauart

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

Welche Tags es zu kaufen gibt, mit Preisen und Kaufempfehlung: [Marktübersicht Tags](../08-kosten/tags/README.md).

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

### Wiederaufladbare wasserdichte Tags

> Recherche 2026-12-21, Herstellerangaben, nicht getestet.

Es gibt sie, aber nur wenige. Meist sind es Armbänder oder Ausweiskarten für
Personen, die per USB-Clip oder Magnet geladen werden. Produkte mit Preisen: [Marktübersicht → Wiederaufladbare Tags](../08-kosten/tags/README.md#wiederaufladbare-wasserdichte-tags).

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

### Welche Tags funktionieren mit ESPHome und Bermuda?

> Recherche 2026-12-21: Berichte aus dem Home-Assistant-Forum und Projektseiten,
> **keine Herstellerfreigaben und nicht selbst getestet**.

**Grundsätzlich:** Der ESPHome-`bluetooth_proxy` leitet jedes BLE-Werbepaket an
Home Assistant weiter, egal von welchem Hersteller. Bermuda kann laut
eigener Beschreibung jedes Gerät verfolgen, das Werbepakete sendet, nicht nur
iBeacons ([Bermuda](https://github.com/agittins/bermuda)). Entscheidend ist
deshalb nicht die Marke, sondern dass der Tag **wiedererkennbar** bleibt:

- **feste MAC-Adresse** oder
- **feste iBeacon-Kennung** (UUID + Major + Minor; Bermuda behandelt jede
  Kombination als eigenen Tag) oder
- bei Handys/Apple-Geräten ein **IRK** (Private BLE Device).

Tags, deren Adresse sich ständig ändert und die keinen IRK herausgeben, lassen
sich nicht zuverlässig verfolgen.

| Tag | Bericht mit ESPHome / Bermuda | Bewertung für uns |
|---|---|---|
| **Holyiot nRF52810** (Knopf-Beacon) | ESPHome `ble_presence` mit iBeacon-UUID/Major/Minor, dazu Batterie und RSSI ([Forum](https://community.home-assistant.io/t/holyiot-nrf52810-with-push-button-question/765735)); UUID/Major/Minor per Holyiot-App änderbar ([Forum](https://community.home-assistant.io/t/holyiot-nrf52810/834609)) | **gut**: billig, gleiche Chip-Familie wie die CR2477-Holyiot-Tags der Marktübersicht |
| **Blue Charm BC04P / BC08** (nRF52810) | Anwesenheit mit ESPHome in der Garage ([Forum](https://community.home-assistant.io/t/esphome-component-for-espresense-like-room-tracking/386678/39)); bei ESPresense „funktioniert einfach“ ([ESPresense](https://espresense.com/guides/enrolling-devices/), [Forum](https://community.home-assistant.io/t/espresense-and-motion-uuid-on-bluecharm-sensors/692941)) | **gut**, aber teuer (ca. 100 € für 3 Stück) |
| **Feasycom** (Beacon von Amazon) | wird von ESPresense erkannt (Einzelbericht, [Forum](https://community.home-assistant.io/t/what-ble-beacons-can-android-app-detect/477732)) | **wahrscheinlich gut**, Bermuda nicht belegt |
| **RuuviTag** | ESPHome hat eine eigene Sensor-Plattform `ruuvitag` (Temperatur, Batterie, RSSI); Werbepakete mit fester MAC | **funktioniert sicher**, aber teuer und sendet jede Sekunde |
| Handy mit HA-Companion-App (iBeacon-Sender) oder IRK | funktioniert laut Bermuda-Beschreibung und Forum gut | nur zum **Testen** der Stationen, ohne Tag zu kaufen |
| ⚠️ Nutale-Schlüsselfinder | erscheint nicht als iBeacon und verschwindet immer wieder aus dem Scan ([Forum](https://community.home-assistant.io/t/bermuda-bluetooth-ble-room-presence-and-tracking-custom-integration/625780?page=8)) | **ungeeignet** |
| ⚠️ AirTag, Tile, Galaxy SmartTag | wechselnde Adressen, kein IRK für Fremdgeräte (für Bermuda nicht vorgesehen) | **ungeeignet** |

**Folgerung:** Beim Kauf auf **iBeacon-Modus mit einstellbarer UUID/Major/Minor**
oder feste MAC achten (bei Holyiot, Feasycom, Blue Charm, Minew, KKM per
Hersteller-App einstellbar). Den Sendeintervall dort auf ca. 10 s stellen
(Laufzeit, siehe oben). Für den Praxistest 2 billige Holyiot- oder
Feasycom-Tags und als Referenz ein Blue Charm BC04P. Vor dem Kauf prüfen:
Lässt sich der Intervall einstellen, und bleibt die MAC fest?
