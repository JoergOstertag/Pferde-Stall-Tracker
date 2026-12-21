# Anforderungen und Phase 1

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

## 1. Anforderungen

- Pferde auf der Koppel lokalisieren
- Tag am Pferd: **Batterielaufzeit möglichst mehrere Jahre** (aktiv oder passiv)
- Tag am Pferd: **günstig**, weil Pferde es hin und wieder verlieren
  (Ziel: ca. 5–15 € pro Tag)
- Es dürfen **mehrere Basisstationen** installiert werden
- Genauigkeit: **„Pferd ist in Zone X“ reicht** – keine Meter-Genauigkeit nötig
- **Stationen möglichst an Gebäuden** (Stromversorgung dort einfach, Montage an der Wand)
- Stationen im Feld nur wenn nötig, **möglichst wenige**, und dann **an einem Koppelzaun**
  (mitten in der Koppel ist keine Montage machbar); diese laufen mit Solar + Akku
- Software bevorzugt **ESPHome**

## Phase 1 – erster Versuch

**Ziel:** Nur wissen, **an welchem Standort das Pferd ist**, um es zu holen.
Keine feine Zonenauflösung.

- **5 Standorte** (Vorgabe Nutzer, 2026-12-21):

| Standort | Fläche |
|---|---|
| Garage Süd (Hauptgebäude Süd) | OSM-Gebäude „Liegebereich Garage“, westlich von K12 |
| Heubereich Nord | Hof-Nord, westlich der Reithalle (Futterstationen F5, F6) |
| Heubereich östlich der Halle | K11 (Futterstationen F1–F3) |
| Koppeln Nord | Nordkoppeln K1–K4 (3 Streifen K1–K3 und Ecke K4) |
| Koppeln Ost | K6–K10 |

  K5 und K12 haben keinen eigenen Standort. Die Koppeln sind unter
  [Gelände](../05-gelaende/README.md) beschrieben.
- **Stationen nur an oder in Gebäuden bzw. an Futterstationen** (dort ist Strom).
  Alles andere ist aufwendig. Es gibt keine Feldstation, siehe
  [Stationen → Phase 1](../06-stationen/README.md#phase-1-nur-gebäude).
- Logik: Die Station mit dem stärksten geglätteten Signal bestimmt den Standort
  (in Home Assistant: Bermuda, siehe [ha/](../../../ha/README.md)). Hört keine
  Station den Tag, lautet die Anzeige „nicht gehört“ (Ausritt, Ostende von A oder
  Tag verloren). Als Hinweis dient dann der zuletzt gesehene Standort.
- Geschätzte Abdeckung je Standort (berechnet mit `tools/phase1.py`):

| Standort | Abdeckung |
|---|---|
| Koppeln Nord | 77 % |
| Koppeln Ost | 78 % |
| Heubereich östlich der Halle | 100 % |
| Heubereich Nord | 100 % |
| Garage Süd | 100 % |

Lücken liegen an den äußersten Enden (Nordwiesen ganz im Norden, Ostende von A).
Für „in welche Richtung laufen“ reicht das voraussichtlich. Erst wenn der Test
zeigt, dass es nicht reicht, kommt eine Feldstation am Koppelzaun dazu (P1).

