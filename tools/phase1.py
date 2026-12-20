"""Phase 1 (erster Versuch): nur grobe Bereiche – "wohin muss ich laufen?".

Bereiche aus den Koppeln K1–K12 (tools/koppeln.py) zusammengefasst, Stationen
nur an Gebäuden. Berechnet die Abdeckung je Bereich mit dem Antennenmodell aus
tools/zonenplan.py (Richtung + Reichweite, Schätzung) und zeichnet den Plan.
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import koppeln as kp      # noqa: E402
import zonenplan as zp    # noqa: E402
import funkbudget as fb   # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
DST = ROOT / "docs/recherche/img/phase1-bereiche.png"

# Grobe Bereiche = Gruppen von Koppeln
AREAS = {
    # 3 Nordkoppeln (bestätigt) plus die kleine Ecke K4 am Waldknick
    "Nord": kp.NORD_KOPPELN + ["K4"],
    "Ost nah": ["K5", "K9", "K10"],
    "Ost fern": ["K6", "K7", "K8"],
    "Stall": ["K11", "K12"],
}
# Beschriftungsposition je Bereich (Anzeige-Pixel), damit nichts überlappt
AREA_LABELS = {"Nord": (870, 450), "Ost nah": (1240, 1190), "Ost fern": (1800, 760), "Stall": (990, 1245)}
AREA_COLORS = {"Nord": (52, 120, 246), "Ost nah": (245, 158, 11), "Ost fern": (168, 85, 247), "Stall": (120, 120, 120)}

# Nur Gebäudestationen: Name -> (x, y, Antennentyp, Mittelrichtung in Grad, Ort)
STATIONS = {
    "N1": (650, 975, "yagi", 355, "Gebäude West, Richtung Nordwiese West"),
    "N2": (910, 935, "yagi", 5, "Halle Nordwand, Richtung Nordwiese Ost"),
    "OF": (985, 980, "yagi", 85, "Halle Ostwand, Richtung Wiese A fern"),
    "ON": (1045, 1070, "panel", 100, "Stall Ostwand, Wiese A nah"),
    "ST": (900, 1080, "rund", 0, "Stall innen"),
}
TAG_TX_DBM = 4


def beam(name):
    x, y, typ, centre, _ = STATIONS[name]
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
    for area, encl in AREAS.items():
        total = hit = 0
        for e in encl:
            poly = kp.enclosure_px(e, pts)
            xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
            for x in range(int(min(xs)), int(max(xs)) + 1, step):
                for y in range(int(min(ys)), int(max(ys)) + 1, step):
                    if zp.point_in_polygon((x, y), poly):
                        total += 1
                        hit += bool(heard_by((x, y)))
        res[area] = hit / total if total else 0.0
    return res


def guess_area(heard):
    """Einfache Phase-1-Logik: aus den hörenden Stationen den Bereich ableiten.

    heard: Liste/Set der Stationen, die den Tag in der letzten Zeit gehört haben
    (in der Praxis: die mit der stärksten geglätteten Signalstärke zuerst).
    """
    heard = list(heard)
    if not heard:
        return "unbekannt (kein Signal: Ausritt, Ostende von A oder Tag verloren)"
    best = heard[0]
    return {"N1": "Nord", "N2": "Nord", "OF": "Ost fern", "ON": "Ost nah", "ST": "Stall"}[best]


def main():
    pts = kp.load_points()
    im = Image.open(kp.SRC).convert("RGBA"); k = im.size[0] / 2444
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    f, fs = ImageFont.truetype(kp.FONT, 46), ImageFont.truetype(kp.FONT, 28)
    for area, encl in AREAS.items():
        col = AREA_COLORS[area]
        for e in encl:
            d.polygon([(x*k, y*k) for x, y in kp.enclosure_px(e, pts)], fill=col+(90,), outline=col+(255,), width=3)
    for n in STATIONS:
        x, y, centre, width, reach = beam(n)
        r = reach / zp.M_PER_PX * k; cx, cy = x*k, y*k
        if width >= 360:
            d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=(0, 90, 220, 200), width=4)
        else:
            d.pieslice((cx-r, cy-r, cx+r, cy+r), centre-width/2-90, centre+width/2-90, outline=(0, 90, 220, 200), width=4)
    for area, encl in AREAS.items():
        cx, cy = AREA_LABELS[area][0]*k, AREA_LABELS[area][1]*k
        d.text((cx, cy), area, font=f, fill=(0, 0, 0, 255), anchor="mm", stroke_width=5, stroke_fill=(255, 255, 255, 255))
    for n, (x, y, typ, _, _) in STATIONS.items():
        d.ellipse((x*k-16, y*k-16, x*k+16, y*k+16), fill=(0, 90, 220, 255), outline=(255, 255, 255, 255), width=4)
        d.text((x*k+20, y*k-36), f"{n} ({typ})", font=fs, fill=(0, 60, 180, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
    d.rectangle((1150, 20, 2420, 160), fill=(255, 255, 255, 225))
    d.text((1170, 35), "PHASE 1 (Entwurf): 4 Bereiche, nur Stationen an Gebäuden", font=fs, fill=(180, 0, 0, 255))
    d.text((1170, 85), "Ziel: wissen, in welchen Bereich man laufen muss", font=fs, fill=(0, 0, 0, 255))
    Image.alpha_composite(im, ov).convert("RGB").save(DST)


if __name__ == "__main__":
    main()
    for a, v in area_coverage().items():
        print(f"{a:9} {v*100:4.0f} %")
