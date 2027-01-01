# CHANGES

## 2027-01-01
- Historie neu geschrieben (Nutzer: "Aus pferdestall Trecker bitte alle internas entfernen und Historie neu schreiben"): Autor und Committer aller 41 Commits auf die GitHub-noreply-Adresse, drei Claude-Session-Zeilen aus Commit-Meldungen entfernt. Dateiinhalte unverändert (Baum von main vorher = nachher); die Koordinaten bleiben, sie stammen aus OpenStreetMap und anderen öffentlichen Quellen (Nutzer 2027-01-01). Alle Commit-IDs sind neu.
- .push-check-erlaubt: die Fehlalarme beim Netznamen (Shopnamen, Funkstandard) auch unter den früheren Pfaden docs/recherche-ortungstechnik.md und docs/recherche/03-tags/README.md.

## 2026-12-28
- Testaufbau mit vorhandenen Teilen (docs/recherche/09-testaufbau): Hof-Stationen zuerst (am Gebäude Strom und WLAN am einfachsten), Mini-PC mit Home Assistant/ESPHome/Bermuda, Boards ESP32-C3/C6/WT32-ETH01, Netz in der Reihenfolge vorhandenes WLAN → alte Powerline-Adapter → WLAN-Stick als AP (nicht mit Home Assistant OS), Hinweise zu Verteilerdosen.
- Tag DX-CP27 bewertet: für den Test geeignet (IP67, ca. 2 €), für Dauerbetrieb zu kurze Laufzeit (CR2032, Intervall höchstens 1,5 s, Batterie vermutlich nicht wechselbar); Kaufvorschlag für den Test ca. 95–100 €. Preisquellen 73–75, Zeile in der Tag-Übersicht.
- Neue ESPHome-Vorlagen station-esp32c3-wifi.yaml (Sendeleistung für schwache SuperMini-Antennen einstellbar) und station-wt32-eth01-lan.yaml (LAN8720, Takt GPIO0, PHY 1, Versorgung GPIO16), beide mit `esphome config` (ESPHome 2026.12.2) geprüft.
- tools/ha_config.py: `TESTAUFBAU` legt Board und Netz je Station fest (Vorgabe leer = unverändert), `EXTERNE_ANTENNE` nennt die Boards für Yagi/Panel; Tests dazu.
- Preisrahmen recherchiert: neue Seite docs/recherche/08-kosten/rahmen.md mit jedem Teil in vier Stufen (erster Test, Phase 1, Produktiv A mit Powerline, Produktiv B mit LAN/PoE), Tags je Pferd und Stromkosten, alles inkl. Versand/Zoll. Ergebnis ohne Tags: Test ca. 205–235 €, Phase 1 ca. 575–665 €, Produktiv A ca. 640–760 €, Produktiv B ca. 1035–1180 €, dazu Home Assistant 130–150 € (Raspberry Pi) bzw. 275 € (Green + USV).
- Neue Preisquellen 65–72 (Home Assistant Green, Raspberry Pi 5, Mini-PC N100, PoE-Switch TL-SG1008P, Cat7-Außenkabel, Kabelschutzrohr, Überspannungsschutz ETH-SP-G2, USV APC BX750MI-GR).
- Neues Werkzeug tools/preisrahmen.py rechnet die Tabellen aus den Stückpreisen der Preisquellen (Mengen je Stufe im Skript, Versand einmal je Bestellung); tools/preise_gesamt.py ruft es am Ende auf. Tests: tests/test_preisrahmen.py (Rechnung, Summen, Seite aktuell, Laufzeit).
- Korrektur 08-kosten/README: erster Versuch ca. 205–235 € statt 150–200 € (Yagi, Adapterkabel und Gehäuse fehlten).

## 2026-12-27
- Stop-Hook `.claude/hooks/ai-statistik.sh` (in `.claude/settings.json`): aktualisiert nach jedem Auftrag die KI-Statistik (Zeiten, Dauern, Werkzeuge, Kosten) im privaten Repository AI-Statistiken über dessen `tools/aktualisieren.sh`; läuft losgelöst im Hintergrund, kehrt nach ca. 10 ms zurück, Exit-Code immer 0; Test `tests/test_ai_statistik_hook.py`

