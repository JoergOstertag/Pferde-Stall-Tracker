"""Schätzt die Batterielaufzeit eines BLE-Beacons (Tag am Pferd).

Modell (bewusst einfach, RECHERCHE-/SCHÄTZSTAND):
  mittlerer Strom = Ruhestrom + Zusatzstrom (z. B. Beschleunigungssensor)
                  + Ladung pro Advertising-Event / Sendeintervall
  nutzbare Kapazität = Nennkapazität * Nutzfaktor (Kälte, Spannungseinbruch)
  Laufzeit = min(nutzbare Kapazität / mittlerer Strom, Lagerfähigkeit der Zelle)

Richtwerte (nRF52, 3 Advertising-Kanäle, kurze Nutzdaten), aus Messberichten
im Nordic-DevZone-Forum abgeleitet:
  * LE 1M:    ca. 15 µC pro Event (≈ 30 µA mittel bei 500 ms Intervall)
  * Coded S8: ca. 8 × so viel Funkzeit → ca. 120 µC pro Event
  * Ruhestrom nRF52 mit RTC: ca. 2 µA
Diese Werte sind NICHT selbst gemessen und müssen mit dem echten Tag
(z. B. mit einem Power Profiler) überprüft werden.
"""
from dataclasses import dataclass

HOURS_PER_YEAR = 24 * 365

CHARGE_PER_EVENT_UC = {"1M": 15.0, "coded": 120.0}
BATTERIES_MAH = {"CR2032": 220, "CR2450": 540, "CR2477": 1000}


@dataclass
class TagConfig:
    battery_mah: float          # Nennkapazität
    interval_s: float           # Sendeintervall in Sekunden
    phy: str = "1M"             # "1M" oder "coded"
    sleep_ua: float = 2.0       # Ruhestrom in µA
    extra_ua: float = 0.0       # Zusatzverbraucher, z. B. Beschleunigungssensor
    usable: float = 0.7         # Nutzfaktor (Kälte im Winter, Abschaltspannung)
    shelf_life_years: float = 10.0  # Obergrenze durch Selbstentladung/Alterung


def mean_current_ua(cfg: TagConfig) -> float:
    """Mittlerer Strom in µA."""
    if cfg.interval_s <= 0:
        raise ValueError("Sendeintervall muss > 0 sein")
    if cfg.phy not in CHARGE_PER_EVENT_UC:
        raise ValueError(f"unbekannte PHY: {cfg.phy}")
    return cfg.sleep_ua + cfg.extra_ua + CHARGE_PER_EVENT_UC[cfg.phy] / cfg.interval_s


def lifetime_years(cfg: TagConfig) -> float:
    """Geschätzte Laufzeit in Jahren (durch Lagerfähigkeit begrenzt)."""
    usable_uah = cfg.battery_mah * 1000 * cfg.usable
    years = usable_uah / mean_current_ua(cfg) / HOURS_PER_YEAR
    return min(years, cfg.shelf_life_years)


def table():
    """Erzeugt die Szenario-Tabelle für die Doku (Markdown)."""
    rows = ["| Batterie | PHY | Intervall | mittlerer Strom | Laufzeit ca. |",
            "|---|---|---|---|---|"]
    for bat in ("CR2032", "CR2477"):
        for phy in ("1M", "coded"):
            for iv in (2, 5, 10, 30):
                cfg = TagConfig(BATTERIES_MAH[bat], iv, phy)
                y = lifetime_years(cfg)
                capped = " (Grenze Zellalterung)" if y >= cfg.shelf_life_years else ""
                rows.append(f"| {bat} | {phy} | {iv} s | {mean_current_ua(cfg):.1f} µA | "
                            f"{y:.1f} Jahre{capped} |")
    return "\n".join(rows)


if __name__ == "__main__":
    print(table())
