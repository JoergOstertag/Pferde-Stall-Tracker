"""Zeichnet den Zonenplan-Entwurf auf die OSM-Karte.

Koordinaten wurden in der skalierten Anzeige (2444 px breit) abgelesen und
werden mit Faktor k auf die Originalgröße (2533 px) umgerechnet.
Alle Polygone sind GROBE SCHÄTZUNGEN (Recherche-/Entwurfsstand).
"""
import math
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).resolve().parent))
import funkbudget  # noqa: E402  (Reichweite je Antennentyp)

SRC = "docs/recherche/img/koppel-karte-osm.png"
DST = "docs/recherche/img/zonenplan-entwurf.png"
DST_GEBAEUDE = "docs/recherche/img/zonenplan-gebaeude.png"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

# Zonen: Name -> (Polygon in Anzeige-Pixeln, RGBA-Farbe)
ZONES = {
    "C-Nord": ([(583,118),(767,122),(774,500),(550,500),(560,400),(580,200)], (132,204,22,90)),
    "C-Süd":  ([(550,500),(774,500),(833,930),(715,948),(680,907),(617,877),
                (567,820),(545,790),(540,600)], (34,197,94,90)),
    "B-Nord": ([(767,122),(1180,177),(1192,240),(1140,500),(774,500)], (52,120,246,90)),
    "B-Süd":  ([(774,500),(1140,500),(1105,697),(1198,738),(1196,835),(1100,875),
                (980,905),(833,930)], (20,184,166,90)),
    "A-West": ([(1007,918),(1350,805),(1400,788),(1400,1282),(1265,1278),(1210,1248),
                (1170,1240),(900,1225),(895,1142),(1080,1115),(1070,1022),(1022,990)], (245,158,11,90)),
    "A-Mitte":([(1400,788),(1850,640),(1850,1000),(1820,1030),(1590,1243),(1522,1287),
                (1400,1282)], (239,68,68,80)),
    "A-Ost":  ([(1850,640),(2210,523),(2283,528),(2025,825),(1850,1000)], (168,85,247,90)),
    # Hof: Bereich westlich der Halle, nördlich des Stallgebäudes
    # Nur westlich der Halle; nördlich der Halle ist lediglich der Weg
    "Hof-Nord": ([(705,975),(800,946),(838,940),(845,1020),(738,1022)], (236,72,153,90)),
    # Bewegungsstall: ab Westkante des Stallgebäudes nach Osten
    "Stall": ([(738,1022),(845,1020),(840,935),(972,933),(1012,1017),(1048,1027),
               (1050,1117),(858,1135),(875,1245),(790,1370),(765,1300),(762,1187)], (120,120,120,80)),
}
# Kein Koppelbereich: westlicher Hofteil (nur bei Ausritt dort/außerhalb)
EXCLUDED = [(395,855),(567,820),(617,877),(680,907),(705,975),(738,1022),(762,1187),
            (765,1300),(790,1370),(495,1305)]
# Stationen: Name -> (x, y, Stromversorgung). "netz" = an einem Gebäude mit
# Netzstrom (Dauerbetrieb möglich), "solar" = autark an einem Zaunpfosten am
# Koppelrand (mitten in der Koppel ist eine Montage praktisch nicht machbar).
STATIONS = {
    "S1": (1000, 960, "netz"),   # Ostseite Halle -> A-West, B-Süd, Hof-Nord
    "S7": (930, 1080, "netz"),   # Stallgebäude -> Stall, Hof-Nord
    "S9": (650, 975, "netz"),    # Gebäude im westlichen Hofteil -> C-Süd
    "S2": (975, 160, "solar"),   # Zaunpfosten Nordrand B-Nord
    "S6": (670, 128, "solar"),   # Zaunpfosten Nordrand C-Nord
    "S3": (1470, 770, "solar"),  # Zaunpfosten am Feldweg -> A-Mitte
    "S4": (1950, 610, "solar"),  # Zaunpfosten am Feldweg -> A-Ost
    "S5": (1390, 1270, "solar"), # Zaunpfosten Südrand A
}
# Basis-Access-Points auf dem Hallendach: Name -> (x, y, Mittelrichtung in Grad
# (0 = Nord, im Uhrzeigersinn), Öffnungswinkel in Grad, Reichweite in Metern)
ACCESS_POINTS = {
    "AP-Nord": (910, 980, -5, 60, 350),
    "AP-Ost": (910, 980, 95, 60, 400),
}
# Maßstab der OSM-Karte (mit Luftbild abgeglichen), Meter pro Anzeige-Pixel
M_PER_PX = 0.32