## 2026-12-24 13:24
- Komplett-Check eingerichtet: `docs/komplett-check.md` (allgemeiner Kern Teile 0-7, Teil 8 für dieses Projekt: Tests, HA/ESPHome-Prüfung, Pläne, gleiche Zahlen an allen Stellen, Nachbau-Ablauf) und Skill `.claude/skills/komplett-check`; Abschnitt in README.md; Bericht künftig nach `docs/komplett-check/`. Prompt: "übernehme die infos zum Komplett check in das Projekt. Mache das für alle meine eigenen Projekte auf GitHub"

## 2026-12-21
- 03-tags: Recherche, welche BLE-Tags mit ESPHome/Bermuda bekanntermaßen funktionieren (Holyiot nRF52810, Blue Charm BC04P/BC08, Feasycom, RuuviTag; ungeeignet: Nutale, AirTag/Tile/SmartTag) und worauf es ankommt (feste MAC oder iBeacon-Kennung)
- Alle 63 Preisquellen nachgeprüft (nur Suchergebnisse, Shopseiten nicht erreichbar): neue Preise für [8], [9], [11], [12] (jetzt Einzelpreise statt gemeinsamer Spanne), [24], [26], [27], [28], [32] (Shelly 1 Gen3 13,99 €), [33], [45], [50], [59] (netto), [62] (Seeed-Shop), neu [64] XIAO ESP32C6 aus NL; ausverkauft [5], [21], [24]; Phase 1 jetzt ca. 555–660 € ohne Tags
- Ursache veralteter Preise auf den Unterseiten behoben: tools/preise_gesamt.py übernimmt Preis und Gesamtpreis jetzt automatisch aus quellen.md in ESP-Boards und Zubehör (vorher von Hand abgeschrieben), Test
- ESPHome-Vorlage für Seeed XIAO ESP32C6 als billigere Koppel-Station (ha/esphome/common/station-xiao-esp32c6-wifi.yaml): HF-Umschalter an (GPIO3 LOW), externe u.FL-Antenne (GPIO14 HIGH) beim Start, Schalter „Externe Antenne“ in HA; Auswahl in tools/ha_config.py mit KOPPEL_BOARD (Standard weiter Olimex), XIAO mit LAN wird abgelehnt; mit esphome config 2026.12 geprüft, Tests
- Kostenrecherche neu gegliedert: 08-kosten/README.md ist jetzt eine kurze Übersicht (günstigste Lösung je Teil, Phase-1-Kosten); Details auf Unterseiten tags/, neu esp-boards/ (Boards nach Antenne: Hof-Stationen mit Platinenantenne, Koppel-Stationen mit u.FL, Empfehlung Phase 1), esp-boards/fertiggeraete.md (verschoben aus 06-stationen), neu zubehoer/ (Antennen, Strom, Gehäuse, Netzwerk) und neu quellen.md (alle Preisquellen mit Rechenregeln); Tabellen der Unterseiten mit Spalte „Gesamt ca. inkl. Versand/Zoll“ und danach sortiert
- Neue Preisquellen 59–63 (ESP32-C6-DevKitC-1, Waveshare ESP32-C6 Mini, ESP32-C6 SuperMini, Seeed XIAO ESP32C6 mit u.FL, ESP32-DevKitC WROOM-32U mit u.FL); Phase 1: 3 × C6 ca. 28–32 € statt Schätzung, Summe ohne Tags ca. 555–690 €
- Werkzeuge (preise_euro, preise_gesamt, kosten_tabellen) arbeiten auf allen Dateien in 08-kosten/ bzw. quellen.md; Link-Test prüft jetzt auch Anker (GitHub-Schreibweise); neuer Test: Gesamtpreise der Unterseiten passen zu den Preisquellen
- Marktübersicht der Tags (Knopfzellen- und Akku-Tags, Kaufempfehlung) von 03-tags nach docs/recherche/08-kosten/tags/README.md verschoben; 03-tags behält Batterielaufzeit, Akku-Bewertung und passive Alternativen; Werkzeuge, Tests und Links angepasst; neuer Test tests/test_links.py prüft alle relativen Links
- Tag-Tabellen in 03-tags (Marktübersicht, wiederaufladbare Tags) nach günstigstem Euro-Preis sortiert; tools/kosten_tabellen.py sortiert jetzt beide Dokumente, nur Tabellen mit Preisspalte, wertet bei mehreren Angeboten das günstigste; tools/preise_euro.py sortiert danach mit + Tests
- Kostentabellen überarbeitet: jede Kategorie nur einmal (Tags, Eigenbau-Tag, ESP32-Boards, Fertiggeräte 230 V/Solar, Antennen, Strom, Netzwerk), innerhalb der Kategorien nach Kosten sortiert (Quellen nach Gesamtpreis inkl. Versand/Zoll), Preise ohne Zeilenumbruch; neues tools/kosten_tabellen.py (von tools/preise_gesamt.py aufgerufen) + Tests
- Tag-Preise um AliExpress- und Amazon.de-Angebote ergänzt (Preisquellen 51–58: Holyiot, Feasycom FSC-BP108B, Blue Charm BC04P/BC05, Minew E9), mit Euro und Gesamtpreis inkl. Versand/Zoll; Tag-Marktübersicht (03-tags) ergänzt
- Erste Versuche ohne LAN-Kabel: Koppel-Stationen (N1, N2, OF, ON) über WLAN mit USB-Netzteil an 230 V (neues ESPHome-Paket station-olimex-wifi.yaml, gleiche Olimex-Platine, LAN/PoE später über NETZ in tools/ha_config.py); 4 Powerline-WLAN-APs (AP-West, AP-Halle, AP-Hof-Nord, AP-Garage) in tools/phase1.py mit Abstand, Winkel zur Richtantenne und geschätztem WLAN-Pegel, im Plan eingezeichnet, Tests
- Fehler behoben: Die WLAN-Stationen hatten scan window 30 ms von 320 ms fest eingestellt und hörten damit nur ca. 9 % der Zeit. Jetzt gilt die ESPHome-Vorgabe (window = interval mit WLAN-Koexistenz), mit esphome config 2026.12 geprüft, Test verhindert Rückfall
- Kosten: Phase 1 ohne LAN-Kabel (ca. 550–695 € ohne Tags), Preisquellen 45–50 (Powerline-Sets, Olimex EA, USB-Netzteil)
- ha/README.md: veraltete Angaben korrigiert (7 statt 5 Stationen, Sensor „… Standort“)
- Nordkoppeln sind jetzt K1–K4: K4 gehört laut Nutzer zu den Nordkoppeln (tools/koppeln.py NORD_KOPPELN = 3 Streifen NORD_STREIFEN + K4), Plan und HA-Config neu erzeugt, Doku und Tests angepasst
- Preisquellen: Spalte „Gesamt ca. inkl. Versand/Zoll“ (Versand je Herkunft, seit 1.7.2026 3 € Zoll je Warenart, 19 % EUSt, Bearbeitungsgebühr), berechnet mit tools/preise_gesamt.py + Tests
- Futterstationen und Hofgebäude aus OpenStreetMap geladen (tools/osm_hof.py, osm-hof.json); Stationen HO/HN an echten Futterstationen, GS im „Liegebereich Garage“, Wandstationen an der OSM-Reithalle; Versatz des alten Kartenbilds (ca. 9 m) erkannt und korrigiert; Abdeckungsraster für kleine Flächen verfeinert
- Recherche wiederaufladbare wasserdichte Tags mit Laufzeitschätzung und Bewertung (03-tags)
- Phase 1 auf 5 Standorte des Nutzers umgestellt (Garage Süd, Heubereich Nord, Heubereich östlich der Halle, Koppeln Nord, Koppeln Ost); 7 Stationen nur an Gebäuden/Futterautomaten; Hof-Stationen mit ESP32-C6 und Platinenantenne, Koppeln mit Yagi/Panel; Plan des Nutzers verortet (tools/hofplan.py); HA-Sensoren heißen jetzt „… Standort“
- Alle Fremdwährungspreise zusätzlich in Euro (tools/preise_euro.py, Test stellt das dauerhaft sicher)
- Home-Assistant-Konfiguration Phase 1 (ha/): Bermuda-Einrichtung, Package mit Zonen und Sensor je Pferd (Bereich, „nicht gehört“, zuletzt, Koordinaten), Dashboard mit Liste, Lageplan und OSM-Karte, ESPHome-Stationen (Olimex PoE, Bluetooth-Proxy); erzeugt mit tools/ha_config.py + Tests; mit check_config, esphome config und Live-Test in HA geprüft
- Recherche fertige ESP32-Stationen mit Gehäuse: 230 V (Shelly, Olimex PoE) und Solar mit Panel/Akku (SN1, Heltec, LILYGO, RAK), mit Preisen und Bestelllinks (06-stationen/fertiggeraete.md, Preisquellen 29–44)
- Nordwiese: 3 Nordkoppeln K1–K3 und Ecke K4 vom Nutzer bestätigt (tools/koppeln.py NORD_KOPPELN/CONFIRMED, Plan neu erzeugt, Tests); alte C/B-Nord/Süd-Teilung als veraltet markiert
- Kosten: Quellen zu den Preisen als Tabelle (Produkt, Preis, Einheit, Händler, Link) + Konsistenztest tests/test_kosten_quellen.py
- Phase 1 definiert: 4 grobe Bereiche, 5 Stationen nur an Gebäuden (tools/phase1.py + Tests, Plan phase1-bereiche.png)
- Recherche nach Themen in Unterverzeichnisse 01–08 aufgeteilt, Index docs/recherche/README.md, Quellen in quellen.md

