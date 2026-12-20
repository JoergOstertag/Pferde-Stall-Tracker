# Gelände, Lage und Koppeln

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.


## Links zu Karten und Geodiensten

Mittelpunkt ca. **48.2220 N / 11.9585 E** (Bewegungsstall Brandt, Harrain,
UTM 32N: E 719731 / N 5345207). Ausdehnung ca. 1 km × 0,6 km.

> Hinweis: Die Links öffnen jeweils den Mittelpunkt des Geländes. Nicht jeder
> Link wurde einzeln geprüft. Zoomstufen und Parameter können sich bei den
> Diensten ändern.

| Dienst | Ansicht | Link |
|---|---|---|
| OpenStreetMap | Karte | https://www.openstreetmap.org/#map=17/48.2220/11.9585 |
| OpenTopoMap | Topografische Karte | https://opentopomap.org/#map=16/48.2220/11.9585 |
| BayernAtlas (amtlich) | Luftbild, Flurkarte zuschaltbar | https://geoportal.bayern.de/bayernatlas/?lang=de&topic=ba&bgLayer=luftbild&E=719731&N=5345207&zoom=12 |
| Google Maps | Satellit | https://www.google.com/maps/@48.2220,11.9585,600m/data=!3m1!1e3 |
| Google Earth (Web) | 3D / Satellit | https://earth.google.com/web/@48.2220,11.9585,510a,800d,35y,0h,0t,0r |
| Apple Maps | Satellit | https://maps.apple.com/?ll=48.2220,11.9585&z=17&t=k |
| Bing Maps | Luftbild | https://www.bing.com/maps?cp=48.2220~11.9585&lvl=17&style=a |
| HERE WeGo | Satellit | https://wego.here.com/?map=48.2220,11.9585,17,satellite |
| Esri Wayback | historische Luftbilder (Zeitvergleich) | https://livingatlas.arcgis.com/wayback/#mapCenter=11.9585%2C48.2220%2C17 |
| Sentinel Hub EO Browser | Satellitenbilder (Copernicus, 10 m) im Zeitverlauf | https://apps.sentinel-hub.com/eo-browser/?lat=48.2220&lng=11.9585&zoom=15 |
| Mapillary | Straßenfotos aus der Community (falls vorhanden) | https://www.mapillary.com/app/?lat=48.2220&lng=11.9585&z=16 |
| GeoHack (Wikimedia) | Sammlung vieler weiterer Kartendienste | https://geohack.toolforge.org/geohack.php?params=48.2220_N_11.9585_E |

Hinweis zur Lizenz: Bilder aus Google, Apple, Bing, HERE und Esri dürfen
**nicht** ins Repo übernommen werden. Sie dienen nur zur Orientierung.
Lizenzfrei nutzbar sind OSM (ODbL) und die Bayern-OpenData (CC BY 4.0), siehe [Geodaten](geodaten.md).

## Koppeln aus den Zaun-Eckpunkten

Eckpunkte: [zaunpunkte.csv](zaunpunkte.csv) (Angabe des Nutzers). Die Verbindung zu Koppeln K1–K12 ist eine Interpretation:

![Koppeln aus Zaun-Eckpunkten](../img/koppeln-zaunpunkte.png)

## Zonenplan (Entwurf, Übersicht)

![Zonenplan Entwurf](../img/zonenplan-entwurf.png)

Variante „Gebäude + Zaunpfosten“ (bevorzugt):

![Zonenplan Variante Gebäude](../img/zonenplan-gebaeude.png)

Details: [Stationen](../06-stationen/README.md), [Geodaten](geodaten.md).

## Ziel und Zonen

> ⚠️ **ENTWURF:** Die Zonen und Stationsstandorte sind grob aus der OSM-Karte
> geschätzt. Welche Flächen tatsächlich Koppeln sind, ist **nicht bestätigt**.
> Maßstab der OSM-Karte: ca. 0,32 m/px (mit dem Luftbild abgeglichen, siehe [Geodaten](geodaten.md)).
> Die Größenangaben unten stammen aus dem Luftbild. Alles vor Ort prüfen.

