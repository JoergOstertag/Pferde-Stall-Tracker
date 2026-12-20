"""Lädt amtliche OpenData-Geodaten (Bayern) für das Koppelgelände.

Quelle / Lizenz: Bayerische Vermessungsverwaltung – www.geodaten.bayern.de,
CC BY 4.0. Bei Weitergabe Quelle nennen und angeben, ob Änderungen
vorgenommen wurden (z. B. "Zonen eingezeichnet").

Geladen werden (gleicher Ausschnitt, gleiche Pixelgröße, daher deckungsgleich):
  * dop20.jpg        – Luftbild (Digitales Orthophoto, 20 cm)
  * parzellen.png    – ALKIS-Parzellarkarte (Flurstücksgrenzen, transparent)
  * relief.png       – Geländerelief aus DGM1
  * hoehenlinien.png – Höhenlinien (transparent)
  * overlay.jpg      – Luftbild + Flurstücksgrenzen (rot)

Aufruf (aus dem Repo-Hauptverzeichnis, Internet nötig):
    python3 tools/geodaten_holen.py [zielordner]

STATUS: Recherche-Werkzeug. In der Entwicklungsumgebung konnte der Download
nicht getestet werden (kein Netzzugriff); getestet ist nur der URL-Aufbau.
"""
import sys
import urllib.parse
import urllib.request
from pathlib import Path

# Ausschnitt in WGS84 (Längengrad/Breitengrad): Koppeln um den Bewegungsstall
BBOX = (11.9515, 48.2190, 11.9660, 48.2250)  # lon_min, lat_min, lon_max, lat_max
SIZE = (2000, 1242)  # Breite, Höhe in Pixeln (ca. 0,54 m/px)

BASE = "https://geoservices.bayern.de/od/wms"
LAYERS = {
    # Dateiname: (Dienst, Layer, Format, transparent)
    "dop20.jpg": ("dop/v1/dop20", "by_dop20c", "image/jpeg", False),
    "parzellen.png": ("alkis/v1/parzellarkarte", "by_alkis_parzellarkarte_umr_schwarz", "image/png", True),
    "relief.png": ("dgm/v1/relief", "by_relief_kombiniert", "image/png", False),
    "hoehenlinien.png": ("dgm/v1/hl", "by_hl_b", "image/png", True),
}
ATTRIBUTION = "Bayerische Vermessungsverwaltung – www.geodaten.bayern.de (CC BY 4.0)"


def wms_url(service, layer, fmt, transparent, bbox=BBOX, size=SIZE):
    """Baut eine WMS-1.1.1-GetMap-URL (EPSG:4326, Achsen lon,lat)."""
    params = {
        "SERVICE": "WMS", "VERSION": "1.1.1", "REQUEST": "GetMap",
        "LAYERS": layer, "STYLES": "", "SRS": "EPSG:4326",
        "BBOX": ",".join(f"{v:.6f}" for v in bbox),
        "WIDTH": str(size[0]), "HEIGHT": str(size[1]), "FORMAT": fmt,
    }
    if transparent:
        params["TRANSPARENT"] = "true"
    return f"{BASE}/{service}?{urllib.parse.urlencode(params)}"


def pixel_to_lonlat(x, y, bbox=BBOX, size=SIZE):
    """Rechnet eine Pixelposition im Bild in Längen-/Breitengrad um."""
    lon = bbox[0] + x / size[0] * (bbox[2] - bbox[0])
    lat = bbox[3] - y / size[1] * (bbox[3] - bbox[1])
    return lon, lat


def download(url, target):
    """Lädt eine Datei; bricht ab, wenn der Dienst keine Grafik liefert
    (WMS liefert Fehler oft als XML mit HTTP 200)."""
    with urllib.request.urlopen(url, timeout=60) as r:
        ctype = r.headers.get("Content-Type", "")
        data = r.read()
    if not ctype.startswith("image/"):
        raise RuntimeError(f"Keine Grafik von {url}: {ctype} {data[:200]!r}")
    target.write_bytes(data)


def make_overlay(folder):
    """Luftbild mit rot eingefärbten Flurstücksgrenzen überlagern."""
    from PIL import Image
    dop = Image.open(folder / "dop20.jpg").convert("RGBA")
    par = Image.open(folder / "parzellen.png").convert("RGBA")
    red = Image.new("RGBA", par.size, (255, 40, 40, 255))
    red.putalpha(par.getchannel("A"))
    Image.alpha_composite(dop, red).convert("RGB").save(folder / "overlay.jpg", quality=88)


def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "docs/recherche/img/geodaten")
    folder.mkdir(parents=True, exist_ok=True)
    for name, (service, layer, fmt, transp) in LAYERS.items():
        print("lade", name)
        download(wms_url(service, layer, fmt, transp), folder / name)
    make_overlay(folder)
    (folder / "QUELLE.txt").write_text(
        f"{ATTRIBUTION}\nAusschnitt (lon/lat): {BBOX}\noverlay.jpg: geändert (Flurstücksgrenzen eingefärbt/überlagert)\n",
        encoding="utf-8")
    print("fertig:", folder)


if __name__ == "__main__":
    main()