## 2026-12-20
- Zaun-Eckpunkte des Nutzers (zaunpunkte.csv) eingetragen, Koppeln K1–K12 abgeleitet (tools/koppeln.py, Plan koppeln-zaunpunkte.png) + Tests
- Planungsregel festgehalten: Stationen an Gebäuden, im Feld möglichst wenige und nur an Koppelzäunen; P2 entfällt, nur noch eine Feldstation (P1)
- Pfostenstationen P1/P2 an Koppeltrennungen lt. Luftbild (L1–L5 im Plan); Widerspruch Grenze C/B dokumentiert
- Abschnitt 4.4 Panelgröße für Tagbetrieb
- Variante „Gebäude + Zaunpfosten“: Stationen an Gebäudewänden mit Richtantennen, Pfostenstation P1 für A-Ost; Abdeckungsberechnung, Funkbudget (tools/funkbudget.py), Plan zonenplan-gebaeude.png
- Solarstationen nur noch an Zaunpfosten am Koppelrand
- Recherche nach docs/recherche/ verschoben; Lage/Kartenlinks in eigene Datei lage.md ausgelagert
- Marktübersicht wasserdichte BLE-Tags (Preis, Laufzeit, Bezugsquelle)
- Abschnitt Datenverbindung: Basis-APs auf dem Hallendach, Abstände/Richtungen, Reichweiten, Fresnel-Zone, ESP-NOW-Alternative; APs im Zonenplan; Tests für Geometrie
- Stationen an Gebäuden mit Netzstrom (S1, S7, S9), S8 entfällt; Option Richtantennen; Kosten angepasst
- Links zum Gelände in vielen Karten-/Geodiensten (README und Recherche)
- Recherche auf lange Tag-Laufzeit (mehrere Jahre) und günstige Tags ausgerichtet: 1M-PHY, 10 s Intervall, CR2477, passive Alternativen bewertet
- tools/tag_laufzeit.py (Laufzeitschätzung) + Tests
- Preisrecherche (Tags, Stationen, Solar, Akku, Outdoor-AP) und grobe Gesamtkosten ergänzt
- Auswertung amtlicher Geodaten (Luftbild DOP20, Flurstücke, Relief) dokumentiert; Größen korrigiert
- tools/geodaten_holen.py zum Laden der Geodaten (CC BY 4.0) + Tests
- Hof-Nord korrigiert: nur westlich der Halle, Streifen nördlich der Halle ist Weg
- Koppel C in C-Nord und C-Süd geteilt, Station S8 ergänzt
- Repository angelegt
- Recherche zu Ortungstechniken (GPS/LoRaWAN, BLE, UWB, LoRa-TDoA) dokumentiert
- Zonenplan: Koppel C (West), Hof-Nord, Stall und Ausschlussbereich (westlicher Hof) ergänzt; Stationen S6, S7
- Skript tools/zonenplan.py zum Erzeugen des Plans
- OSM-Karte des Geländes und erster Zonen-/Stationsplan (Entwurf) ergänzt
- Recherche zu ESPHome-fähigen Solar-ESP32-Boards und Energiebedarf der Stationen
