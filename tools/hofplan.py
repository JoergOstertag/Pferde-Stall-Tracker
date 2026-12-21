"""Hofbereich aus dem Plan des Nutzers (docs/recherche/img/plan-nutzer-hof.png).

Der Nutzer hat am 2026-12-21 einen Ausschnitt aus dem OSM-Editor geschickt. Darin
sind neu eingetragene kleine Gebäude zu sehen, vermutlich die Futterautomaten.
An Gebäuden und Futterstationen gibt es Strom, dort lassen sich Stationen
einfach montieren.

Da OpenStreetMap aus der Arbeitsumgebung nicht erreichbar war, wird der Plan
über zwei Gebäude verortet, die in beiden Karten vorkommen (Reithalle,
Bewegungsstall). Die Umrechnung ist eine Ähnlichkeitstransformation ohne
Drehung (beide Karten genordet), Genauigkeit ca. ±5 Pixel ≈ ±2 m.

Alle Punkte in PLAN-Pixeln (Bild 1131 × 574) werden in die Anzeige-Pixel der
OSM-Karte (2444 px breit, siehe koppeln.py) umgerechnet.
"""

# Passpunkte: (Plan-Pixel, Anzeige-Pixel der OSM-Karte)
# Reithalle Nordwest-Ecke und Nordost-Ecke
TIE_POINTS = [((561.7, 234.3), (841.0, 953.0)),
              ((680.7, 216.0), (975.0, 933.0))]


def _scale():
    (p1, d1), (p2, d2) = TIE_POINTS
    dp = ((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2) ** 0.5
    dd = ((d2[0] - d1[0]) ** 2 + (d2[1] - d1[1]) ** 2) ** 0.5
    return dd / dp


SCALE = _scale()


def plan_to_display(pt):
    """Plan-Pixel -> Anzeige-Pixel der OSM-Karte."""
    (p0, d0) = TIE_POINTS[0]
    return (d0[0] + (pt[0] - p0[0]) * SCALE, d0[1] + (pt[1] - p0[1]) * SCALE)


# Kleine Gebäude aus dem Plan (Mittelpunkt in Plan-Pixeln).
# VERMUTUNG: Das sind die Futterautomaten. Bitte bestätigen.
FEEDERS_PLAN = {
    "F1": (508.5, 279.5),   # nördlich vom Bewegungsstall (Hof-Nord)
    "F2": (469.0, 294.5),   # nordwestlich vom Bewegungsstall
    "F3": (689.0, 290.5),   # Südostecke der Reithalle
    "F4": (708.5, 327.0),   # östlich der Reithalle, in K11
    "F5": (601.0, 366.0),   # Hof zwischen Bewegungsstall und K12
    "F6": (557.5, 388.0),   # Hof östlich vom Bewegungsstall
}
FEEDERS = {k: plan_to_display(v) for k, v in FEEDERS_PLAN.items()}

# Südlicher Abschnitt des Bewegungsstalls (Unterstände westlich von K12),
# vom Nutzer "Garage Süd (Hauptgebäude Süd)" genannt. Ecken in Plan-Pixeln.
GARAGE_SUED_PLAN = [(481.7, 383.3), (535.0, 376.7), (540.7, 420.0), (489.3, 429.0)]
GARAGE_SUED = [plan_to_display(p) for p in GARAGE_SUED_PLAN]

# Kontrollpunkte zur Prüfung der Verortung (Plan -> erwartete Anzeige-Pixel)
CHECK_POINTS = [
    ((691.7, 281.7), (986.0, 1009.0)),   # Reithalle Südost-Ecke
    ((469.3, 305.0), (740.0, 1033.0)),   # Bewegungsstall Nordwest-Ecke
]
