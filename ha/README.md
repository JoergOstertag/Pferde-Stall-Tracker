# Home Assistant + Bermuda: Konfiguration für Phase 1

> ⚠️ **STATUS: ENTWURF** – noch nicht mit echter Hardware getestet. Die HA-Dateien
> sind mit `hass --script check_config` geprüft, die ESPHome-Dateien mit
> `esphome config` (siehe unten, „Prüfung“). Die Werte für Bermuda sind
> Startwerte und müssen beim Ablauf-Test vor Ort eingestellt werden.

Ziel aus [Phase 1](../docs/recherche/01-anforderungen/README.md): Für jedes Pferd
sehen, **an welchem Standort** es steht: Garage Süd, Heubereich Nord, Heubereich
östlich der Halle, Koppeln Nord oder Koppeln Ost. Die
Anzeige erfolgt in einer Liste, auf dem Lageplan und auf einer Karte.

## Ablauf

```
Tag am Pferd  ──BLE──▶  7 ESPHome-Stationen (Bluetooth-Proxy, WLAN)
                                │  Werbepakete + RSSI
                                ▼
                        Home Assistant + Bermuda (HACS)
                        sensor.tag_pferd_1_area = HA-Bereich des nächsten Proxys
                                │
                                ▼
                        Package pferde_tracker.yaml
                        sensor.pferd_1_standort (+ "nicht gehört", zuletzt,
                                                   latitude/longitude)
                                │
                                ▼
                        Dashboard: Liste · Lageplan · Karte (OSM)
```

Bermuda bestimmt für jeden Tag den **nächstgelegenen Proxy** und meldet dessen
HA-Bereich. Jede Station liegt deshalb im HA-Bereich ihres Standorts. N1 und N2
liegen beide in „Koppeln Nord“, OF und ON in „Koppeln Ost“. Das entspricht der
Logik in [`tools/phase1.py`](../tools/phase1.py).

## Dateien

| Datei | Inhalt |
|---|---|
| [`pferde.csv`](pferde.csv) | **Hier pflegen:** Pferde und ihr Bermuda-Bereichssensor |
| [`packages/pferde_tracker.yaml`](packages/pferde_tracker.yaml) | Zonen der Bereiche, je Pferd ein Sensor „… Standort“ mit Koordinaten (erzeugt) |
| [`dashboards/pferde.yaml`](dashboards/pferde.yaml) | Dashboard mit Liste, Lageplan und Karte (erzeugt) |
| [`esphome/pferde-*.yaml`](esphome/) | je Station eine ESPHome-Datei (erzeugt) |
| [`esphome/common/station-olimex-wifi.yaml`](esphome/common/station-olimex-wifi.yaml) | Koppel-Stationen, **erste Versuche**: Olimex ESP32-POE-ISO-EA über WLAN, USB-Netzteil |
| [`esphome/common/station-xiao-esp32c6-wifi.yaml`](esphome/common/station-xiao-esp32c6-wifi.yaml) | Alternative für Koppel-Stationen: Seeed XIAO ESP32C6 mit u.FL, nur WLAN, schaltet beim Start auf die externe Antenne (GPIO3/GPIO14) |
| [`esphome/common/station-olimex-poe.yaml`](esphome/common/station-olimex-poe.yaml) | Koppel-Stationen, später: gleiche Platine über LAN/PoE |
| [`esphome/common/station-esp32c6-wifi.yaml`](esphome/common/station-esp32c6-wifi.yaml) | Hof-Stationen: ESP32-C6 mit Platinenantenne über WLAN |
| [`esphome/common/station-esp32c3-wifi.yaml`](esphome/common/station-esp32c3-wifi.yaml) | Testaufbau mit vorhandenen Teilen: ESP32-C3 über WLAN (Sendeleistung einstellbar für SuperMini) |
| [`esphome/common/station-wt32-eth01-lan.yaml`](esphome/common/station-wt32-eth01-lan.yaml) | Testaufbau: WT32-ETH01 über LAN-Kabel (z. B. am Powerline-Adapter), 5 V am Pin |
| [`esphome/secrets.yaml.example`](esphome/secrets.yaml.example) | Vorlage für die Schlüssel |
| [`www/pferde/phase1-bereiche.png`](www/pferde/phase1-bereiche.png) | Lageplan für die Bildkarte |

Die erzeugten Dateien entstehen mit [`tools/ha_config.py`](../tools/ha_config.py)
aus den Planungsdaten (Koppeln, Bereiche, Stationen). Nach einer Änderung an
`pferde.csv` oder an den Plänen neu erzeugen:

```bash
python3 tools/ha_config.py
```

## Einrichtung

### 1. Stationen (ESPHome)

