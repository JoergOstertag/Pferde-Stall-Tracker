# Pferde-Stall-Tracker

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE – noch nichts gebaut oder getestet.**

Ziel: Pferde auf der Koppel orten („Pferd ist in Zone X“) mit einem
möglichst stromsparenden Gerät am Pferd und mehreren autarken
Basisstationen (Akku + Solar), bevorzugt mit ESPHome und Home Assistant.

## Aktueller Favorit (Konzept)

- **Am Pferd:** BLE-Beacon mit Knopfzelle am Halfter-Genickstück
- **Stationen:** ESP32 je Zone, ESPHome, Solar + Akku
- **Auswertung:** Home Assistant (Bermuda BLE Trilateration oder RSSI-Vergleich)

## Dokumente

- [Recherche: Ortungstechnik, Hardware, Stromversorgung, Zonenplan-Entwurf](docs/recherche-ortungstechnik.md)

Werkzeuge: `tools/zonenplan.py` (Zonenplan zeichnen), `tools/geodaten_holen.py` (amtliche Geodaten laden). Tests: `python3 -m unittest discover -s tests`.

Siehe auch [TODO.md](TODO.md) und [CHANGES.md](CHANGES.md).
