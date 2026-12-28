"""Erzeugt die Home-Assistant- und ESPHome-Konfiguration für Phase 1.

Die Daten kommen direkt aus den Planungsskripten, damit Karte, Zonen und
Stationen nicht von Hand abgeschrieben werden müssen:

- Standorte (Koppeln Nord, Koppeln Ost, Heubereich Nord, Heubereich östlich der
  Halle, Garage Süd) und Stationen: tools/phase1.py
- Polygone und Pixel-Koordinaten: tools/koppeln.py, tools/hofplan.py
- Pferde und ihre Bermuda-Sensoren: ha/pferde.csv (vom Nutzer zu pflegen)

Ergebnis (alles unter ha/):
- packages/pferde_tracker.yaml   Zonen + Template-Sensoren je Pferd (mit GPS-Attributen
                                 für die Kartenkarte)
- dashboards/pferde.yaml         Dashboard: OSM-Karte, Lageplan mit Pferden, Liste
- esphome/pferde-<station>.yaml  je Station eine ESPHome-Datei (Bluetooth-Proxy)
- www/pferde/phase1-bereiche.png Lageplan für die Bildkarte

Aufruf aus dem Repo-Hauptverzeichnis:  python3 tools/ha_config.py

Ablauf in Home Assistant: Bermuda (HACS) bildet aus den Funkdaten aller Proxys
für jeden Tag einen Sensor "Area" = HA-Bereich des nächstgelegenen Proxys. Jeder
Proxy liegt im HA-Bereich seines Standorts (Name wie in phase1.AREAS). Die
Template-Sensoren hier übersetzen das in einen Standort mit Koordinaten.
"""
import csv
import math
import shutil
import unicodedata
import sys
from pathlib import Path

import yaml
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import koppeln as kp   # noqa: E402
import phase1 as p1    # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
HA = ROOT / "ha"
PFERDE_CSV = HA / "pferde.csv"

# Station -> HA-Bereich (= Standort), in den der Proxy in HA gelegt werden muss
STATION_AREA = p1.STATION_AREA
# Netzanbindung der Koppel-Stationen:
#   "wlan": erste Versuche, kein LAN-Kabel; WLAN zu einem Powerline-WLAN-AP in
#           der Nähe (phase1.POWERLINE_APS), Strom über USB-Netzteil an 230 V
#   "lan":  Dauerbetrieb über LAN-Kabel/PoE oder Powerline-Adapter mit LAN-Buchse
# Die Olimex-Hardware (ESP32-POE-ISO-EA) ist in beiden Fällen dieselbe.
NETZ = "wlan"
# Board der Koppel-Stationen (mit Antennenanschluss für Yagi/Panel):
#   "olimex": Olimex ESP32-POE-ISO-EA, WLAN oder LAN/PoE (Empfehlung)
#   "xiao":   Seeed XIAO ESP32C6 mit u.FL, deutlich billiger, aber nur WLAN
KOPPEL_BOARD = "olimex"
# (Board, Netz) -> gemeinsame ESPHome-Hardware-Konfiguration in ha/esphome/common.
# "c6", "c3" und "wt32" haben nur eine Antenne auf der Platine: richtig für die
# Hof-Stationen, an einer Koppel-Station nur als Notbehelf (kurze Reichweite).
KOPPEL_HW = {
    ("olimex", "wlan"): "station-olimex-wifi.yaml",
    ("olimex", "lan"): "station-olimex-poe.yaml",
    ("xiao", "wlan"): "station-xiao-esp32c6-wifi.yaml",
    ("c6", "wlan"): "station-esp32c6-wifi.yaml",
    ("c3", "wlan"): "station-esp32c3-wifi.yaml",
    ("wt32", "lan"): "station-wt32-eth01-lan.yaml",
}
# Boards mit Anschluss für eine externe Antenne (Yagi/Panel)
EXTERNE_ANTENNE = {"olimex", "xiao"}
# Erster Testaufbau mit vorhandenen Teilen (docs/recherche/09-testaufbau):
# Station -> (Board, Netz), überschreibt die Vorgabe oben für diese Station.
# Leer = Vorgabe (Hof-Stationen ESP32-C6 über WLAN). Beispiel:
#   TESTAUFBAU = {"HO": ("wt32", "lan"), "HN": ("c3", "wlan"), "GS": ("c6", "wlan")}
TESTAUFBAU = {}


