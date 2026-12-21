"""Phase 1 (erster Versuch): nur grobe Standorte – "wohin muss ich laufen?".

Vorgabe des Nutzers (2026-12-21): Für den Anfang interessiert, ob das Pferd an
einem dieser 5 Standorte ist:

- Garage Süd (Hauptgebäude Süd)    = OSM-Gebäude "Liegebereich Garage" (westlich K12)
- Heubereich Nord                  = Hof-Nord (westlich der Reithalle)
- Heubereich östlich der Halle     = Koppel K11
- Koppeln Nord                     = K1–K4
- Koppeln Ost                      = K6–K10
(K5 und K12 haben keinen eigenen Standort.)

Stationen nur dort, wo Strom ist: an Gebäuden und an den Futterstationen
(aus OpenStreetMap, tools/hofplan.py). Berechnet die Abdeckung je Standort mit dem Antennenmodell
aus tools/zonenplan.py (Richtung + Reichweite, Schätzung) und zeichnet den Plan.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import koppeln as kp      # noqa: E402
import zonenplan as zp    # noqa: E402
import funkbudget as fb   # noqa: E402
import hofplan as hp      # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DST = ROOT / "docs/recherche/img/phase1-bereiche.png"

# Das alte OSM-Kartenbild (koppel-karte-osm.png) zeigt die Gebäude ca. 27 px
# (≈ 9 m) weiter westlich als die aktuellen OSM-Daten des Nutzers, die zu den
# gemessenen Zaunpunkten passen. Aus dem Bild abgelesene Hof-Punkte werden
# deshalb um diesen Betrag nach Osten korrigiert.
RASTER_DX = 27


def _shift(poly, dx=RASTER_DX):
    return [(x + dx, y) for x, y in poly]


def _wall(a, b, t):
    """Punkt auf der Wand von a nach b (t = 0 … 1)."""
    return (round(a[0] + (b[0] - a[0]) * t), round(a[1] + (b[1] - a[1]) * t))


# Reithalle aus OSM: Ecken Nordost, Südost, …, Nordwest
_halle = hp.building(hp.REITHALLE_ID)
_halle_ne, _halle_se, _halle_nw = _halle[0], _halle[1], _halle[-1]

# Flächen, die keine Koppel aus koppeln.py sind (Anzeige-Pixel)
EXTRA_POLYGONS = {
    # Hof-Nord aus dem alten Kartenbild abgelesen, auf OSM-Lage korrigiert
    "Hof-Nord": _shift(zp.ZONES["Hof-Nord"][0]),
    "Garage Süd": hp.GARAGE_SUED,
}

# Standorte = Gruppen von Flächen (Koppelname aus koppeln.py oder EXTRA_POLYGONS)
AREAS = {
    "Koppeln Nord": kp.NORD_KOPPELN + ["K4"],
    "Koppeln Ost": ["K6", "K7", "K8", "K9", "K10"],
    "Heubereich östlich der Halle": ["K11"],
    "Heubereich Nord": ["Hof-Nord"],
    "Garage Süd": ["Garage Süd"],
}
# Kurzname für den Plan und Beschriftungsposition (Anzeige-Pixel)
AREA_SHORT = {"Koppeln Nord": "Koppeln Nord", "Koppeln Ost": "Koppeln Ost",
              "Heubereich östlich der Halle": "Heu Ost", "Heubereich Nord": "Heu Nord",
              "Garage Süd": "Garage Süd"}
AREA_LABELS = {"Koppeln Nord": (870, 450), "Koppeln Ost": (1750, 760),
               "Heubereich östlich der Halle": (1060, 1135), "Heubereich Nord": (640, 1060),
               "Garage Süd": (730, 1215)}
AREA_COLORS = {"Koppeln Nord": (52, 120, 246), "Koppeln Ost": (168, 85, 247),
               "Heubereich östlich der Halle": (245, 158, 11), "Heubereich Nord": (236, 72, 153),
               "Garage Süd": (34, 197, 94)}

# Stationen (nur mit Strom, Vorgabe Nutzer: alles an oder in Gebäuden bzw. an
# Futterautomaten, nichts frei im Feld):
# Name -> (x, y, Antennentyp, Mittelrichtung in Grad, Ort, Standort)
# Antennen: Koppeln (bis ca. 275 m bzw. 440 m) brauchen Yagi/Panel; an den
# Hof-Standorten (wenige 10 m) genügt die Platinenantenne ("intern", ca. 50 m),
# die kleine Reichweite trennt die nahen Standorte sogar besser.
_f = hp.FEEDERS
_gs = (sum(p[0] for p in hp.GARAGE_SUED) / 4, sum(p[1] for p in hp.GARAGE_SUED) / 4)
STATIONS = {
    "N1": (650 + RASTER_DX, 975, "yagi", 355, "Gebäude West, Richtung Nordwiese West", "Koppeln Nord"),
    "N2": (*_wall(_halle_nw, _halle_ne, 0.5), "yagi", 5,
           "Reithalle Nordwand (Mitte), Richtung Nordwiese Ost", "Koppeln Nord"),
    "OF": (*_wall(_halle_ne, _halle_se, 0.3), "yagi", 85,
           "Reithalle Ostwand (oben), Richtung Wiese A fern", "Koppeln Ost"),
    "ON": (*_wall(_halle_ne, _halle_se, 0.8), "panel", 125,
           "Reithalle Ostwand (unten), Richtung Wiese A nah", "Koppeln Ost"),
    "HO": (round(_f["F2"][0]), round(_f["F2"][1]), "intern", 0,
           "Futterstation F2 in K11 (Mitte)", "Heubereich östlich der Halle"),
    "HN": (round(_f["F5"][0]), round(_f["F5"][1]), "intern", 0,
           "Futterstation F5 am Hof-Nord", "Heubereich Nord"),
    "GS": (round(_gs[0]), round(_gs[1]), "intern", 0,
           "Liegebereich Garage (innen)", "Garage Süd"),
}
# Station -> Standort (Grundlage für Bermuda: HA-Bereich des Proxys)
STATION_AREA = {n: s[5] for n, s in STATIONS.items()}
TAG_TX_DBM = 4


def area_polygons(area, pts=None):
    """Alle Polygone (Anzeige-Pixel) eines Standorts."""
    pts = pts or kp.load_points()
    return [EXTRA_POLYGONS[e] if e in EXTRA_POLYGONS else kp.enclosure_px(e, pts)
            for e in AREAS[area]]


def beam(name):
    x, y, typ, centre, _, _ = STATIONS[name]
    gain, width = zp.ANTENNAS[typ]
    return x, y, centre, width, fb.max_distance_m(TAG_TX_DBM, -2, gain, "1M")


def heard_by(pt):
    """Liste der Stationen, die einen Tag am Punkt pt hören."""
    out = []
    for n in STATIONS:
        x, y, centre, width, reach = beam(n)
        if zp.distance_m((x, y), pt) > reach:
            continue
        diff = (zp.bearing_deg((x, y), pt) - centre + 180) % 360 - 180
        if abs(diff) <= width / 2:
            out.append(n)
    return out


def area_coverage(step=15):
    pts = kp.load_points()
    res = {}
    for area in AREAS:
        total = hit = 0
        for poly in area_polygons(area, pts):
            xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
            # Kleine Flächen (z. B. Garage 18 × 5 m) feiner abtasten, sonst fällt
            # kein Rasterpunkt hinein und die Abdeckung wäre fälschlich 0 %
            s = max(1, min(step, int(min(max(xs) - min(xs), max(ys) - min(ys)) / 3)))
            for x in range(int(min(xs)), int(max(xs)) + 1, s):
                for y in range(int(min(ys)), int(max(ys)) + 1, s):
                    if zp.point_in_polygon((x, y), poly):
                        total += 1
                        hit += bool(heard_by((x, y)))
        res[area] = hit / total if total else 0.0
    return res


def guess_area(heard):
    """Einfache Phase-1-Logik: aus den hörenden Stationen den Standort ableiten.

    heard: Liste/Set der Stationen, die den Tag in der letzten Zeit gehört haben
    (in der Praxis: die mit der stärksten geglätteten Signalstärke zuerst).
    """
    heard = list(heard)
    if not heard:
        return "unbekannt (kein Signal: Ausritt, Ostende von A oder Tag verloren)"
    return STATION_AREA[heard[0]]


def main():
    pts = kp.load_points()
    im = Image.open(kp.SRC).convert("RGBA"); k = im.size[0] / 2444
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f, fs = ImageFont.truetype(kp.FONT, 34), ImageFont.truetype(kp.FONT, 26)
    fx = ImageFont.truetype(kp.FONT, 20)
    for area in AREAS:
        col = AREA_COLORS[area]
        for poly in area_polygons(area, pts):
            d.polygon([(x*k, y*k) for x, y in poly], fill=col+(110,), outline=col+(255,), width=4)
    for n in STATIONS:
        x, y, centre, width, reach = beam(n)
        r = reach / zp.M_PER_PX * k; cx, cy = x*k, y*k
        if width >= 360:
            # Platinen-/Rundantenne: Reichweite als Kreis
            d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=(0, 90, 220, 160), width=3)
            continue
        else:
            d.pieslice((cx-r, cy-r, cx+r, cy+r), centre-width/2-90, centre+width/2-90, outline=(0, 90, 220, 200), width=4)
    # Hofgebäude aus OSM (grau) und Futterstationen (orange, Strom vorhanden)
    for _, name, poly in hp.BUILDINGS:
        if not name.startswith("Futterstation"):
            d.polygon([(x*k, y*k) for x, y in poly], outline=(90, 90, 90, 255), width=2)
    for n, (x, y) in hp.FEEDERS.items():
        d.rectangle((x*k-9, y*k-9, x*k+9, y*k+9), fill=(255, 140, 0, 255), outline=(0, 0, 0, 255), width=2)
        d.text((x*k-8, y*k+12), n, font=fx, fill=(150, 70, 0, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
    for area in AREAS:
        cx, cy = AREA_LABELS[area][0]*k, AREA_LABELS[area][1]*k
        d.text((cx, cy), AREA_SHORT[area], font=f, fill=(0, 0, 0, 255), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255, 255))
    for n, (x, y, typ, _, _, _) in STATIONS.items():
        d.ellipse((x*k-16, y*k-16, x*k+16, y*k+16), fill=(0, 90, 220, 255), outline=(255, 255, 255, 255), width=4)
        d.text((x*k+20, y*k-36), f"{n} ({typ})", font=fs, fill=(0, 60, 180, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
    d.rectangle((1150, 20, 2420, 205), fill=(255, 255, 255, 225))
    d.text((1170, 35), "PHASE 1 (Entwurf): 5 Standorte, Stationen nur mit Strom", font=fs, fill=(180, 0, 0, 255))
    d.text((1170, 80), "blau = Station (Gebäude/Futterstation), orange = Futterstation (OSM)", font=fs, fill=(0, 0, 0, 255))
    d.text((1170, 125), "K5 und K12 ohne eigenen Standort; Hofgebäude © OSM-Mitwirkende", font=fs, fill=(0, 0, 0, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(DST)


if __name__ == "__main__":
    main()
    for a, v in area_coverage().items():
        print(f"{a:30} {v*100:4.0f} %")
