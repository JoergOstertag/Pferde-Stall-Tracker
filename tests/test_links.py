"""Prüft relative Links in den Markdown-Dokumenten: Datei und Anker müssen existieren.

Anlass: Dokumente werden verschoben (z. B. Marktübersicht Tags nach
docs/recherche/08-kosten/tags/, Fertiggeräte nach 08-kosten/esp-boards/),
danach dürfen keine toten Links bleiben. Geprüft werden Datei-Links und
Anker (#…) auf Überschriften in .md-Dateien, nicht aber http-Links.
"""
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK = re.compile(r"\]\(([^)\s]+)\)")
HEADING = re.compile(r"^#{1,6}\s+(.*?)\s*#*\s*$", re.M)


def md_files():
    skip = {".git", "node_modules"}
    return [p for p in ROOT.rglob("*.md") if not skip & set(p.parts)]


def slug(heading):
    """Anker so, wie GitHub ihn aus einer Überschrift bildet: klein, Satzzeichen
    weg (Buchstaben inkl. Umlaute, Ziffern, '-', '_' bleiben), Leerzeichen -> '-'."""
    text = re.sub(r"[`*]|\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
    text = re.sub(r"[^\w\- ]", "", text)
    return text.replace(" ", "-")


def anchors(md):
    """Alle Anker einer Datei; doppelte Überschriften bekommen -1, -2 …"""
    seen, result = {}, set()
    for h in HEADING.findall(md.read_text(encoding="utf-8")):
        s = slug(h)
        result.add(s if s not in seen else f"{s}-{seen[s]}")
        seen[s] = seen.get(s, 0) + 1
    return result


class TestLinks(unittest.TestCase):
    def test_slug(self):
        self.assertEqual(slug("Phase 1 (nur Gebäude)"), "phase-1-nur-gebäude")
        self.assertEqual(slug("Netzwerk für die ersten Versuche: Powerline-WLAN statt LAN-Kabel"),
                         "netzwerk-für-die-ersten-versuche-powerline-wlan-statt-lan-kabel")

    def test_relative_links(self):
        dead = []
        cache = {}
        for md in md_files():
            for target in LINK.findall(md.read_text(encoding="utf-8")):
                if re.match(r"^[a-z]+:", target):
                    continue
                path, _, anchor = target.partition("#")
                dest = (md.parent / path) if path else md
                if not dest.exists():
                    dead.append(f"{md.relative_to(ROOT)} -> {target}")
                elif anchor and dest.suffix == ".md":
                    if dest not in cache:
                        cache[dest] = anchors(dest)
                    if anchor not in cache[dest]:
                        dead.append(f"{md.relative_to(ROOT)} -> {target} (Anker fehlt)")
        self.assertEqual(dead, [])


if __name__ == "__main__":
    unittest.main()
