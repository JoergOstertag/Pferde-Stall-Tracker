# TODO

Projekt ist in der **Recherchephase**.

## Phase 1 (erster Versuch)
- [ ] Testaufbau mit vorhandenen Teilen ([09-testaufbau](docs/recherche/09-testaufbau/README.md)): Tags bestellen (5 × DX-CP27, 2 × Feasycom FSC-BP108B, 2 × Holyiot), Hof-Stationen HO/HN/GS aufbauen, `TESTAUFBAU` in tools/ha_config.py eintragen
- [ ] DX-CP27 prüfen: bleibt die MAC fest? Kennwort geändert? Intervall 1500 ms einstellbar? Batterie doch wechselbar?
- [ ] Alte TP-Link-Powerline-Adapter prüfen: Standard (HomePlug AV/AV2 oder älter), verbinden sie sich über die Gebäude hinweg?
- [ ] Vorlagen station-esp32c3-wifi.yaml und station-wt32-eth01-lan.yaml auf echter Hardware testen
- [ ] 7 Stationen (N1, N2, OF, ON an Gebäuden; HO, HN an Futterstationen, GS im Liegebereich Garage) aufbauen und mit 1–2 Tags testen
- [ ] Prüfen, ob die 5 Standorte zuverlässig erkannt werden, besonders K11 (HO) gegenüber Koppeln Ost (OF/ON)
- [x] Futterstationen und Hofgebäude aus OSM geladen (tools/osm_hof.py)
- [ ] Hintergrundkarte durch aktuellen OSM-Ausschnitt ersetzen (altes Bild ca. 9 m versetzt); danach RASTER_DX entfernen
- [ ] Nur falls nötig: Feldstation P1 am Koppelzaun ergänzen

## Später
- [ ] Preisrahmen (08-kosten/rahmen.md) schärfen: Kabelwege für Produktiv B vor Ort messen (bisher *Annahme* bis 200 m), Herdengröße für die Tag-Kosten, Schätzungen (Druckausgleich, RJ45-Stecker, Pi-Zubehör, Leistungsaufnahme) durch Angebote/Messungen ersetzen
- [ ] Tag-Befestigung am Halfter finden (bisher nur Hunde-/AirTag-Halter gefunden): vernäht oder genietet, damit keine Knopfzelle herausfällt (giftig, Pferde kauen)

- [ ] KI-Statistik-Hook: in Cloud-Sitzungen fehlt `~/bin/git-push-check.py`, die Auftragstexte stehen deshalb nur als „(geschwaerzt)“ in AI-Statistiken (Zahlen vollständig); siehe TODO dort

