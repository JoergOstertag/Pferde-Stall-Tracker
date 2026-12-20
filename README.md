# Pferde-Stall-Tracker

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE – noch nichts gebaut oder getestet.**

Ziel: Pferde auf der Koppel orten („Pferd ist in Zone X“) mit einem
möglichst stromsparenden Gerät am Pferd und mehreren autarken
Basisstationen (Akku + Solar), bevorzugt mit ESPHome und Home Assistant.

## Gelände

Bewegungsstall Brandt, Harrain – Mittelpunkt ca. 48.2220 N / 11.9585 E.
[OpenStreetMap](https://www.openstreetmap.org/#map=17/48.2220/11.9585) ·
[BayernAtlas Luftbild](https://geoportal.bayern.de/bayernatlas/?lang=de&topic=ba&bgLayer=luftbild&E=719731&N=5345207&zoom=12) ·
[Google Satellit](https://www.google.com/maps/@48.2220,11.9585,600m/data=!3m1!1e3) ·
[weitere Kartendienste](docs/recherche/lage.md)

## Aktueller Favorit (Konzept)

- **Am Pferd:** billiger BLE-Beacon (CR2477, 1M-PHY, 10 s Intervall) am Halfter-Genickstück; Ziel mehrere Jahre Batterielaufzeit, ca. 5–15 € pro Tag
- **Stationen:** Planungsregel: möglichst an Gebäuden (Netzstrom), im Feld nur wenn nötig, möglichst wenige und dann an einem Koppelzaun. Ergebnis: 8 ESP32 mit ESPHome an Gebäudewänden, entfernte Zonen per Richtantenne (Yagi/Panel), nur **eine** Solarstation (P1) am Koppelzaun für A-Ost
- **Auswertung:** Home Assistant (Bermuda BLE Trilateration oder RSSI-Vergleich)

## Dokumente

Alle Recherche-Dokumente liegen in [`docs/recherche/`](docs/recherche/):

- [Ortungstechnik, Hardware, Stromversorgung, Zonenplan, Preise](docs/recherche/ortungstechnik.md)
- [Lage des Geländes und Links zu Kartendiensten](docs/recherche/lage.md)

Werkzeuge: `tools/zonenplan.py` (Zonenplan zeichnen), `tools/koppeln.py` (Koppeln aus Zaun-Eckpunkten), `tools/geodaten_holen.py` (amtliche Geodaten laden), `tools/tag_laufzeit.py` (Batterielaufzeit Tag schätzen). Tests: `python3 -m unittest discover -s tests`.

Siehe auch [TODO.md](TODO.md) und [CHANGES.md](CHANGES.md).
