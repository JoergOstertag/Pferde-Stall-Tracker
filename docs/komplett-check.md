# Komplett-Check

Ausloeser: "mach einen Komplett-Check" (auch "Komplettcheck", "komplett
Check"). Ohne weitere Angabe das ganze Projekt; nennt der Nutzer einen Teil
("... fuer <Teil>"), nur diesen. Claude startet ihn ueber den Skill
`.claude/skills/komplett-check` (liest diese Datei).

Herkunft: uebernommen aus dem Komplett-Check der Fantasy-Datenbank
(Nutzer 2026-11-07: "Mach eine neue Kategorie komplett Check. ... Merke dir
dafür das in diesem komplett-check gehört: Logikcheck. oberflächen-check.
Check ob alles sinnvoll angeordnet ist. Check das nichts ausgebaut worden ist
was schon mal funktioniert hat. Check das in allen startkombinationen die
Sachen zusammenpassen. Die menüstruktur übersichtlich ist. Der Benutzer in
seinen workflows gut geführt wird."), auf alle eigenen Projekte verteilt am
2026-12-24 ("übernehme die infos zum Komplett check in das Projekt. Mache das
für alle meine eigenen Projekte auf GitHub"). Die allgemeinen Teile 0-7 sind
in allen Projekten gleich; was nur dieses Projekt betrifft, steht in Teil 8.

Diese Datei ist die EINE Beschreibung fuer dieses Projekt. Aendert der
Nutzer, was dazugehoert, hier aendern (und im Changelog vermerken).

Rhythmus: nur auf Ansage (globale Regel "Scans ... weniger haeufig").


## 0. Vorbereitung

- `git pull --ff-only`, Arbeitsbaum ansehen (`git status`).
- Letzter Check = juengste Datei in `docs/komplett-check/` (Name = Datum).
  Alles, was seitdem geaendert wurde (`git log --since=<datum> --stat`,
  Changelog), wird besonders genau angesehen. Gibt es noch keinen: die
  letzten 30 Tage.
- Den Check als offenen Punkt in die TODO eintragen und den Zwischenstand
  dort nachfuehren (er ist lang und kann ueber eine Kontext-Zusammenfassung
  gehen). Arbeiten mehrere Sitzungen am Projekt: als "in Arbeit" markieren,
  TODO committen und pushen.


## 1. Logikcheck

- Werkzeuge zuerst: Build ohne Warnungen, Testsuite gruen, Linter (Python:
  `flake8 --select=F`, dazu `ruff`; Skripte ohne Endung als Dateiliste
  mitgeben), Compiler-Warnungen, `shellcheck` fuer Shell-Skripte.
- Danach gezielt lesen: seit dem letzten Check geaenderte Stellen samt
  Aufrufern und Aufgerufenen; Suchliste der globalen Regel "Logik-Check"
  (verdrehte Bedingungen, Off-by-one, verschluckte Exceptions,
  ungepruefte Rueckgabewerte, nicht geschlossene Ressourcen, Kommentar
  vs. Code ...).
- GLEICHES UEBERALL GLEICH: nicht Datei fuer Datei, sondern QUER pruefen.
  Jede Einstellung/Option, die der Nutzer setzen kann: per grep ALLE
  Stellen suchen, die sie lesen, und pruefen, ob sie dort wirkt. Fuer jede
  zentrale Hilfsfunktion greppen, ob Stellen dasselbe noch selbst machen
  (kopierter Block) - zusammenfassen statt jede Kopie zu flicken, und wo
  es geht als Test festhalten, damit es nicht wiederkommt.
- Rechnet es richtig? Stichproben gegen Datenblatt, Spezifikation oder
  Handrechnung.
- Security-Scan nach der globalen Regel gleich mit (Command Injection,
  Deserialisierung, Credentials, TLS, Temp-Dateien ...); kein Secret und
  keine Interna im Repository (globale Regel "Kein Repository auf GitHub
  enthaelt Secrets oder Interna"), auch nicht in der Historie.
- Der Komplett-Check ersetzt den kompletten Logik-Check und den
  Security-Scan: die Datumszeilen "Letzter Logik-Check", "Letzter
  kompletter Logik-Check" und "Letzter Security-Scan" im TODO-Kopf setzen.


## 2. Oberflaechen-Check

Jede Stelle, an der ein Mensch das Projekt bedient oder abliest:
Weboberflaeche, App, Display, serielle Konsole, Kommandozeile mit `--help`/
`--man`, Ausdrucke, Zeichnungen.
- Webseiten/Apps in Chromium headless als Bild, in den Groessen, in denen
  das Projekt benutzt wird (mindestens PC 1280x720 und Handy 390x844).
  Knoepfe fuer den Finger gross genug (44 px), keine waagerechte
  Rollleiste der ganzen Seite, nichts ueberlappt, Konsole ohne Fehler.
  Hier: einzige Weboberflaeche ist das HA-Dashboard (Teil 8); eigene
  Webseiten gibt es nicht.
- Meldungen, Hilfetexte und Beschriftungen: verstaendlich, einheitlich,
  in der Sprache des Projekts; Fehler sagen, was zu tun ist.


## 3. Sinnvoll angeordnet?

- Das Haeufigste oben und ohne Suchen erreichbar; Seltenes und
  Gefaehrliches (Loeschen, Zuruecksetzen, Flashen, Formatieren) abgesetzt
  und mit Rueckfrage; Zusammengehoeriges beieinander.
- Gleiches sieht gleich aus und steht an gleicher Stelle.
- Auch im Code und im Repository: liegt jede Datei dort, wo man sie sucht
  (gemeinsame Werkzeuge an einer Stelle, keine Kopien)?


## 4. Nichts ausgebaut, was schon funktioniert hat

- `git log`/`git diff` seit dem letzten Check: entfernte Funktionen,
  Optionen, Befehle, Knoepfe, Menuepunkte, Seiten; geloeschte Tests oder
  Testfaelle.
- Changelog: jede Bitte des Nutzers seit dem letzten Check - ist das
  Ergebnis noch da und tut es noch? Spaetere Aenderungen ueberschreiben
  gern fruehere Wuensche. Widersprechen sich zwei Wuensche: als Frage in
  die TODO.
- README (Ist-Zustand) gegen den Code: steht dort etwas, das es nicht mehr
  gibt, oder fehlt etwas? Dasselbe fuer jede andere Doku-Datei.
- Ausnahme- und Referenzlisten der Tests: sind sie gewachsen? (Nie
  erweitern, um gruen zu werden.)


## 5. Alle Startkombinationen

In jeder sinnvollen Kombination ansehen, ob die Teile zusammenpassen:
- Plattform: Ubuntu, Cygwin, Windows nativ (globale Regel "Alles
  portabel"); was nur nach Aktenlage portabel ist, ehrlich benennen.
- Zustand: erster Start ohne Config/Daten, normaler Betrieb, nach
  Neustart/Stromausfall, nach Update von einer aelteren Version.
- Konfiguration: Vorgaben, alle Schalter, fehlende/fehlerhafte Werte.
- Rolle/Zugang: wer es benutzt (Nutzer, Admin, nicht angemeldet, anderer
  Rechner).
  Hier: entfaellt weitgehend (keine eigene Anmeldung); HA-Benutzer nur
  im Dashboard.
- Daten: leer, viel, Sonderfaelle.
Passt alles zusammen (gleiche Zahlen, Namen, Zustaende an allen Stellen)?


## 6. Menue- und Bedienstruktur

- Menues, Befehlslisten, Optionen, Konsolenbefehle: doppelte Eintraege
  (DOPPELTES IST EIN LOGIKFEHLER - selbst aufloesen, nicht fragen), tote
  Eintraege, Erreichbares ohne Eintrag, Tiefe, Benennung (was der Nutzer
  sagt, nicht interne Namen), Reihenfolge nach Haeufigkeit.


## 7. Workflows

Die Hauptablaeufe Schritt fuer Schritt durchspielen (Liste in Teil 8) und
je Schritt fragen: Weiss der Nutzer, was als Naechstes kommt? Gibt es einen
Rueckweg? Sagt das Programm, wenn etwas fehlt (statt still nichts zu tun)?
Dazu Einrichten auf einem neuen Rechner nach README.


## 8. Projektspezifisch

Stand laut README: Recherche-/Konzeptphase, noch nichts gebaut oder an
Hardware getestet. Der Check gilt daher vor allem der Doku unter
`docs/recherche/`, den Werkzeugen unter `tools/` und der erzeugten
Home-Assistant-/ESPHome-Konfiguration unter `ha/`.

Werkzeuge (Teil 1):
- `python3 -m unittest discover -s tests` (u. a. Konsistenz der
  Preisquellen-Tabelle, tote Links und Anker, Generator-Ausgaben gleich den
  eingecheckten Dateien).
- HA- und ESPHome-Dateien wie in `ha/README.md`, Abschnitt "Pruefung":
  `python3 -m homeassistant --script check_config -c <testordner>` (Testordner
  im Scratchpad) und `esphome config ha/esphome/pferde-<station>.yaml` fuer
  jede Station.
- Generatoren (`tools/*.py`) neu laufen lassen und danach `git status`
  ansehen: kein Unterschied = eingecheckter Stand ist aktuell.

Oberflaechen (Teil 2):
- Home-Assistant-Dashboard `ha/dashboards/pferde.yaml` (Liste, Lageplan,
  Karte): nur in einem laufenden HA ansehbar; ohne HA in die PRUEFLISTE.
- Erzeugte Plaene und Bilder in `docs/recherche/` (Zonenplan, Koppeln,
  Phase-1-Bereiche, Stationen, Powerline-APs): Beschriftung lesbar, nichts
  ueberlappt, Bild und Zahlen im Text aus derselben Rechnung.
- Die Recherche-Seiten so, wie GitHub sie zeigt: Einstieg ueber
  `docs/recherche/README.md`, jede Unterseite erreichbar, Tabellen auch als
  ASCII lesbar.

Quer pruefen (Teil 1, 4, 5):
- Dieselbe Angabe an allen Stellen: Anzahl Standorte und Stationen,
  Stationsnamen (`tools/phase1.py`, `tools/ha_config.py`,
  `ha/esphome/*.yaml`, `ha/README.md`, README), Kosten Phase 1 (README,
  01-anforderungen, 08-kosten mit Unterseiten); Preise kommen aus
  `docs/recherche/08-kosten/quellen.md` und werden von
  `tools/preise_gesamt.py` uebertragen, nirgends von Hand abgeschrieben.
- Varianten in `tools/ha_config.py`: `NETZ` (WLAN/LAN) und `KOPPEL_BOARD`
  (Olimex/XIAO) - jede erzeugt gueltige Dateien, unzulaessige Kombinationen
  werden abgelehnt.
- Nutzerangaben (Koppeln K1-K12, Nordkoppeln, Planungsregel fuer
  Stationen) aus CHANGES.md stehen noch so in Doku und Werkzeugen.

Hauptablaeufe (Teil 7):
- Nachbauen nach README und `ha/README.md`, Abschnitt "Einrichtung":
  `ha/esphome/secrets.yaml` aus `secrets.yaml.example`, Stationen flashen,
  Bermuda einrichten, Package und Dashboard einbinden, Pferde in
  `ha/pferde.csv` eintragen und neu erzeugen.
- Preise nachziehen: `quellen.md` aendern, `tools/preise_euro.py` und
  `tools/preise_gesamt.py` laufen lassen, Unterseiten pruefen.

Besonderes:
- Oeffentliches Repository: keine Interna (Rechnernamen, interne Adressen,
  echte MACs, SSIDs) in Dateien und Commit-Meldungen;
  `ha/esphome/secrets.yaml` bleibt ignoriert (`git check-ignore -v`).
- Was nur vor Ort oder an Hardware pruefbar ist (Funk, RSSI, Laufzeit der
  Tags, WLAN an der Koppel), in die PRUEFLISTE der TODO.md (Ort: Stall /
  Hardware).


## Ergebnis

- Bericht `docs/komplett-check/<JJJJ-MM-TT>.md`. Er BEGINNT MIT EINER
  ZUSAMMENFASSUNG (wenige Saetze: wichtigste Funde, was behoben ist, was
  offen ist / zu entscheiden); danach je Teil 1-8, was geprueft wurde (auch
  "nichts gefunden"), Befunde mit Datei:Zeile. Bilder nur als Verweis ins
  Scratchpad, nicht committen.
- Eindeutige Fehler (Absturz, falsche Rechnung, toter Link, verlorene
  Funktion) sofort beheben - nach den ueblichen Regeln (Ursache statt
  Symptom, Tests, Changelog, commit und push).
- Alles, was eine Entscheidung braucht (Anordnung, Menue umbauen, Ablauf
  aendern, widersprechende Wuensche), als Frage in die TODO - nicht
  eigenmaechtig umbauen.
- Was ohne Hardware/Geraet/anderen Rechner nicht pruefbar war: in die
  PRUEFLISTE der TODO (gruppiert nach Ort).
- Am Ende dem Nutzer dieselbe Zusammenfassung wie im Bericht.