Ziel: Man soll wissen, in **welchem Teil der Koppel** das Pferd steht, damit
man nicht alle Bereiche ablaufen muss. Minutengenaue Aktualität ist nicht nötig.

Gebiet: Bewegungsstall Brandt, Harrain, ca. 48.2223 N / 11.9590 E
([OSM](https://www.openstreetmap.org/#map=18/48.222337/11.959037))

![Zonenplan Entwurf](../img/zonenplan-entwurf.png)

Originalkarte: [img/koppel-karte-osm.png](../img/koppel-karte-osm.png) (© OpenStreetMap-Mitwirkende, ODbL).
Der Plan wird mit [`tools/zonenplan.py`](../../../tools/zonenplan.py) erzeugt (Polygone dort anpassen,
dann `python3 tools/zonenplan.py` aus dem Repo-Hauptverzeichnis).

### Grobe Abmessungen (geschätzt)

| Fläche | Größe ca. (aus Luftbild) | Bemerkung |
|---|---|---|
| Nordwiese gesamt (Feldweg bis Waldrand) | 200 m × 250 m | **in 3 Nordkoppeln geteilt (K1–K3, vom Nutzer bestätigt)**, Längsstreifen in Nord-Süd-Richtung |
| Nordkoppel K1 (West, am Feldweg) | ca. 2,1 ha | bis Zaun 1–3 |
| Nordkoppel K2 (Mitte) | ca. 1,3 ha | zwischen Zaun 1–3 und 2–4 |
| Nordkoppel K3 (Ost, am Waldrand) | ca. 1,1 ha | Wald im Osten dämpft Funk |
| Ecke K4 (östlich Zaun 5–6, am Waldknick) | ca. 0,16 ha | vom Nutzer bestätigt, keine Nordkoppel |
| Wiese A (östlich, bis zur A 94) | ca. 395 m × 90–160 m | größte Fläche, offen |
| Hof-Nord (westlich der Halle, nördlich des Stallgebäudes) | klein | nördlich der Halle ist nur der Weg, danach die Nordkoppeln |
| Stall (ab Westkante Stallgebäude nach Osten, inkl. Halle) | – | Strom und WLAN vorhanden |
| Westlicher Hofteil | – | **kein Koppelbereich**: dort ist ein Pferd nur auf dem Weg zum/vom Ausritt |

Entfernung Hof → Ostende der Wiese A: ca. 350–400 m.

### Vorgeschlagene Zonen

C-Nord, C-Süd, B-Nord, B-Süd, A-West, A-Mitte, A-Ost, Hof-Nord, Stall (9 Zonen).

> ⚠️ **Veraltet für den Norden:** Die Teilung C/B in Nord/Süd stammt aus dem
> OSM-Entwurf. Tatsächlich ist die Nordwiese in **3 Längsstreifen K1–K3** geteilt
> (vom Nutzer bestätigt). Zonenplan und Stationsvarianten müssen noch darauf
> umgestellt werden (siehe TODO). Phase 1 nutzt bereits K1–K4.

Zusätzlicher Status **„nicht auf der Anlage / Ausritt“**: Der Tag wird von
keiner Station mehr gehört (oder nur schwach von S1/S7 aus Richtung
westlicher Hofteil). Die Zonen-Logik muss das von „Tag defekt / Batterie
leer“ unterscheiden, z. B. über die Dauer oder den letzten Ort (zuletzt im
Stall gesehen → wahrscheinlich Ausritt).

### Koppeln aus den Zaun-Eckpunkten (Angabe des Nutzers)

Der Nutzer hat am 2026-12-20 die Eckpunkte der Zäune angegeben, die die einzelnen
Unterkoppeln trennen ([`zaunpunkte.csv`](zaunpunkte.csv)).

> ⚠️ **INTERPRETATION:** Die Punkte sind gemessen. **Wie sie zu Zäunen verbunden
> sind und welche Koppeln K1–K12 sich daraus ergeben, ist meine Deutung**.
> **Bestätigt** (Nutzer, 2026-12-21): K1, K2, K3 (die 3 Nordkoppeln) und K4
> (mit OSM-Außengrenzen und dem Luftbild abgeglichen). Bitte bestätigen oder korrigieren.
> Gezeichnet mit [`tools/koppeln.py`](../../../tools/koppeln.py).

![Koppeln aus Zaun-Eckpunkten](../img/koppeln-zaunpunkte.png)

**Eckpunkte** (Ost/Nord in Metern relativ zu Punkt 3):

| Nr | Breite | Länge | Ost [m] | Nord [m] |
|---|---|---|---|---|
| 1 | 48.224089 | 11.957072 | -23 | 250 |
| 2 | 48.224037 | 11.957915 | 40 | 245 |
| 3 | 48.221840 | 11.957382 | 0 | 0 |
| 4 | 48.221929 | 11.957962 | 43 | 10 |
| 5 | 48.221980 | 11.958385 | 74 | 16 |
| 6 | 48.222520 | 11.958413 | 76 | 76 |
| 7 | 48.222220 | 11.959714 | 173 | 42 |
| 8 | 48.221646 | 11.959799 | 179 | -22 |
| 9 | 48.221543 | 11.958343 | 71 | -33 |
| 10 | 48.221879 | 11.958036 | 48 | 4 |
| 11 | 48.221373 | 11.959865 | 184 | -52 |
| 12 | 48.221718 | 11.961532 | 308 | -14 |
| 13 | 48.221567 | 11.961677 | 319 | -30 |
| 14 | 48.220795 | 11.959937 | 189 | -116 |
| 15 | 48.220830 | 11.958487 | 82 | -112 |
| 16 | 48.220853 | 11.957489 | 8 | -110 |
| 17 | 48.221012 | 11.957479 | 7 | -92 |
| 18 | 48.221022 | 11.957660 | 21 | -91 |
| 19 | 48.221265 | 11.957650 | 20 | -64 |
| 20 | 48.221329 | 11.958137 | 56 | -57 |
| 21 | 48.221327 | 11.958295 | 68 | -57 |
| 22 | 48.221565 | 11.958282 | 67 | -31 |
| 23 | 48.221626 | 11.958000 | 46 | -24 |

**Vermutete Koppeln und Flächen** (Außengrenzen aus OSM, daher ±10–20 %):

| Koppel | Fläche ca. |
|---|---|
| K1 | 2.06 ha |
| K2 | 1.28 ha |
| K3 | 1.10 ha |
| K4 | 0.16 ha |
| K5 | 0.66 ha |
| K6 | 2.08 ha |
| K7 | 0.32 ha |
| K8 | 0.56 ha |
| K9 | 0.31 ha |
| K10 | 0.67 ha |
| K11 | 0.05 ha |
| K12 | 0.31 ha |

**Beobachtungen und offene Fragen:**
- ✅ **Bestätigt:** Die Nordwiese ist in **3 Nordkoppeln** geteilt, die drei
  Längsstreifen K1 (West), K2 (Mitte) und K3 (Ost), getrennt durch die Zäune 1–3 und 2–4.
  Dazu kommt die kleine Ecke K4 am Waldknick (Zaun 5–6), ebenfalls bestätigt.
  Die alten Namen C/B (mit Nord/Süd-Teilung) passen damit nicht mehr.
- Das eingezäunte Rechteck aus dem Luftbild direkt östlich vom Hof ist **K5**
  (Punkte 10–7–8–9/22–23). Es passt gut zur Beobachtung in [Geodaten](geodaten.md).
- Die Zäune 8–12 und 11–13 laufen fast parallel im Abstand von ca. 30 m.
  → Ist **K7** eine eigene Koppel oder eine Gasse (Trail)?
- Die Punkte 9 und 22 liegen nur ca. 4 m auseinander, ebenso 4 und 10 (ca. 8 m,
  beidseits des Feldwegs). Vermutlich sind das Tor- oder Eckpfosten.
- K11 und K12 liegen am Stall. Gehören sie zum Bewegungsstall (Auslauf)?
- Die Abmessungen aus den Punkten bestätigen den Maßstab der Karte
  (Abgleich am Waldknick, Punkt 6, Abweichung < 25 px ≈ 8 m).

**Folge für die Ortung:** Sobald die Zuordnung bestätigt ist, werden die Zonen
im Zonenplan auf die echten Koppeln K1–K12 umgestellt und die Abdeckung neu berechnet.