- [ ] Versandkosten der konkreten Shops bei Bestellung prüfen (bisher Schätzung je Herkunftsland); Höhe der EU-Bearbeitungsgebühr ab 11/2026 nachtragen
- [ ] Optional: einen Akku-Tag (z. B. Minew MWC01/B8) neben CR2477-Tags testen
- [ ] Bermuda-Startwerte (Max. Radius, RSSI-Offsets der Yagi-Stationen) beim Ablauf-Test einstellen
- [ ] Echte Pferde und Tag-Sensoren in ha/pferde.csv eintragen
- [ ] Preis für Minew E7 nachtragen (Galaxus BE: ca. 26 € nach Rabatt, nicht bestätigt)
- [ ] Zonengrenzen an Luftbild-Streifen/Zäune anpassen (Grenze C/B, Paddock östlich Hof, Gliederung Wiese A)
- [ ] tools/geodaten_holen.py auf einem Rechner mit Internet ausführen und prüfen
- [ ] Zonenplan-Entwurf prüfen: Welche Flächen sind wirklich Koppeln? Zäune/Tore?
- [ ] Stationsstandorte vor Ort festlegen (Feldweg A/B, Hof, Südrand A)
- [ ] Logik für Status „Ausritt / nicht auf der Anlage“ vs. „Tag defekt“
- [ ] Trennung Hof-Nord / Stall per RSSI im Test prüfen
- [ ] Praxistest: Yagi an der Halle Richtung A-Ost/B-Nord/C-Nord – reicht 1M-PHY?
- [ ] Fingerprint-Kalibrierung: mit Tag alle Zonen ablaufen, RSSI aller Stationen aufzeichnen
- [ ] Pfosten an der Trennung A-Mitte/A-Ost für P1 auswählen und erhöhen (ca. 3 m), Abstand zum Elektrozaun
- [x] Nordkoppeln bestätigt: K1–K4 (3 Streifen K1–K3 und Ecke K4)
- [ ] Koppeln K5–K12 bestätigen; ist K7 eine Gasse?
- [ ] Zonenplan/Stationsvarianten (tools/zonenplan.py) im Norden von C/B-Nord/Süd auf K1–K3 umstellen, Kosten (Zonenanzahl) anpassen
- [ ] Zonenplan und Stationsabdeckung auf die echten Koppeln umstellen
- [ ] Funktest Halle → S4 (ca. 350 m): ESP-NOW LR vs. WLAN über Outdoor-AP
- [ ] Prüfen, ob ESPHome den ESP-NOW-Long-Range-Modus unterstützt
- [ ] WLAN-Abdeckung an der Koppel prüfen
- [ ] Entscheidung: Stationen im Intervallbetrieb oder Dauerbetrieb
- [ ] Anzahl Pferde klären (Anzahl Tags)
- [ ] Beim Praxistest prüfen, ob die gekauften Tags mit Bermuda stabil erkannt werden (feste MAC oder iBeacon-UUID? Sendeintervall 10 s einstellbar?), siehe 03-tags „Welche Tags funktionieren mit ESPHome und Bermuda?“
- [ ] Praxistest-Hardware bestellen (2 Tags, 1–2 Stationen); Kandidaten: Olimex ESP32-POE-ISO-EA (Yagi-Stationen), ESP32-C6 mit Platinenantenne (Hof-Stationen)
- [ ] Powerline vorab testen: ein Set an Router-Steckdose und an Gebäude West / Reithalle / Hof-Nord / Garage (gleiches Stromnetz? Zähler?)
- [ ] Klären: Gibt es am Hof schon WLAN, das Futterstation F5 und den Liegebereich Garage erreicht? (dann AP-Hof-Nord/AP-Garage sparen)
- [ ] Klären: Ist die Reithallenwand aus Blech? (dann AP-Halle außen unter das Vordach)
- [ ] Vor Ort: Sensor „WLAN-Signal“ der Koppel-Stationen prüfen (Ziel besser als −75 dBm, Schätzung −48 bis −61 dBm)
- [ ] Später Dauerbetrieb: auf LAN/PoE umstellen (NETZ = "lan" in tools/ha_config.py), Hardware bleibt
- [ ] Testen, ob die Shelly-Firmware fremde BLE-Beacons mit RSSI weitergibt (ohne Umflashen)
- [ ] Stromverbrauch ESP32 (WLAN + BLE-Scan) real messen
- [ ] Energiebilanz Winter berechnen (Panelgröße, Akkukapazität)
- [ ] Testkauf: 2–3 MOKOSmart M2 + einige Billig-Tags (AblueTech/Holyiot CR2477)
- [ ] Preise vor dem Kauf im Shop prüfen: Nachprüfung 2026-12-21 nur über Suchergebnisse (Shopseiten von hier nicht erreichbar); offen u. a. Mouser netto/brutto [59], Anvolan-10-Ah-Variante [12], Walmart MBM01 [2] nicht mehr gefunden
- [ ] Seeed XIAO ESP32C6 (u.FL, ca. 24 € inkl. Versand) oder ESP32-DevKitC WROOM-32U als billigere Koppel-Station statt Olimex EA? Nur WLAN; XIAO-Vorlage fertig (ha/esphome/common/station-xiao-esp32c6-wifi.yaml, KOPPEL_BOARD = "xiao"), auf Hardware testen: schaltet die Antenne um (WLAN-Signal und Bermuda-RSSI mit Schalter „Externe Antenne“ an/aus vergleichen)?
- [ ] AliExpress/Amazon-Preise vor dem Kauf prüfen (Quellen 51–58 aus Suchergebnissen, Shopseiten hier nicht erreichbar); Batterietyp der Holyiot-Tags (CR2032 vs. CR2477) und von Feasycom FSC-BP108B klären
- [ ] Günstigen Beacon (CR2477, Intervall einstellbar) beschaffen und Reichweite mit 1M-PHY am Pferd testen
- [ ] Stromverbrauch des Tags mit Power Profiler messen, tools/tag_laufzeit.py kalibrieren
- [ ] Optional: Eigenbau-Tag (nRF52 + CR2477 + 3D-Druck-Gehäuse) prüfen
- [ ] Prototyp: 1 Beacon + 2 Stationen
- [ ] ESPHome-Konfiguration für Stationen erstellen
- [ ] Home-Assistant-Auswertung (Zonen, Hysterese, „kein Signal“-Alarm)
- [ ] Gehäuse/Halterung für Tag am Halfter (3D-Druck?)
