"""Tests für den Stop-Hook .claude/hooks/ai-statistik.sh.

Der Hook darf Claude nie aufhalten: immer Exit-Code 0, keine Ausgabe, kehrt
sofort zurück. Die eigentliche Arbeit (auswerten, committen, pushen) macht
tools/aktualisieren.sh im Repository AI-Statistiken, mit eigenen Tests dort.
Hier wird statt AI-Statistiken ein Stellvertreter-Skript benutzt, das nur
aufschreibt, womit es aufgerufen wurde.
"""
import json
import os
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOOK = ROOT / ".claude/hooks/ai-statistik.sh"


class TestAiStatistikHook(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ziel = Path(self.tmp.name) / "ai-statistiken"
        (self.ziel / "tools").mkdir(parents=True)
        self.aufruf = Path(self.tmp.name) / "aufruf.txt"
        skript = self.ziel / "tools/aktualisieren.sh"
        skript.write_text(f'#!/bin/sh\nsleep 1\necho "$1" > "{self.aufruf}"\n')
        skript.chmod(0o755)

    def tearDown(self):
        self.tmp.cleanup()

    def hook(self, eingabe):
        env = dict(os.environ, AI_STATISTIK_DIR=str(self.ziel))
        t0 = time.monotonic()
        r = subprocess.run([str(HOOK)], input=eingabe, env=env,
                           capture_output=True, text=True, timeout=10)
        dauer = time.monotonic() - t0
        self.assertEqual(r.returncode, 0)
        self.assertEqual(r.stdout + r.stderr, "")
        return dauer

    def warte_auf_aufruf(self):
        for _ in range(50):
            if self.aufruf.exists():
                return self.aufruf.read_text().strip()
            time.sleep(0.1)
        return None

    def test_startet_im_hintergrund_mit_protokollpfad(self):
        dauer = self.hook(json.dumps({"transcript_path": "/pfad/sitzung.jsonl",
                                      "hook_event_name": "Stop"}))
        # Das Stellvertreter-Skript schläft 1 s: kehrt der Hook vorher
        # zurück, läuft die Arbeit wirklich losgelöst.
        self.assertLess(dauer, 0.8)
        self.assertEqual(self.warte_auf_aufruf(), "/pfad/sitzung.jsonl")

    def test_ohne_protokollpfad_passiert_nichts(self):
        for eingabe in ("", "{}", "kein json"):
            self.hook(eingabe)
        time.sleep(1.5)
        self.assertFalse(self.aufruf.exists())

    def test_eingetragen_in_settings(self):
        s = json.loads((ROOT / ".claude/settings.json").read_text())
        befehle = [h["command"] for e in s["hooks"]["Stop"] for h in e["hooks"]]
        self.assertTrue(any(".claude/hooks/ai-statistik.sh" in b for b in befehle))
        self.assertTrue(os.access(HOOK, os.X_OK))


if __name__ == "__main__":
    unittest.main()
