# Auswertung amtlicher Geodaten

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


> ⚠️ **RECHERCHE:** Interpretation eines Luftbilds mit unbekanntem Aufnahmedatum.
> Linien im Gras können Zäune sein, aber auch Mäh- oder Weidegrenzen. Vor Ort bestätigen.

Daten: Bayerische Vermessungsverwaltung – www.geodaten.bayern.de (CC BY 4.0).
Die Bilder liegen nicht im Repo. Mit [`tools/geodaten_holen.py`](../../../tools/geodaten_holen.py)
lassen sie sich lokal laden: DOP20, ALKIS-Parzellarkarte, Relief, Höhenlinien und eine Überlagerung.
Ausschnitt: lon 11.9515–11.9660, lat 48.2190–48.2250, 2000 × 1242 px (ca. 0,54 m/px).

### Beobachtungen

| # | Beobachtung | Lage (ca.) | Bedeutung für Zonen |
|---|---|---|---|
| 1 | Nordwiese in zwei Längsstreifen geteilt (Grenze N–S) | lon ≈ 11.9579; Weg 11.9562, Waldrand 11.9588 | wahrscheinlich Grenze C/B, **C ist breiter als im OSM-Entwurf**. Nachtrag: laut Nutzer ist die Nordwiese in **3** Streifen (K1–K3) geteilt, mit Ecke K4 sind es 4 Nordkoppeln, siehe [Gelände](README.md) |
| 2 | In der Nordwiese keine Flurstücksgrenze | – | die Teilung C/B ist nur Bewirtschaftung oder Zaun |
| 3 | Eingezäuntes Rechteck mit Gegenständen direkt östlich vom Hof | lon 11.9581–11.9598, lat 48.2216–48.2222, ca. 125 × 70 m | eigener Paddock / eigene Zone in A-West? |
| 4 | Gerade N–S-Linie in Wiese A | lon ≈ 11.9598 | mögliche Zaun- oder Zonengrenze |
| 5 | Südstreifen von A (ca. 90 m tief) farblich abgesetzt, mit N–S-Linie | Linie bei lon ≈ 11.9585 | mögliche eigene Koppel(n) im Süden |
| 6 | Flurstücksgrenze quer durch A (N–S, leicht schräg) | lon ≈ 11.9602 | Eigentums-/Pachtgrenze, evtl. auch Koppelgrenze |
| 7 | Gelände praktisch eben (alles um die Höhenlinie 510 m) | – | gut für Funk: keine Kuppen, die Stationen abschatten |
| 8 | Relief zeigt rechteckige Kanten zwischen Hof und Wiese A | – | vermutlich Platz/Auslauf-Befestigung |

### Folgerungen

- Der OSM-Zonenplan muss an die Streifen aus dem Luftbild angepasst werden
  (Grenze C/B weiter östlich, ca. 127 m vom Feldweg).
- Wiese A ist im Luftbild feiner gegliedert als im Entwurf. Die Zonen sollten
  den echten Zäunen folgen, damit „Zone X“ auch „Koppel X“ heißt.
- Das ebene Gelände ist gut für die Funkreichweite. Begrenzend sind nur Wald,
  Gebäude und der Pferdekörper selbst.
