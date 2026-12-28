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
[weitere Kartendienste](docs/recherche/05-gelaende/README.md)

## Phase 1 (erster Versuch)

Nur wissen, **an welchem Standort das Pferd ist**: Garage Süd, Heubereich Nord, Heubereich östlich der Halle,
Koppeln Nord, Koppeln Ost. 7 Stationen nur an Gebäuden und Futterstationen, keine Feldstation. Für die ersten Versuche ohne LAN-Kabel: Strom per USB-Netzteil an 230 V, WLAN über Powerline-WLAN-APs nahe der Station ([Stationen](docs/recherche/06-stationen/README.md#netzwerk-für-die-ersten-versuche-powerline-wlan-statt-lan-kabel)). Details: [Phase 1](docs/recherche/01-anforderungen/README.md#phase-1--erster-versuch)

## Aktueller Favorit (Konzept)

- **Am Pferd:** billiger BLE-Beacon (CR2477, 1M-PHY, 10 s Intervall) am Halfter-Genickstück; Ziel mehrere Jahre Batterielaufzeit, ca. 5–15 € pro Tag
- **Stationen:** Planungsregel: möglichst an Gebäuden (Netzstrom), im Feld nur wenn nötig, möglichst wenige und dann an einem Koppelzaun. Ergebnis: 8 ESP32 mit ESPHome an Gebäudewänden, entfernte Zonen per Richtantenne (Yagi/Panel), nur **eine** Solarstation (P1) am Koppelzaun für A-Ost
- **Auswertung:** Home Assistant (Bermuda BLE Trilateration oder RSSI-Vergleich)

## Dokumente

Die Recherche ist nach Themen gegliedert, Übersicht: [`docs/recherche/README.md`](docs/recherche/README.md)

- [Anforderungen und Phase 1 (erster Versuch)](docs/recherche/01-anforderungen/README.md)
- [Ortungstechnik](docs/recherche/02-ortungstechnik/README.md) · [Tags](docs/recherche/03-tags/README.md) · [Stromversorgung](docs/recherche/04-stromversorgung/README.md)
- [Gelände und Koppeln](docs/recherche/05-gelaende/README.md) · [Stationen](docs/recherche/06-stationen/README.md) · [Datenverbindung](docs/recherche/07-datenverbindung/README.md) · [Testaufbau mit vorhandenen Teilen](docs/recherche/09-testaufbau/README.md) · [Kosten](docs/recherche/08-kosten/README.md) (Unterseiten: [Tags](docs/recherche/08-kosten/tags/README.md), [ESP-Boards](docs/recherche/08-kosten/esp-boards/README.md), [Fertige Stationen](docs/recherche/08-kosten/esp-boards/fertiggeraete.md), [Zubehör](docs/recherche/08-kosten/zubehoer/README.md), [Preisrahmen Test bis Produktiv](docs/recherche/08-kosten/rahmen.md), [Preisquellen](docs/recherche/08-kosten/quellen.md))

Werkzeuge: `tools/zonenplan.py` (Zonenplan zeichnen), `tools/koppeln.py` (Koppeln aus Zaun-Eckpunkten), `tools/phase1.py` (Phase-1-Bereiche, Stationen, Powerline-WLAN-APs), `tools/geodaten_holen.py` (amtliche Geodaten laden), `tools/tag_laufzeit.py` (Batterielaufzeit Tag schätzen). Hofgebäude/Futterstationen aus OSM: `tools/osm_hof.py`. Home Assistant + Bermuda: [`ha/`](ha/README.md), erzeugt mit `tools/ha_config.py`. Preise: `tools/preise_euro.py` (Euro), `tools/preise_gesamt.py` (inkl. Versand/Zoll, überträgt die Preise in die Kosten-Unterseiten, sortiert danach mit `tools/kosten_tabellen.py`), `tools/preisrahmen.py` (Preisrahmen je Ausbaustufe → rahmen.md). Tests: `python3 -m unittest discover -s tests` (u. a. Konsistenz der Preisquellen-Tabelle, tote Links und Anker).

## Komplett-Check

**"Mach einen Komplett-Check"** (Nutzer, 2026-12-24): Ablauf und Umfang
stehen in `docs/komplett-check.md` (Skill `.claude/skills/komplett-check`) - zuerst
lesen, alle Teile 0-8 abarbeiten, Bericht nach `docs/komplett-check/`.

## KI-Statistik (Stop-Hook)

Nach jedem Auftrag an Claude Code läuft der Stop-Hook
[`.claude/hooks/ai-statistik.sh`](.claude/hooks/ai-statistik.sh) (eingetragen in
[`.claude/settings.json`](.claude/settings.json)). Er gibt das Sitzungsprotokoll an
`tools/aktualisieren.sh` im privaten Repository **AI-Statistiken** weiter. Das Skript
wertet Arbeitszeiten, Dauern, Werkzeugaufrufe und Kosten je Auftrag aus, committet sie
und pusht sie. Der Hook startet das im Hintergrund und kehrt sofort zurück (ca. 10 ms).
Fehlt der Klon von AI-Statistiken (gesucht in `$AI_STATISTIK_DIR`, `../ai-statistiken`,
`/home/user/ai-statistiken`), wird er geklont; ohne Zugriff passiert still nichts.
Abschalten: Eintrag `Stop` aus `.claude/settings.json` entfernen oder in Claude Code `/hooks`.

Siehe auch [TODO.md](TODO.md) und [CHANGES.md](CHANGES.md).
