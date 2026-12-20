"""Zeichnet den Zonenplan-Entwurf auf die OSM-Karte.

Koordinaten wurden in der skalierten Anzeige (2444 px breit) abgelesen und
werden mit Faktor k auf die Originalgröße (2533 px) umgerechnet.
Alle Polygone sind GROBE SCHÄTZUNGEN (Recherche-/Entwurfsstand).
"""
from PIL import Image, ImageDraw, ImageFont

SRC = "docs/recherche/img/koppel-karte-osm.png"
DST = "docs/recherche/img/zonenplan-entwurf.png"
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
# Netzstrom (Dauerbetrieb möglich), "solar" = autark in der Fläche.
STATIONS = {
    "S1": (1000, 960, "netz"),   # Ostseite Halle -> A-West, B-Süd, Hof-Nord
    "S7": (930, 1080, "netz"),   # Stallgebäude -> Stall, Hof-Nord
    "S9": (650, 975, "netz"),    # Gebäude im westlichen Hofteil -> C-Süd
    "S2": (1000, 280, "solar"),  # B-Nord
    "S6": (660, 190, "solar"),   # C-Nord
    "S3": (1470, 770, "solar"),  # Feldweg -> A-Mitte
    "S4": (1950, 610, "solar"),  # Feldweg -> A-Ost
    "S5": (1390, 1270, "solar"), # Südrand A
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


def main():
    im = Image.open(SRC).convert("RGBA")
    k = im.size[0] / 2444
    sc = lambda pts: [(x*k, y*k) for x, y in pts]
    ov = Image.new("RGBA", im.size, (0,0,0,0)); d = ImageDraw.Draw(ov)
    f, fs, fx = (ImageFont.truetype(FONT, s) for s in (36, 28, 24))
    # Ausschlussbereich schraffiert darstellen
    p = sc(EXCLUDED); d.polygon(p, fill=(60,60,60,110), outline=(0,0,0,255), width=3)
    cx = sum(q[0] for q in p)/len(p); cy = sum(q[1] for q in p)/len(p)
    d.multiline_text((cx-40,cy), "kein Koppelbereich\n(nur Ausritt)", font=fx, fill=(255,255,255,255),
                     anchor="mm", align="center", stroke_width=3, stroke_fill=(0,0,0,255))
    # Abdeckungsfächer der Access Points (halbtransparent)
    for ap, (ax, ay, centre, width, reach) in ACCESS_POINTS.items():
        r = reach / M_PER_PX * k
        cx, cy = ax*k, ay*k
        d.pieslice((cx-r, cy-r, cx+r, cy+r), centre-width/2-90, centre+width/2-90,
                   fill=(255, 200, 0, 35), outline=(200, 140, 0, 200), width=3)
    # Erst alle Flächen, dann alle Beschriftungen (sonst überdeckt eine
    # später gezeichnete Fläche die Beschriftung einer Nachbarzone)
    for name, (poly, col) in ZONES.items():
        d.polygon(sc(poly), fill=col, outline=col[:3]+(255,), width=4)
    for name, (poly, col) in ZONES.items():
        p = sc(poly)
        cx = sum(q[0] for q in p)/len(p); cy = sum(q[1] for q in p)/len(p)
        font = fx if name in ("Hof-Nord",) else f
        d.text((cx,cy), name, font=font, fill=(0,0,0,255), anchor="mm",
               stroke_width=3, stroke_fill=(255,255,255,255))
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
    d.rectangle((1150,20,2300,155), fill=(255,255,255,225))
    d.text((1170,40), "ENTWURF / RECHERCHE – Zonen & Stationen grob geschätzt", font=fs, fill=(180,0,0,255))
    d.text((1170,90), "Maßstab ca. 0,32 m/px (mit Luftbild abgeglichen) – vor Ort prüfen", font=fs, fill=(0,0,0,255))
    Image.alpha_composite(im, ov).convert("RGB").save(DST)

if __name__ == "__main__":
    main()
    for n, kind, ap, dist, b in station_links():
        print(f"{n:3} {kind:5} -> {ap:15} {dist:5.0f} m  Richtung {b:5.0f} Grad")
