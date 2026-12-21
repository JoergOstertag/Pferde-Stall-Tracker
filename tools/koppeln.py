"""Koppeln aus den vom Nutzer gemessenen Zaun-Eckpunkten ableiten und zeichnen.

Eingabe: docs/recherche/05-gelaende/zaunpunkte.csv (Nr, lat, lon; Angabe des Nutzers).
Die VERBINDUNG der Punkte zu Zäunen und die Koppeln K1..K12 sind eine
INTERPRETATION (Recherchestand) und müssen vom Nutzer bestätigt werden.

Umrechnung WGS84 -> Pixel der OSM-Karte (Anzeige 2444 px breit):
mit dem Luftbild (DOP20) abgeglichen, Genauigkeit ca. ±5 m.
Kontrolle: Punkt 6 liegt auf dem Waldknick, der auch in OSM zu sehen ist.
"""
import csv
import math
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
CSV = ROOT / "docs/recherche/05-gelaende/zaunpunkte.csv"
SRC = ROOT / "docs/recherche/img/koppel-karte-osm.png"
DST = ROOT / "docs/recherche/img/koppeln-zaunpunkte.png"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

LON0, X0, DEG_PER_PX_LON = 11.95618, 575.0, 4.32e-6
LAT0, Y0, DEG_PER_PX_LAT = 48.22182, 933.0, 2.88e-6


def to_px(lat, lon):
    """WGS84 -> Anzeige-Pixel der OSM-Karte."""
    return X0 + (lon - LON0) / DEG_PER_PX_LON, Y0 - (lat - LAT0) / DEG_PER_PX_LAT


def to_m(lat, lon, lat0, lon0):
    """Lokale Koordinaten in Metern (Ost, Nord) relativ zu lat0/lon0."""
    e = (lon - lon0) * 111320 * math.cos(math.radians(lat0))
    n = (lat - lat0) * 111320
    return e, n


def load_points():
    with open(CSV, newline="") as f:
        return {int(r["nr"]): (float(r["lat"]), float(r["lon"])) for r in csv.DictReader(f)}


# Vermutete Zaunverläufe zwischen den Eckpunkten (Interpretation!)
FENCES = [
    (1, 3), (2, 4), (5, 6),                 # Längszäune Nordwiesen
    (10, 23), (23, 22), (9, 8),             # Paddock am Hof (Nordwestteil Wiese A)
    (7, 8), (8, 11), (11, 14),              # Nord-Süd-Zaun in Wiese A
    (8, 12), (11, 13),                      # Ost-West-Zäune im Osten von A (Gasse?)
    (22, 21), (21, 15),                     # Nord-Süd-Zaun westlich in A
    (21, 11), (21, 20), (20, 19),           # Ost-West-Zaun Mitte
    (19, 18), (18, 17), (17, 16), (16, 15), (15, 14),  # Hof-Süd und Südzaun
]

# Vom Nutzer bestätigt (2026-12-21): Zu den Nordkoppeln gehören die drei
# Längsstreifen der Nordwiese K1 (West, am Feldweg), K2 (Mitte) und K3 (Ost,
# am Wald), getrennt durch die Zäune 1–3 und 2–4, sowie K4, die kleine Ecke
# östlich von Zaun 5–6 am Waldknick (nördlich der Halle).
NORD_STREIFEN = ["K1", "K2", "K3"]          # die 3 Längsstreifen, West → Ost
NORD_KOPPELN = NORD_STREIFEN + ["K4"]       # alle Nordkoppeln
# Bestätigte Koppeln (alle anderen sind weiterhin Interpretation)
CONFIRMED = set(NORD_KOPPELN)