1. `esphome/secrets.yaml.example` nach `esphome/secrets.yaml` kopieren und Schlüssel eintragen.
2. Den Ordner `esphome/` in das ESPHome-Add-on (`/config/esphome/`) kopieren.
3. Jede Station einmal per USB flashen, danach geht es über das Netz (OTA).
   Der WT32-ETH01 hat kein USB: einmal über einen USB-Seriell-Adapter (3,3 V, IO0 beim Start auf GND).
   **Testaufbau mit vorhandenen Boards** (ESP32-C3, ESP32-C6, WT32-ETH01): in
   `tools/ha_config.py` unter `TESTAUFBAU` je Station Board und Netz eintragen und
   neu erzeugen, siehe [Testaufbau](../docs/recherche/09-testaufbau/README.md).
4. In HA unter *Einstellungen → Geräte & Dienste → ESPHome* übernehmen. Der Bereich wird
   über `area:` vorgeschlagen. **Prüfen**, ob jede Station im richtigen Bereich liegt.
5. Den Sensor **„WLAN-Signal“** jeder Station ansehen: besser als −75 dBm. Die
   Koppel-Stationen senden WLAN über ihre Richtantenne, die vom AP weg zeigt.

**Netzwerk für die ersten Versuche:** kein LAN-Kabel. Strom über ein USB-Netzteil
an einer 230-V-Steckdose, WLAN über Powerline-WLAN-Access-Points nahe der Station
(AP-West, AP-Halle, AP-Hof-Nord, AP-Garage, siehe
[Stationen](../docs/recherche/06-stationen/README.md#netzwerk-für-die-ersten-versuche-powerline-wlan-statt-lan-kabel)).
Später auf LAN/PoE umsteigen: in [`tools/ha_config.py`](../tools/ha_config.py)
`NETZ = "lan"` setzen und neu erzeugen, die Hardware bleibt gleich.

**Billigere Koppel-Stationen mit Seeed XIAO ESP32C6:** in `tools/ha_config.py`
`KOPPEL_BOARD = "xiao"` setzen und neu erzeugen. Das Board hat eine
Keramikantenne und einen u.FL-Anschluss. Die Vorlage schaltet beim Start den
HF-Umschalter ein (GPIO3 LOW) und wählt die externe Antenne (GPIO14 HIGH). In HA
erscheint der Schalter „Externe Antenne“ zum Vergleichen, nach einem Neustart
gilt wieder die Vorgabe (Substitution `antenne_extern: ALWAYS_ON`). Das XIAO
kann nur WLAN: `KOPPEL_BOARD = "xiao"` mit `NETZ = "lan"` bricht mit einer
Fehlermeldung ab.


| Station | HA-Bereich | Montageort | Antenne | Hardware |
|---|---|---|---|---|
| pferde-n1 | Koppeln Nord | Gebäude West | Yagi | Olimex ESP32-POE-ISO-EA, WLAN, USB-Netzteil |
| pferde-n2 | Koppeln Nord | Reithalle Nordwand (Mitte) | Yagi | Olimex ESP32-POE-ISO-EA, WLAN, USB-Netzteil |
| pferde-of | Koppeln Ost | Reithalle Ostwand (oben) | Yagi | Olimex ESP32-POE-ISO-EA, WLAN, USB-Netzteil |
| pferde-on | Koppeln Ost | Reithalle Ostwand (unten) | Panel | Olimex ESP32-POE-ISO-EA, WLAN, USB-Netzteil |
| pferde-ho | Heubereich östlich der Halle | Futterstation F2 in K11 | Platine | ESP32-C6, WLAN, USB-Netzteil |
| pferde-hn | Heubereich Nord | Futterstation F5 am Hof-Nord | Platine | ESP32-C6, WLAN, USB-Netzteil |
| pferde-gs | Garage Süd | im Liegebereich Garage | Platine | ESP32-C6, WLAN, USB-Netzteil |

Die HA-Bereiche „Koppeln Nord“, „Koppeln Ost“, „Heubereich Nord“,
„Heubereich östlich der Halle“ und „Garage Süd“ vorher anlegen
(*Einstellungen → Bereiche*). Die Namen müssen genau so geschrieben sein.

### 2. Bermuda installieren

1. HACS → Integrationen → „Bermuda BLE Trilateration“ installieren, HA neu starten.
2. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Bermuda*.
3. Bermuda hat **keine YAML-Konfiguration**, alles wird in der Oberfläche unter
   *Bermuda → Konfigurieren* eingestellt.

**Startwerte** (Schätzung für das große Gelände, beim Ablauf-Test anpassen):

| Einstellung (Bermuda-Optionen) | Startwert | Grund |
|---|---|---|
| Max. Radius | **400 m** | Standard 20 m ist für Innenräume gedacht. Darüber hinaus wäre der Bereich „unbekannt“ (Ostende Wiese A ca. 350–400 m) |
| Timeout Device-Tracker „nicht zuhause“ | 300 s | Tags senden etwa alle 10 s, kurze Funklöcher sind normal |
| Update-Intervall | 10 s | Minutengenaue Aktualität ist nicht nötig |
| Glättung (Smoothing Samples) | 20 | ruhiger Bereich, weniger Springen zwischen Stationen |
| Referenzleistung (RSSI bei 1 m) | Wert des Tags, z. B. −59 dBm | aus dem Datenblatt bzw. mit dem Kalibrier-Assistenten messen |
| Dämpfung (Attenuation) | 2,5–3 | im Freien eher niedrig (Freifeld = 2) |

**RSSI-Offset je Station** (*Kalibrierung 2: Scanner-RSSI-Offsets*): Eine Yagi-Antenne
verstärkt um ca. 14 dBi, die Platinenantenne eines ESP32-C6 liegt bei ca. −2 dBi. Ohne Ausgleich wirkt ein
Tag vor einer Yagi-Station näher, als er ist. Besonders wichtig für K11: Ein Pferd dort
steht direkt vor den Richtantennen von OF/ON. Startwerte (Schätzung, Differenz zur
Platinenantenne):

| Station | Antenne | Offset-Startwert |
|---|---|---|
| pferde-n1, pferde-n2, pferde-of | Yagi 14 dBi | −16 dB |
| pferde-on | Panel 9 dBi | −11 dB |
| pferde-ho, pferde-hn, pferde-gs | Platine ca. −2 dBi | 0 dB |

### 3. Tags in Bermuda aufnehmen

1. *Bermuda → Konfigurieren → Geräte auswählen*: die Tags auswählen. Bei iBeacon geht das
   über UUID/Major/Minor, bei anderen Tags über die feste MAC-Adresse.
   Tags mit wechselnder (zufälliger) MAC-Adresse lassen sich so nicht verfolgen.
2. Das Bermuda-Gerät des Tags umbenennen, z. B. „Tag Pferd 1“. Dann heißt der Sensor
   `sensor.tag_pferd_1_area`. Der Sensor des Pferdes heißt dann `sensor.pferd_1_standort`.
3. Pferd in [`pferde.csv`](pferde.csv) eintragen (`id` nur mit a–z, 0–9 und `_`):

```csv
id,name,bermuda_area_sensor
pferd_1,Pferd 1,sensor.tag_pferd_1_area
```

4. `python3 tools/ha_config.py` ausführen.

### 4. Home Assistant

1. In `configuration.yaml` die Packages einschalten (falls noch nicht geschehen):

```yaml
homeassistant:
  packages: !include_dir_named packages
```

2. `packages/pferde_tracker.yaml` nach `/config/packages/` kopieren.
3. `www/pferde/phase1-bereiche.png` nach `/config/www/pferde/` kopieren (wird zu `/local/pferde/…`).
4. Dashboard: *Einstellungen → Dashboards → Dashboard hinzufügen*, dann im Dashboard
   *⋮ → Bearbeiten → ⋮ → Raw-Konfigurationseditor* und den Inhalt von
   `dashboards/pferde.yaml` einfügen. Alternativ im YAML-Modus einbinden:

```yaml
lovelace:
  dashboards:
    pferde-tracker:
      mode: yaml
      title: Pferde
      icon: mdi:horse-variant
      filename: dashboards/pferde.yaml
```

5. Konfiguration prüfen (*Entwicklerwerkzeuge → YAML → Konfiguration prüfen*) und HA neu starten.

## Was man sieht

- **Liste „Standort je Pferd“:** einer der 5 Standorte oder **„nicht gehört“**.
  „nicht gehört“ erscheint, wenn Bermuda 10 Minuten lang keinen der vier Bereiche
  meldet (Ausritt, Ostende von Wiese A oder Tag defekt). Das Attribut `zuletzt`
  nennt dann den letzten bekannten Bereich, `zuletzt_gesehen` den Zeitpunkt.
- **Lageplan:** Das Pferd steht als Schild unter dem Namen seines Bereichs.
- **Karte (OSM):** Die vier Zonen „Pferde …“ als Kreise. Jedes Pferd liegt als
  Punkt im Schwerpunkt seines (zuletzt) erkannten Bereichs. Das ist **keine**
  genaue Position, nur der Bereich.

## Prüfung

Mit Python 3.13 außerhalb des Repos geprüft:

```bash
pip install homeassistant esphome
python3 -m homeassistant --script check_config -c <testordner mit configuration.yaml + packages/>
esphome config ha/esphome/pferde-n1.yaml
```

Automatische Tests im Repo: `python3 -m unittest discover -s tests`
(`tests/test_ha_config.py` prüft Geometrie, Zuordnung der Stationen und ob die
eingecheckten Dateien dem Generator entsprechen).

## Grenzen

- Bermuda wählt den **nächsten** Proxy. Mit Richtantennen hängt das stark von
  den RSSI-Offsets ab. Ohne Ablauf-Test vor Ort sind die Bereiche nicht verlässlich.
- Die Bermuda-Trilateration (x/y-Position) wird hier nicht genutzt, nur der Bereich.
- Die Entitäts-IDs der Bermuda-Sensoren hängen vom Gerätenamen ab. Nach dem
  Umbenennen in HA prüfen, ob sie mit `pferde.csv` übereinstimmen.