STATION_COLORS = {"netz": (0, 90, 220, 255), "solar": (220, 0, 0, 255)}

# ---------------------------------------------------------------------------
# Variante "alle Stationen an Gebäudewänden" (Netzstrom, keine Solarstationen)
# Antennentypen: Gewinn in dBi und horizontaler Öffnungswinkel in Grad (Richtwerte)
ANTENNAS = {
    "yagi": (14, 35),
    "panel": (9, 65),
    "rund": (5, 360),
    # Antenne auf der Platine (z. B. ESP32-C6-Board), konservativ angesetzt
    "intern": (-2, 360),
}
TAG_TX_DBM = 4      # Sendeleistung Tag (Annahme, siehe Recherche Abschnitt 3.4)
TAG_PHY = "1M"
# Name -> (x, y, Antennentyp, Zielzone für die Ausrichtung, Montageort, Strom)
# Planungsregel (Vorgabe Nutzer): Stationen möglichst an Gebäuden (einfache
# Stromversorgung). Stationen im Feld nur wenn nötig, möglichst wenige, und
# dann an einem Koppelzaun. G* = Gebäudewand (Netzstrom), P* = Koppelzaun (Solar).
# Ergebnis der Abdeckungsrechnung: eine einzige Zaunstation (P1) genügt.
BUILDING_STATIONS = {
    "G1": (650, 975, "yagi", "C-Nord", "Gebäude West", "netz"),
    "G2": (650, 975, "rund", "C-Süd", "Gebäude West", "netz"),
    "G3": (910, 935, "yagi", "B-Nord", "Halle Nordwand", "netz"),
    "G4": (910, 935, "panel", "B-Süd", "Halle Nordwand", "netz"),
    "G5": (985, 980, "yagi", "A-Ost", "Halle Ostwand", "netz"),
    "G6": (985, 980, "panel", "A-Mitte", "Halle Ostwand", "netz"),
    "G7": (1045, 1070, "panel", "A-West", "Stall Ostwand", "netz"),
    "G8": (900, 1080, "rund", "Stall", "Stall innen", "netz"),
    # Pfosten an Koppeltrennungen, die im Luftbild sichtbar sind (erhöht auf ca. 3 m)
    "P1": (1834, 800, "rund", "A-Ost", "Pfosten Trennung A-Mitte/A-Ost", "solar"),
}

# Vermutete Koppeltrennungen aus dem Luftbild (DOP20), in OSM-Anzeige-Pixel
# umgerechnet (lon -> x: 575 + (lon - 11.95618) / 4.32e-6; lat -> y:
# 933 - (lat - 48.22182) / 2.88e-6). Interpretation, vor Ort prüfen!
FENCE_LINES = {
    "L1 Nordwiese Längsteilung": [(960, 155), (968, 905)],
    "L2 Wiese A Nord-Süd": [(1413, 790), (1413, 1282)],
    "L3 Südstreifen A": [(1112, 1002), (1112, 1230)],
    "L4 Wiese A Ost-West": [(1080, 1002), (1834, 1002)],
    "L5 A-Mitte/A-Ost": [(1834, 645), (1834, 1002)],
}

def distance_m(a, b):
    """Abstand zweier Punkte (Anzeige-Pixel) in Metern."""
    return ((a[0]-b[0])**2 + (a[1]-b[1])**2) ** 0.5 * M_PER_PX


