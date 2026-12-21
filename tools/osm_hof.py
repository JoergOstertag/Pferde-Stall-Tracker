"""Gebäude am Hof aus OpenStreetMap laden und als JSON im Repo speichern.

Der Nutzer hat die Futterstationen und weitere Hofgebäude (Liegebereich Garage,
Unterstand, Miste, …) in OSM eingetragen. Dieses Skript lädt alle benannten
Gebäude im Hofbereich über die OSM-API und speichert sie mit Umriss (WGS84) in
docs/recherche/05-gelaende/osm-hof.json. Die Planungsskripte lesen nur diese
Datei, damit sie ohne Internet laufen.

Aufruf (braucht Zugriff auf api.openstreetmap.org):  python3 tools/osm_hof.py
Daten: © OpenStreetMap-Mitwirkende, ODbL 1.0.
"""
import json
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DST = ROOT / "docs/recherche/05-gelaende/osm-hof.json"
# Hofbereich (min_lon, min_lat, max_lon, max_lat)
BBOX = (11.9560, 48.2205, 11.9600, 48.2235)
URL = "https://api.openstreetmap.org/api/0.6/map?bbox={},{},{},{}".format(*BBOX)


def parse(xml_text):
    """OSM-XML -> Liste benannter Gebäude: {id, name, building, outline: [[lat, lon], ...]}."""
    root = ET.fromstring(xml_text)
    nodes = {n.get("id"): (float(n.get("lat")), float(n.get("lon"))) for n in root.iter("node")}
    out = []
    for w in root.iter("way"):
        tags = {t.get("k"): t.get("v") for t in w.findall("tag")}
        if "building" not in tags or "name" not in tags:
            continue
        refs = [nd.get("ref") for nd in w.findall("nd")]
        if not refs or any(r not in nodes for r in refs):
            continue
        outline = [list(nodes[r]) for r in refs]
        if outline[0] == outline[-1]:
            outline = outline[:-1]      # geschlossener Weg: letzten Punkt nicht doppelt
        out.append({"id": int(w.get("id")), "name": tags["name"],
                    "building": tags["building"], "outline": outline})
    return sorted(out, key=lambda b: b["id"])


def load(path=DST):
    """Gespeicherte Gebäude laden."""
    return json.loads(Path(path).read_text(encoding="utf-8"))["buildings"]


def main():
    req = urllib.request.Request(URL, headers={"User-Agent": "pferde-stall-tracker/0.1"})
    with urllib.request.urlopen(req, timeout=60) as r:
        buildings = parse(r.read().decode("utf-8"))
    DST.write_text(json.dumps({
        "quelle": URL,
        "lizenz": "© OpenStreetMap-Mitwirkende, ODbL 1.0",
        "buildings": buildings,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    for b in buildings:
        print(b["id"], b["building"], b["name"])


if __name__ == "__main__":
    main()
