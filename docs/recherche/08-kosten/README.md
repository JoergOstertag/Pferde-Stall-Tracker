# Preise und Kosten

> ⚠️ **STATUS: RECHERCHE / KONZEPTPHASE** – nichts gebaut oder getestet, Zahlen sind Richtwerte. Stand: 2026-12-21.

> ⚠️ **RICHTWERTE:** Preise von Shop- und Newsseiten (Recherche 2026-12-20/21),
> teils aus Suchergebnissen. Preise schwanken, vor dem Kauf prüfen. Mit *Schätzung*
> markierte Werte habe ich ohne konkrete Fundstelle angesetzt.

## Aufbau

| Seite | Inhalt |
|---|---|
| [Tags](tags/README.md) | Tags für das Pferd (Knopfzelle und Akku), Kaufempfehlung |
| [ESP-Boards](esp-boards/README.md) | ESP32-Boards für die Stationen, Auswahl nach Antenne und Netz |
| [Fertige Stationen](esp-boards/fertiggeraete.md) | Geräte mit Gehäuse: 230 V (Shelly, Olimex) und Solar (SN1, Heltec …) |
| [Zubehör](zubehoer/README.md) | Antennen, Strom (Netzteil, Solar, Akku), Gehäuse, Netzwerk (Powerline, Outdoor-AP) |
| [Preisrahmen](rahmen.md) | jedes Teil je Stufe: erster Test, Phase 1, Produktivbetrieb (Powerline oder LAN/PoE), Tags je Pferd, Stromkosten |
| [Preisquellen](quellen.md) | alle Quellen [n] mit Link, Gesamtpreis inkl. Versand und Zoll, Rechenregeln |

Alle Tabellen sind nach Kosten aufsteigend sortiert, Preise brechen nicht um
(Tabellen dafür breiter, auf GitHub seitlich scrollen). Gesamtpreise
**inkl. Versand und Zoll** stehen in den [Preisquellen](quellen.md).

## Auf einen Blick: günstigste passende Lösung je Teil

| Teil | Empfehlung | Preis ca. | Gesamt ca. inkl. Versand/Zoll | Details |
|---|---|---|---|---|
| Tag am Pferd | billiger CR2477-Tag (IP67) aus China, 10 Stück in einer Sendung | 4–⁠8 € | ca. 6–⁠10 € je Stück | [Tags](tags/README.md) |
| USB-Netzteil 5 V | Markennetzteil | 7,50–⁠8,95 € | 12–⁠14 € | [Zubehör](zubehoer/README.md) |
| Gehäuse IP66 | Sonoff R2 Box | 6,90 € | 12 € | [Zubehör](zubehoer/README.md) |
| Hof-Station (Platinenantenne) | ESP32-C6-Board | 6,75–⁠8,90 € | 14–⁠15 € | [ESP-Boards](esp-boards/README.md) |
| Richtantenne | Yagi 2,4 GHz, ca. 14 dBi | 29,90–⁠47,61 € | 35–⁠53 € | [Zubehör](zubehoer/README.md) |
| Koppel-Station (Antennenanschluss) | Olimex ESP32-POE-ISO-EA | 32,65 € | 41 € | [ESP-Boards](esp-boards/README.md) |
| Netzwerk ohne Kabel | Powerline-Set mit 2 WLAN-APs | ab 79,99 € | 85 € | [Zubehör](zubehoer/README.md) |

## Phase 1: erste Versuche ohne LAN-Kabel (Schätzung)

Annahme: die 7 Phase-1-Stationen ([Stationen](../06-stationen/README.md)) mit
Strom aus vorhandenen 230-V-Steckdosen an den Gebäuden und WLAN über
**4 Powerline-WLAN-APs** (AP-West, AP-Halle, AP-Hof-Nord, AP-Garage). Preise
inkl. Versand ([Preisquellen](quellen.md)), alles grob.

| Posten | Preis ca. |
|---|---|
| 3 × ESP32-C6-Board (HO, HN, GS), eine Bestellung | ca. 28–⁠32 € [59][60][61] |
| 7 × Gehäuse IP65/IP66 mit Kabelverschraubung | ca. 50–⁠60 € [34] |
| 7 × USB-Netzteil 5 V | ca. 58–⁠68 € [50] |
| 3 × Yagi + 1 × Panel-Antenne mit Adapterkabel | ca. 115–⁠185 € [27][28] |
| 4 × Olimex ESP32-POE-ISO-EA (N1, N2, OF, ON), eine Bestellung | ca. 140 € [49] |
| 2 × Powerline-Set mit 2 WLAN-APs (= 4 APs, 2 Basen, eine davon Reserve) | ca. 165–⁠175 € [46] |
| **Summe ohne Tags** | **ca. 555–660 €** |

