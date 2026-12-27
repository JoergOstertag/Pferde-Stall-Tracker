#!/usr/bin/env bash
# Stop-Hook: KI-Statistik im privaten Repository AI-Statistiken aktualisieren.
#
# Claude Code ruft das Skript nach jedem Auftrag auf (Ereignis "Stop") und
# gibt JSON auf stdin mit, darin transcript_path = Sitzungsprotokoll.
# Die eigentliche Arbeit macht tools/aktualisieren.sh im Repository
# AI-Statistiken; dieses Skript sucht nur dessen Klon und startet es
# losgelöst im Hintergrund (setsid), damit Claude nie wartet.
#
# Klon wird gesucht in: $AI_STATISTIK_DIR, ~/../ai-statistiken neben diesem
# Projekt, /home/user/ai-statistiken. Fehlt er, wird einmal geklont; geht
# auch das nicht (kein Zugriff), passiert still nichts.
# Exit-Code ist immer 0: der Hook darf Claude nie aufhalten.
set -u

EINGABE="$(cat)"
PROTOKOLL="$(printf '%s' "$EINGABE" | jq -r '.transcript_path // empty' 2>/dev/null)"
[ -n "$PROTOKOLL" ] || exit 0

PROJEKT="$(cd "$(dirname "$0")/../.." && pwd)"
ZIEL=""
for d in "${AI_STATISTIK_DIR:-}" "$PROJEKT/../ai-statistiken" /home/user/ai-statistiken; do
    if [ -n "$d" ] && [ -x "$d/tools/aktualisieren.sh" ]; then ZIEL="$d"; break; fi
done

# Losgelöst starten: eigene Sitzung, keine Verbindung zu stdin/stdout.
setsid bash -c '
    ziel="$1"; protokoll="$2"; projekt="$3"
    if [ -z "$ziel" ]; then
        ziel="$projekt/../ai-statistiken"
        git clone -q https://github.com/JoergOstertag/AI-Statistiken.git "$ziel" || exit 0
    fi
    exec "$ziel/tools/aktualisieren.sh" "$protokoll"
' _ "$ZIEL" "$PROTOKOLL" "$PROJEKT" </dev/null >/dev/null 2>&1 &
exit 0
