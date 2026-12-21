"""Hofgebäude aus OpenStreetMap (Futterstationen, Liegebereiche, Unterstand …).

Der Nutzer hat die Gebäude am Hof in OSM eingetragen (Plan:
docs/recherche/img/plan-nutzer-hof.png). tools/osm_hof.py lädt sie nach
docs/recherche/05-gelaende/osm-hof.json, hier werden sie in die Anzeige-Pixel
der OSM-Karte (siehe koppeln.py) umgerechnet.

An Gebäuden und Futterstationen gibt es Strom. Dort lassen sich Stationen
einfach montieren (Vorgabe Nutzer).
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import koppeln as kp   # noqa: E402
import osm_hof         # noqa: E402


def _centre(poly):
    """Mittelwert der Eckpunkte (für kleine, fast rechteckige Gebäude ausreichend)."""
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))


# Alle benannten Gebäude: Liste von (OSM-ID, Name, Umriss in Anzeige-Pixeln)
BUILDINGS = [(b["id"], b["name"], [kp.to_px(lat, lon) for lat, lon in b["outline"]])
             for b in osm_hof.load()]


def building(osm_id):
    """Umriss (Anzeige-Pixel) eines Gebäudes nach OSM-ID."""
    for i, _, poly in BUILDINGS:
        if i == osm_id:
            return poly
    raise KeyError(osm_id)


# Futterstationen (Name "Futterstation…" in OSM): Kurzname -> Mittelpunkt
# Nummerierung nach OSM-ID, damit sie stabil bleibt.
FEEDERS = {f"F{n}": _centre(poly) for n, (_, _, poly) in enumerate(
    [b for b in BUILDINGS if b[1].startswith("Futterstation")], start=1)}
FEEDER_IDS = {f"F{n}": i for n, (i, _, _) in enumerate(
    [b for b in BUILDINGS if b[1].startswith("Futterstation")], start=1)}

REITHALLE_ID = 372614529

# Standort "Garage Süd (Hauptgebäude Süd)" = OSM-Gebäude "Liegebereich Garage"
GARAGE_SUED_ID = 1596046275
GARAGE_SUED = building(GARAGE_SUED_ID)