def station_hw(board=None, netz=None):
    """Antennentyp -> ESPHome-Paket.

    Richtantennen (Koppeln) bekommen das Paket des gewählten Boards,
    Platinenantenne (Hof) immer das ESP32-C6-Board mit WLAN.
    Eine Kombination ohne Paket (z. B. XIAO mit LAN) ist ein Fehler, der
    sofort beim Erzeugen auffallen soll statt erst auf dem Gerät.
    """
    board, netz = board or KOPPEL_BOARD, netz or NETZ
    richt = paket(board, netz)
    return {"yagi": richt, "panel": richt, "rund": richt,
            "intern": "station-esp32c6-wifi.yaml"}


def paket(board, netz):
    """ESPHome-Paket für (Board, Netz); unbekannte Kombination -> ValueError."""
    if (board, netz) not in KOPPEL_HW:
        raise ValueError(f"kein ESPHome-Paket für Board {board!r} mit Netz {netz!r}")
    return KOPPEL_HW[(board, netz)]


def station_paket(station, testaufbau=None):
    """ESPHome-Paket einer Station: Eintrag in TESTAUFBAU, sonst nach Antennentyp."""
    testaufbau = TESTAUFBAU if testaufbau is None else testaufbau
    if station in testaufbau:
        return paket(*testaufbau[station])
    return STATION_HW[p1.STATIONS[station][2]]


STATION_HW = station_hw()
# Zustand, wenn kein Proxy den Tag hört (Ausritt, Ostende von A oder Tag defekt)
NICHT_GEHOERT = "nicht gehört"
# So lange darf Bermuda "unbekannt" melden, bevor wir "nicht gehört" anzeigen.
# Die Tags senden etwa alle 10 s, Funklöcher von ein paar Minuten sind normal.
NICHT_GEHOERT_NACH_MIN = 10
# Anzeige-Breite, auf die sich alle Pixelangaben in koppeln.py/phase1.py beziehen
DISPLAY_W = 2444


# --------------------------------------------------------------------------
# Geometrie
def px_to_latlon(x, y):
    """Anzeige-Pixel der OSM-Karte -> WGS84 (Umkehrung von koppeln.to_px)."""
    lon = kp.LON0 + (x - kp.X0) * kp.DEG_PER_PX_LON
    lat = kp.LAT0 - (y - kp.Y0) * kp.DEG_PER_PX_LAT
    return lat, lon


def polygon_centroid(poly):
    """Flächenschwerpunkt und Fläche (Pixel²) eines einfachen Polygons."""
    a = cx = cy = 0.0
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        c = x1 * y2 - x2 * y1
        a += c
        cx += (x1 + x2) * c
        cy += (y1 + y2) * c
    a /= 2
    return (cx / (6 * a), cy / (6 * a)), abs(a)


def area_geometry():
    """Je Bereich: Schwerpunkt (lat, lon), Radius in m, Liste der Koppel-Polygone.

    Der Schwerpunkt ist das flächengewichtete Mittel der Koppeln des Bereichs,
    der Radius entspricht einem flächengleichen Kreis (nur für die Kartenanzeige).
    """
    pts = kp.load_points()
    out = {}
    for area in p1.AREAS:
        sx = sy = total = 0.0
        polys = []
        for poly in p1.area_polygons(area, pts):
            (cx, cy), a = polygon_centroid(poly)
            sx += cx * a
            sy += cy * a
            total += a
            polys.append(poly)
        lat, lon = px_to_latlon(sx / total, sy / total)
        radius = math.sqrt(total * p1.zp.M_PER_PX ** 2 / math.pi)
        out[area] = {"lat": round(lat, 6), "lon": round(lon, 6),
                     "radius": int(round(radius)), "polys": polys,
                     "centre_px": (sx / total, sy / total)}
    return out