def bearing_deg(a, b):
    """Richtung von a nach b in Grad (0 = Nord, 90 = Ost)."""
    import math
    return math.degrees(math.atan2(b[0]-a[0], a[1]-b[1])) % 360


def station_links():
    """Liefert je Station: zuständiger AP, Abstand und Richtung zum AP."""
    rows = []
    for n, (x, y, kind) in STATIONS.items():
        best = None
        for ap, (ax, ay, centre, width, reach) in ACCESS_POINTS.items():
            b = bearing_deg((ax, ay), (x, y))
            diff = (b - centre + 180) % 360 - 180   # Abweichung von der Mittelrichtung
            dist = distance_m((ax, ay), (x, y))
            if abs(diff) <= width / 2 and dist <= reach:
                if best is None or dist < best[1]:
                    best = (ap, dist, b)
        if best is None:  # z. B. Stationen direkt am Hof: per Kabel/normalem WLAN
            ax, ay = ACCESS_POINTS["AP-Nord"][:2]
            best = ("Hof-WLAN/Kabel", distance_m((ax, ay), (x, y)), bearing_deg((ax, ay), (x, y)))
        rows.append((n, kind, *best))
    return rows


def centroid(poly):
    return (sum(p[0] for p in poly) / len(poly), sum(p[1] for p in poly) / len(poly))


def point_in_polygon(pt, poly):
    """Ray-Casting: liegt pt im Polygon?"""
    x, y = pt
    inside = False
    for i in range(len(poly)):
        x1, y1 = poly[i]
        x2, y2 = poly[(i + 1) % len(poly)]
        if (y1 > y) != (y2 > y):
            if x < x1 + (y - y1) * (x2 - x1) / (y2 - y1):
                inside = not inside
    return inside


def antenna_beam(name):
    """Liefert (x, y, Mittelrichtung, Öffnungswinkel, Reichweite_m) einer Gebäudestation."""
    x, y, typ, target, _ort, _strom = BUILDING_STATIONS[name]
    gain, width = ANTENNAS[typ]
    centre = bearing_deg((x, y), centroid(ZONES[target][0]))
    reach = funkbudget.max_distance_m(TAG_TX_DBM, -2, gain, TAG_PHY)
    return x, y, centre, width, reach


def covers(name, pt):
    """Empfängt die Gebäudestation einen Tag am Punkt pt (Richtung + Reichweite)?"""
    x, y, centre, width, reach = antenna_beam(name)
    if distance_m((x, y), pt) > reach:
        return False
    diff = (bearing_deg((x, y), pt) - centre + 180) % 360 - 180
    return abs(diff) <= width / 2


def zone_coverage(step=15):
    """Anteil jeder Zone (Rasterpunkte), der von mind. einer Gebäudestation erreicht wird."""
    result = {}
    for zone, (poly, _) in ZONES.items():
        xs = [p[0] for p in poly]; ys = [p[1] for p in poly]
        pts = [(x, y) for x in range(int(min(xs)), int(max(xs)) + 1, step)
               for y in range(int(min(ys)), int(max(ys)) + 1, step)
               if point_in_polygon((x, y), poly)]
        hit = sum(1 for pt in pts if any(covers(n, pt) for n in BUILDING_STATIONS))
        result[zone] = hit / len(pts) if pts else 0.0
    return result


def _draw_zones(d, sc, f, fx, areas=True, labels=True):
    """Ausschlussbereich und Zonen (Flächen und/oder Beschriftungen) zeichnen."""
    if areas:
        _draw_zone_areas(d, sc, fx)
    if labels:
        _draw_zone_labels(d, sc, f, fx)


def _draw_zone_areas(d, sc, fx):
    p = sc(EXCLUDED); d.polygon(p, fill=(60,60,60,110), outline=(0,0,0,255), width=3)
    cx = sum(q[0] for q in p)/len(p); cy = sum(q[1] for q in p)/len(p)
    d.multiline_text((cx-40,cy), "kein Koppelbereich\n(nur Ausritt)", font=fx, fill=(255,255,255,255),
                     anchor="mm", align="center", stroke_width=3, stroke_fill=(0,0,0,255))
    for name, (poly, col) in ZONES.items():
        d.polygon(sc(poly), fill=col, outline=col[:3]+(255,), width=4)


