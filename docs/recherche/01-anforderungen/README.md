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

**Ziel:** Nur wissen, **in welchen Bereich man laufen muss**, um sein Pferd zu holen.
Keine feine Zonenauflösung.

- 4 grobe Bereiche: **Nord** (3 Nordkoppeln K1–K3 und Ecke K4, bestätigt), **Ost nah** (K5, K9, K10),
  **Ost fern** (K6–K8), **Stall** (K11, K12). Die Koppeln K1–K12 sind unter
  [Gelände](../05-gelaende/README.md) beschrieben.
- **Nur Stationen an Gebäuden** (Netzstrom), keine Feldstation: N1, N2, OF, ON, ST,
  siehe [Stationen → Phase 1](../06-stationen/README.md#phase-1-nur-gebäude).
- Logik: Die Station mit dem stärksten geglätteten Signal bestimmt den Bereich.
  Hört keine Station den Tag, lautet die Anzeige „unbekannt“ (Ausritt, Ostende von A
  oder Tag verloren). Als Hinweis dient dann der zuletzt gesehene Bereich.
- Geschätzte Abdeckung je Bereich (berechnet mit `tools/phase1.py`):

| Bereich | Abdeckung |
|---|---|
| Nord | 84 % |
| Ost nah | 95 % |
| Ost fern | 74 % |
| Stall | 100 % |

Lücken liegen an den äußersten Enden (Nordwiesen ganz im Norden, Ostende von A).
Für „in welche Richtung laufen“ reicht das voraussichtlich. Erst wenn der Test
zeigt, dass es nicht reicht, kommt eine Feldstation am Koppelzaun dazu (P1).