# --------------------------------------------------------------------------
# Eingaben
def slug(text):
    """Objekt-ID wie Home Assistant sie aus einem Namen bildet.

    Nachbau von homeassistant.util.slugify für unsere Namen: Umlaute ohne "e"
    (ö -> o, ü -> u), ß -> ss, alles andere außer a-z0-9 wird zu einem "_".
    """
    t = unicodedata.normalize("NFKD", text.lower().replace("ß", "ss"))
    t = "".join(c for c in t if not unicodedata.combining(c))
    out = "".join(c if c.isascii() and c.isalnum() else "_" for c in t)
    while "__" in out:
        out = out.replace("__", "_")
    return out.strip("_")


def load_horses(path=PFERDE_CSV):
    """Pferde aus der CSV: id, name, bermuda_area_sensor."""
    with open(path, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["id"].strip() and not r["id"].startswith("#")]
    for r in rows:
        if slug(r["id"]) != r["id"]:
            raise ValueError(f"id {r['id']!r} bitte nur a-z, 0-9 und _ verwenden")
    return rows


# --------------------------------------------------------------------------
# Home Assistant
# Letzter gültiger Bereich: neuer Wert von Bermuda oder der bisher gespeicherte
ORT = "neu if gueltig else this.attributes.get('zuletzt', 'unbekannt')"


def _coord(i):
    """Template für Koordinate i (0 = lat, 1 = lon, 2 = Radius) des letzten Bereichs."""
    return "{% set ort = " + ORT + " %}{{ bereiche[ort][" + str(i) + "] if ort in bereiche else none }}"


def horse_sensor(h, geo):
    """Trigger-basierter Template-Sensor: Bereich des Pferdes + GPS für die Karte.

    - Bermuda meldet einen bekannten Bereich  -> sofort übernehmen
    - Bermuda meldet länger nichts Gültiges   -> "nicht gehört"
    Der letzte gültige Bereich bleibt im Attribut "zuletzt" erhalten, die
    Koordinaten zeigen auf dessen Schwerpunkt (für die HA-Kartenkarte).
    """
    src = h["bermuda_area_sensor"].strip()
    areas = list(geo)
    coords = {a: [g["lat"], g["lon"], g["radius"]] for a, g in geo.items()}
    return {
        "triggers": [
            {"trigger": "state", "entity_id": src, "to": areas},
            {"trigger": "state", "entity_id": src, "not_to": areas,
             "for": {"minutes": NICHT_GEHOERT_NACH_MIN}},
        ],
        # Einmal je Auslösung berechnet, gilt für Zustand und alle Attribute.
        # Achtung: "this" (der bisherige Zustand des Sensors) ist hier noch NICHT
        # verfügbar, nur in state/attributes. Daher steht "ort" unten in jedem Attribut.
        "variables": {
            "bereiche": coords,
            "neu": "{{ trigger.to_state.state }}",
            "gueltig": "{{ neu in bereiche }}",
        },
        "sensor": [{
            "name": f"{h['name']} Standort",
            "unique_id": f"pferde_tracker_{h['id']}_standort",
            "icon": "mdi:horse-variant",
            "state": f"{{{{ neu if gueltig else '{NICHT_GEHOERT}' }}}}",
            "attributes": {
                "zuletzt": "{{ " + ORT + " }}",
                "zuletzt_gesehen": "{{ now().isoformat() if gueltig else this.attributes.get('zuletzt_gesehen') }}",
                "latitude": _coord(0),
                "longitude": _coord(1),
                "gps_accuracy": _coord(2),
                "quelle": src,
            },
        }],
    }


def build_package(horses, geo):
    """HA-Package: Zonen der Bereiche und je Pferd ein Template-Sensor."""
    zones = [{"name": f"Pferde {a}", "latitude": g["lat"], "longitude": g["lon"],
              "radius": g["radius"], "passive": True, "icon": "mdi:fence"}
             for a, g in geo.items()]
    return {
        "zone": zones,
        "template": [horse_sensor(h, geo) for h in horses],
    }


def image_size_display():
    """Größe des Lageplans in Anzeige-Pixeln (Bezugssystem der Koordinaten)."""
    with Image.open(p1.DST) as im:
        w, h = im.size
    return DISPLAY_W, h * DISPLAY_W / w