def _draw_zone_labels(d, sc, f, fx):
    for name, (poly, col) in ZONES.items():
        q = sc(poly)
        cx = sum(t[0] for t in q)/len(q); cy = sum(t[1] for t in q)/len(q)
        font = fx if name in ("Hof-Nord",) else f
        d.text((cx,cy), name, font=font, fill=(0,0,0,255), anchor="mm",
               stroke_width=3, stroke_fill=(255,255,255,255))


def _draw_header(d, fs, extra=""):
    d.rectangle((1150,20,2300,155), fill=(255,255,255,225))
    d.text((1170,40), "ENTWURF / RECHERCHE – Zonen & Stationen grob geschätzt" + extra, font=fs, fill=(180,0,0,255))
    d.text((1170,90), "Maßstab ca. 0,32 m/px (mit Luftbild abgeglichen) – vor Ort prüfen", font=fs, fill=(0,0,0,255))


def main_gebaeude():
    """Variante: alle Stationen an Gebäudewänden mit Richtantennen."""
    im = Image.open(SRC).convert("RGBA")
    k = im.size[0] / 2444
    sc = lambda pts: [(x*k, y*k) for x, y in pts]
    ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    f, fs, fx = (ImageFont.truetype(FONT, s) for s in (36, 28, 24))
    _draw_zones(d, sc, f, fx, labels=False)   # Beschriftung erst nach den Fächern
    beam_cols = [(0,90,220), (220,0,120), (0,150,80), (200,110,0), (120,0,200), (0,140,170), (170,60,0), (90,90,90), (220,0,0), (200,0,60)]
    for (n, *_), col in zip(BUILDING_STATIONS.items(), beam_cols):
        x, y, centre, width, reach = antenna_beam(n)
        r = reach / M_PER_PX * k; cx, cy = x*k, y*k
        if width >= 360:
            d.ellipse((cx-r, cy-r, cx+r, cy+r), outline=col+(220,), width=4)
        else:
            d.pieslice((cx-r, cy-r, cx+r, cy+r), centre-width/2-90, centre+width/2-90,
                       fill=col+(18,), outline=col+(220,), width=4)
    # vermutete Koppeltrennungen aus dem Luftbild gestrichelt
    for name, pts in FENCE_LINES.items():
        (x1, y1), (x2, y2) = sc(pts)
        n = 30
        for i in range(0, n, 2):
            a, b = i / n, (i + 1) / n
            d.line((x1 + (x2-x1)*a, y1 + (y2-y1)*a, x1 + (x2-x1)*b, y1 + (y2-y1)*b),
                   fill=(110, 60, 0, 255), width=7)
    _draw_zone_labels(d, sc, f, fx)
    labels = {}
    for (n, (x, y, typ, target, ort, strom)), col in zip(BUILDING_STATIONS.items(), beam_cols):
        cx, cy = x*k, y*k
        d.ellipse((cx-16,cy-16,cx+16,cy+16), fill=STATION_COLORS[strom], outline=(255,255,255,255), width=4)
        labels.setdefault((x, y), []).append((n, typ, col))
    for (x, y), items in labels.items():
        for i, (n, typ, col) in enumerate(items):
            d.text((x*k+22, y*k-40+i*30), f"{n} ({typ})", font=fx, fill=col+(255,),
                   stroke_width=3, stroke_fill=(255,255,255,255))
    d.rectangle((30,1330,1250,1560), fill=(255,255,255,215))
    d.text((45,1340), "Variante: Stationen an Gebäudewänden (blau) + Zaunpfosten (rot)", font=fs, fill=(0,0,0,255))
    d.text((45,1385), f"Fächer/Kreis = Richtung + Reichweite (Tag {TAG_TX_DBM:+d} dBm, {TAG_PHY}-PHY,", font=fx, fill=(0,0,0,255))
    d.text((45,1420), "Pferdekörper 10 dB + Reserve 10 dB, Freiraum) – Schätzung", font=fx, fill=(0,0,0,255))
    d.text((45,1460), "yagi ≈ 14 dBi / 35°, panel ≈ 9 dBi / 65°, rund ≈ 5 dBi", font=fx, fill=(0,0,0,255))
    d.text((45,1495), "braun gestrichelt = Koppeltrennung lt. Luftbild (vermutet)", font=fx, fill=(110,60,0,255))
    _draw_header(d, fs, " – Variante Gebäude")
    Image.alpha_composite(im, ov).convert("RGB").save(DST_GEBAEUDE)