Gibt es am Hof schon WLAN, das HN und GS erreicht, fallen AP-Hof-Nord und
AP-Garage weg (dann reicht ein Set mit 2 APs, ca. 80–90 €). Für einen ersten
Versuch mit **einer** Koppel-Station und **einer** Hof-Station genügt ein Set
mit einem AP: zusammen ca. 205–235 € ohne Tags und ohne Home-Assistant-Rechner
(früher hier 150–200 €, da fehlten Yagi, Adapterkabel und Gehäuse). Jedes Teil
je Stufe bis zum Produktivbetrieb: [Preisrahmen](rahmen.md).

## Ältere Varianten (Solarstationen, Zaunpfosten)

Vor der Vorgabe „alles an Gebäuden“ geplant, zum Vergleich:

<details>
<summary>Grobe Gesamtkosten mit Solarstationen und Variante Gebäude + Zaunpfosten</summary>

Annahme: 9 Zonen, 8 Stationen (S1, S7, S9 mit Netzstrom an Gebäuden, 5 mit Solar), 2 × CPE210.
Mit Richtantennen an den Gebäuden statt Solarstationen wird es deutlich günstiger
(je Richtung ca. 25–45 €: ESP32 mit Antennenanschluss + 2,4-GHz-Richtantenne, *Schätzung*).
Wegen 1M-PHY am Tag ggf. 1–3 weitere Solarstationen (je ca. 60–120 €).

| Posten | Variante Dauerbetrieb | Variante Intervallbetrieb |
|---|---|---|
| **Je Stück** |  |  |
| Solarstation je Stück | ca. 100–⁠120 € (ESP32 + 30-W-Modul + Regler + LiFePO4 + Gehäuse) | ca. 60–⁠80 € (PowerFeather + kleines Panel + 18650 + Gehäuse) |
| **Anlage** |  |  |
| 3 Netzstationen an Gebäuden (S1, S7, S9; ESP32 + Netzteil + Gehäuse) | ca. 60–⁠90 € | ca. 60–⁠90 € |
| 2 × Outdoor-AP CPE210 | ca. 80–⁠90 € | ca. 80–⁠90 € |
| 5 Solarstationen (S2–S6) | ca. 500–⁠600 € | ca. 300–⁠400 € |
| **Summe ohne Tags** | **ca. 640–780 €** | **ca. 440–580 €** |
| **Zusätzlich je Pferd** |  |  |
| Tag je Pferd (Empfehlung: billiger Beacon oder Eigenbau) | ca. 5–⁠15 € | ca. 5–⁠15 € |

**Variante „Gebäude + Zaunpfosten“** ([Stationen](../06-stationen/README.md)), Schätzung:

| Posten | Preis ca. |
|---|---|
| **Einzelteile je Station** |  |
| Panel-Antenne 9 dBi / Rundstrahler 5 dBi + Adapterkabel | ca. 10–⁠25 € (*Schätzung*) |
| ESP32-S3 mit u.FL-Anschluss (z. B. TinyS3/FeatherS3) | 13,22 € netto [26] |
| Netzteil, Gehäuse, Halterung je Station | ca. 15 € (*Schätzung*) |
| Yagi 2,4 GHz, ca. 14 dBi | ca. 29,90–⁠47,61 € [27][28] |
| **Stationen gesamt** |  |
| 1 × Solarstation am Koppelzaun (P1) | ca. 60–⁠120 € |
| 2 × Rundstrahl-Station (G2, G8) | ca. 70–⁠90 € |
| 3 × Panel-Station (G4, G6, G7) | ca. 120–⁠165 € |
| 3 × Yagi-Station (G1, G3, G5) | ca. 180–⁠240 € |
| **Summe ohne Tags** | **ca. 430–615 €** (keine Outdoor-APs nötig) |

Am meisten sparen lässt sich bei der Stromversorgung der Stationen. Ein
Praxistest mit 1–2 Stationen (ca. 50–150 €) klärt, ob der Intervallbetrieb reicht.

</details>