def build_dashboard(horses, geo):
    """Dashboard mit OSM-Karte, Lageplan (Bild) mit Pferde-Markern und Liste."""
    sensors = [f"sensor.{slug(h['name'])}_standort" for h in horses]
    zones = [f"zone.pferde_{slug(a)}" for a in geo]
    w, hgt = image_size_display()
    elements = []
    for i, (h, s) in enumerate(zip(horses, sensors)):
        for area in geo:
            lx, ly = p1.AREA_LABELS[area]
            # Pferde untereinander unter der Bereichsbeschriftung stapeln
            top = 100 * (ly + 45 + 40 * i) / hgt
            left = 100 * lx / w
            elements.append({
                "type": "conditional",
                "conditions": [{"condition": "state", "entity": s, "state": area}],
                "elements": [{"type": "state-label", "entity": s, "attribute": "friendly_name",
                              "prefix": "🐴 ",
                              "style": {"top": f"{top:.1f}%", "left": f"{left:.1f}%",
                                        "color": "black", "background": "rgba(255,255,255,0.85)",
                                        "padding": "2px 6px", "border-radius": "6px",
                                        "font-weight": "bold"}}],
            })
    return {
        "title": "Pferde",
        "views": [{
            "title": "Wo ist mein Pferd?",
            "path": "pferde",
            "icon": "mdi:horse-variant",
            "cards": [
                {"type": "entities", "title": "Standort je Pferd", "state_color": True,
                 "entities": [{"entity": s, "secondary_info": "last-changed"} for s in sensors]},
                {"type": "picture-elements", "title": "Lageplan (Phase 1)",
                 "image": "/local/pferde/phase1-bereiche.png", "elements": elements},
                {"type": "map", "title": "Karte", "default_zoom": 17,
                 "hours_to_show": 0, "aspect_ratio": "16:9",
                 "entities": [{"entity": e} for e in sensors + zones]},
            ],
        }],
    }


# --------------------------------------------------------------------------
# ESPHome
def build_esphome(station):
    """ESPHome-Datei je Station: gemeinsames Paket + Name/Bereich als Substitution."""
    x, y, typ, centre, ort, _ = p1.STATIONS[station]
    return {
        "substitutions": {
            "name": f"pferde-{station.lower()}",
            "friendly_name": f"Pferde {station}",
            "bereich": STATION_AREA[station],
            "ort": ort,
            "antenne": typ,
        },
        "packages": {"station": "!include common/" + station_paket(station)},
    }


class _Dumper(yaml.SafeDumper):
    """YAML-Ausgabe: Umlaute lesbar, !include ohne Anführungszeichen, keine Anker."""

    def ignore_aliases(self, data):
        return True


def _str(dumper, data):
    if data.startswith("!include "):
        return dumper.represent_scalar("!include", data[len("!include "):])
    return dumper.represent_scalar("tag:yaml.org,2002:str", data)


_Dumper.add_representer(str, _str)


def dump(obj, path, header):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = yaml.dump(obj, Dumper=_Dumper, sort_keys=False, allow_unicode=True, width=200)
    path.write_text(header + text, encoding="utf-8")


HEADER = ("# AUTOMATISCH ERZEUGT mit tools/ha_config.py – nicht von Hand ändern.\n"
          "# Pferde in ha/pferde.csv pflegen, dann neu erzeugen.\n"
          "# STATUS: Entwurf für Phase 1, noch nicht mit echter Hardware getestet.\n\n")


def main():
    horses = load_horses()
    geo = area_geometry()
    dump(build_package(horses, geo), HA / "packages/pferde_tracker.yaml", HEADER)
    dump(build_dashboard(horses, geo), HA / "dashboards/pferde.yaml", HEADER)
    for st in p1.STATIONS:
        dump(build_esphome(st), HA / f"esphome/pferde-{st.lower()}.yaml", HEADER)
    (HA / "www/pferde").mkdir(parents=True, exist_ok=True)
    shutil.copy(p1.DST, HA / "www/pferde/phase1-bereiche.png")
    for a, g in geo.items():
        print(f"{a:30} {g['lat']:.6f} {g['lon']:.6f}  r={g['radius']} m")


if __name__ == "__main__":
    main()