def main():
    im = Image.open(SRC).convert("RGBA")
    k = im.size[0] / 2444
    sc = lambda pts: [(x*k, y*k) for x, y in pts]
    ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    f, fs, fx = (ImageFont.truetype(FONT, s) for s in (36, 28, 24))
    # Abdeckungsfächer der Access Points (halbtransparent)
    for ap, (ax, ay, centre, width, reach) in ACCESS_POINTS.items():
        r = reach / M_PER_PX * k
        cx, cy = ax*k, ay*k
        d.pieslice((cx-r, cy-r, cx+r, cy+r), centre-width/2-90, centre+width/2-90,
                   fill=(255, 200, 0, 35), outline=(200, 140, 0, 200), width=3)
    _draw_zones(d, sc, f, fx)
    for n, (x, y, kind) in STATIONS.items():
        x, y = x*k, y*k
        col = STATION_COLORS[kind]
        d.ellipse((x-18,y-18,x+18,y+18), fill=col, outline=(255,255,255,255), width=4)
        d.text((x+24,y-30), n, font=fs, fill=col, stroke_width=3, stroke_fill=(255,255,255,255))
    # Access Points auf dem Hallendach
    for ap, (ax, ay, *_rest) in ACCESS_POINTS.items():
        x, y = ax*k, ay*k
        d.rectangle((x-16, y-16, x+16, y+16), fill=(255, 170, 0, 255), outline=(0, 0, 0, 255), width=3)
    d.text((910*k+22, 980*k+8), "AP (Hallendach)", font=fx, fill=(150, 90, 0, 255),
           stroke_width=3, stroke_fill=(255, 255, 255, 255))
    # Legende Stromversorgung
    y_ap = 1370
    d.rectangle((40, y_ap, 76, y_ap+36), fill=(255, 170, 0, 255), outline=(0, 0, 0, 255), width=3)
    d.text((90, y_ap+2), "WLAN-Basis (2 Richtfunk-APs, Fächer = Abdeckung)", font=fs,
           fill=(0, 0, 0, 255), stroke_width=3, stroke_fill=(255, 255, 255, 255))
    for i, (label, kind) in enumerate((("Station mit Netzstrom (Gebäude)", "netz"),
                                       ("Station Solar/Akku", "solar"))):
        y0 = 1420 + i*50
        d.ellipse((40,y0,76,y0+36), fill=STATION_COLORS[kind], outline=(255,255,255,255), width=4)
        d.text((90,y0+2), label, font=fs, fill=(0,0,0,255), stroke_width=3, stroke_fill=(255,255,255,255))
    _draw_header(d, fs)
    Image.alpha_composite(im, ov).convert("RGB").save(DST)

if __name__ == "__main__":
    main()
    main_gebaeude()
    for n, kind, ap, dist, b in station_links():
        print(f"{n:3} {kind:5} -> {ap:15} {dist:5.0f} m  Richtung {b:5.0f} Grad")
    print("\nVariante Gebäude – Abdeckung der Zonen:")
    for z, frac in zone_coverage().items():
        print(f"  {z:9} {frac*100:5.0f} %")
    for n in BUILDING_STATIONS:
        x, y, c, w, r = antenna_beam(n)
        print(f"  {n}: Richtung {c:5.0f} Grad, Öffnung {w:3.0f} Grad, Reichweite ca. {r:4.0f} m")