# Außengrenzen aus der OSM-Karte (Anzeige-Pixel) und Eckpunkte (int = Punktnummer)
ENCLOSURES = {
    "K1": [(583, 118), 1, 3, (715, 948), (680, 907), (617, 877), (567, 820), (545, 790),
           (540, 600), (560, 400), (580, 200)],
    "K2": [1, 2, 4, 3],
    "K3": [2, (1180, 177), (1192, 240), 6, 5, 4],
    "K4": [6, (1198, 738), (1196, 835), (1100, 875), 5],
    "K5": [10, 7, 8, 9, 22, 23],
    "K6": [7, (1780, 655), (2210, 523), (2283, 528), (2025, 825), 12, 8],
    "K7": [8, 12, 13, 11],
    "K8": [11, 13, (1590, 1243), (1522, 1287), 14],
    "K9": [22, 9, 8, 11, 21],
    "K10": [21, 11, 14, 15],
    "K11": [23, 22, 21, 20],
    "K12": [19, 20, 21, 15, 16, 17, 18],
}
COLORS = [(34,197,94), (52,120,246), (20,184,166), (100,116,139), (245,158,11), (168,85,247),
          (236,72,153), (239,68,68), (234,179,8), (249,115,22), (14,165,233), (132,204,22)]


def enclosure_px(name, pts):
    out = []
    for p in ENCLOSURES[name]:
        out.append(to_px(*pts[p]) if isinstance(p, int) else p)
    return out


def polygon_area_m2(poly_px, m_per_px=0.32):
    """Flächeninhalt (Gaußsche Trapezformel) in m²."""
    a = 0.0
    for i in range(len(poly_px)):
        x1, y1 = poly_px[i]; x2, y2 = poly_px[(i + 1) % len(poly_px)]
        a += x1 * y2 - x2 * y1
    return abs(a) / 2 * m_per_px ** 2


def main():
    pts = load_points()
    im = Image.open(SRC).convert("RGBA")
    k = im.size[0] / 2444
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f, fs = ImageFont.truetype(FONT, 40), ImageFont.truetype(FONT, 26)
    for (name, _), col in zip(ENCLOSURES.items(), COLORS):
        d.polygon([(x*k, y*k) for x, y in enclosure_px(name, pts)], fill=col+(80,), outline=col+(255,), width=3)
    for a, b in FENCES:
        (x1, y1), (x2, y2) = to_px(*pts[a]), to_px(*pts[b])
        d.line((x1*k, y1*k, x2*k, y2*k), fill=(120, 50, 0, 255), width=8)
    for name in ENCLOSURES:
        poly = enclosure_px(name, pts)
        cx = sum(p[0] for p in poly) / len(poly) * k; cy = sum(p[1] for p in poly) / len(poly) * k
        # Noch nicht bestätigte Koppeln mit "?" kennzeichnen
        label = name + ("" if name in CONFIRMED else "?")
        d.text((cx, cy), label, font=f, fill=(0, 0, 0, 255), anchor="mm", stroke_width=4, stroke_fill=(255, 255, 255, 255))
    for n, (la, lo) in pts.items():
        x, y = to_px(la, lo); x, y = x*k, y*k
        d.ellipse((x-9, y-9, x+9, y+9), fill=(220, 0, 0, 255), outline=(255, 255, 255, 255), width=3)
        d.text((x+10, y-30), str(n), font=fs, fill=(200, 0, 0, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
    d.rectangle((1150, 20, 2420, 200), fill=(255, 255, 255, 225))
    d.text((1170, 35), "RECHERCHE – Zaun-Eckpunkte (Nutzer) und vermutete Koppeln K1–K12", font=fs, fill=(180, 0, 0, 255))
    d.text((1170, 80), "rote Punkte = gemessene Eckpunkte, braune Linien = vermutete Zäune", font=fs, fill=(0, 0, 0, 255))
    d.text((1170, 125), "bestätigt: Nordkoppeln K1–K4; mit ? = bitte bestätigen", font=fs, fill=(0, 0, 0, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(DST)


if __name__ == "__main__":
    main()
    pts = load_points()
    for name in ENCLOSURES:
        print(f"{name:4} ca. {polygon_area_m2(enclosure_px(name, pts))/10000:.2f} ha")
