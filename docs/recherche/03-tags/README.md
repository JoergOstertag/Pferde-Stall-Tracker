# Tag am Pferd: Batterielaufzeit und Bauart

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

Welche Tags es zu kaufen gibt, mit Preisen und Kaufempfehlung: [Marktübersicht Tags](../08-kosten/tags/README.md).

### Batterielaufzeit des Tags (Schätzung)

> ⚠️ **SCHÄTZUNG:** Berechnet mit [`tools/tag_laufzeit.py`](../../../tools/tag_laufzeit.py).
> Annahmen: ca. 15 µC pro Advertising-Event bei 1M-PHY, ca. 8 × so viel bei
> Coded PHY, 2 µA Ruhestrom, 70 % nutzbare Kapazität (Winterkälte), höchstens
> 10 Jahre wegen Zellalterung. Die Werte sind abgeleitet aus Messberichten im
> Nordic-Forum, nicht selbst gemessen. Vor der Serie mit einem Power Profiler nachmessen.

| Batterie | PHY | Intervall | mittlerer Strom | Laufzeit ca. |
|---|---|---|---|---|
| CR2032 | 1M | 2 s | 9.5 µA | 1.9 Jahre |
| CR2032 | 1M | 5 s | 5.0 µA | 3.5 Jahre |
| CR2032 | 1M | 10 s | 3.5 µA | 5.0 Jahre |
| CR2032 | 1M | 30 s | 2.5 µA | 7.0 Jahre |
| CR2032 | coded | 2 s | 62.0 µA | 0.3 Jahre |
| CR2032 | coded | 5 s | 26.0 µA | 0.7 Jahre |
| CR2032 | coded | 10 s | 14.0 µA | 1.3 Jahre |
| CR2032 | coded | 30 s | 6.0 µA | 2.9 Jahre |
| CR2477 | 1M | 2 s | 9.5 µA | 8.4 Jahre |
| CR2477 | 1M | 5 s | 5.0 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | 1M | 10 s | 3.5 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | 1M | 30 s | 2.5 µA | 10.0 Jahre (Grenze Zellalterung) |
| CR2477 | coded | 2 s | 62.0 µA | 1.3 Jahre |
| CR2477 | coded | 5 s | 26.0 µA | 3.1 Jahre |
| CR2477 | coded | 10 s | 14.0 µA | 5.7 Jahre |
| CR2477 | coded | 30 s | 6.0 µA | 10.0 Jahre (Grenze Zellalterung) |

**Folgerung:** Mehrere Jahre sind realistisch mit **1M-PHY und 10 s Intervall**,
schon mit CR2032. Mit CR2477 reicht es bis an die Grenze der Zellalterung.
Coded PHY kommt nur mit CR2477 und ≥ 10 s Intervall auf mehrere Jahre.

**Passive Alternativen (ohne Batterie):** Passives UHF-RFID kostet unter 1 € pro
Tag und braucht keine Batterie. Gelesen wird aber nur an festen Lesepunkten in
wenigen Metern Abstand, z. B. an Toren. Das zeigt den Wechsel zwischen Koppeln,
aber nicht, wo das Pferd in einer großen Koppel steht. Für das Ziel „nicht alles
ablaufen“ ist das zu wenig. Der Pflicht-Transponder der Pferde (LF, 134,2 kHz)
lässt sich nur auf wenige Zentimeter lesen.

### Wiederaufladbare wasserdichte Tags

> Recherche 2026-12-21, Herstellerangaben, nicht getestet.

Es gibt sie, aber nur wenige. Meist sind es Armbänder oder Ausweiskarten für
Personen, die per USB-Clip oder Magnet geladen werden. Produkte mit Preisen: [Marktübersicht → Wiederaufladbare Tags](../08-kosten/tags/README.md#wiederaufladbare-wasserdichte-tags).

**Laufzeit mit Akku** (geschätzt mit [`tools/tag_laufzeit.py`](../../../tools/tag_laufzeit.py),
1M-PHY, 8 µA Ruhestrom wegen Lade- und Schutzschaltung, 70 % nutzbar,
wegen Selbstentladung höchstens 2 Jahre angesetzt):

| Akku | Sendeintervall 1 s | Sendeintervall 10 s |
|---|---|---|
| 100 mAh | ca. 4 Monate | ca. 10 Monate |
| 270–320 mAh | ca. 11–13 Monate | ca. 2 Jahre (begrenzt durch Selbstentladung) |
| zum Vergleich: CR2477 (1000 mAh, nicht ladbar) | | bis 10 Jahre |

**Bewertung für Pferde:**
- **Nachteil:** Zum Laden muss der Tag vom Halfter ab. Bei mehreren Pferden
  heißt das regelmäßiges Einsammeln. Lithium-Akkus dürfen unter 0 °C nicht geladen
  werden, im Winter also nur drinnen. Akkus altern auch, wenn man sie nicht benutzt.
- **Vorteil:** Kein Batteriewechsel, und Ladestand sowie Laden sind einfach.
- **Empfehlung:** Für Phase 1 bleibt ein **CR2477-Tag mit 10 s Sendeintervall**
  besser: mehrere Jahre ohne Eingriff, und der Batteriewechsel kostet ca. 1–2 €.
  Ein Akku-Tag lohnt sich nur, wenn man ihn ohnehin regelmäßig abnimmt,
  z. B. Halfter nur beim Weidegang.
