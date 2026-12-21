"""Prüft, dass relative Links in den Markdown-Dokumenten auf existierende Dateien zeigen.

Anlass: Dokumente werden verschoben (z. B. Marktübersicht Tags nach
docs/recherche/08-kosten/tags/), danach dürfen keine toten Links bleiben.
Geprüft werden nur Datei-Links (kein http, kein reiner #Anker); der Anker
selbst wird nicht geprüft.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")


def md_files():
    skip = {".git", "node_modules"}
    return [p for p in ROOT.rglob("*.md") if not skip & set(p.parts)]


class TestLinks(unittest.TestCase):
    def test_relative_links(self):
        dead = []
        for md in md_files():
            for target in LINK.findall(md.read_text(encoding="utf-8")):
                if re.match(r"^[a-z]+:", target) or target.startswith("#"):
                    continue
                path = target.split("#", 1)[0]
                if not (md.parent / path).exists():
                    dead.append(f"{md.relative_to(ROOT)} -> {target}")
        self.assertEqual(dead, [])


if __name__ == "__main__":
    unittest.main()
