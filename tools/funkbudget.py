"""Grobe Funkreichweite Tag (BLE) -> Station über Freiraumdämpfung.

Modell (RECHERCHE/SCHÄTZUNG):
  erlaubte Streckendämpfung = Sendeleistung + Antennengewinn Tag + Antennengewinn Station
                              - Empfindlichkeit - Verluste (Pferdekörper, Nässe) - Reserve
  Freiraumdämpfung bei 2,44 GHz: FSPL[dB] = 40,2 + 20·log10(d[m])
Bodennähe und Bewuchs verschlechtern das in der Praxis weiter, daher Reserve.
"""
import math

FSPL_1M_DB = 40.2  # Freiraumdämpfung auf 1 m bei 2,44 GHz

# typische Empfindlichkeit ESP32 (Datenblattwerte grob)
SENSITIVITY_DBM = {"1M": -94.0, "coded": -103.0}


def max_distance_m(tx_dbm=0.0, tag_ant_dbi=-2.0, station_ant_dbi=2.0, phy="1M",
                   body_loss_db=10.0, margin_db=10.0):
    """Maximale Entfernung in Metern, bei der das Signal noch sicher ankommt."""
    budget = tx_dbm + tag_ant_dbi + station_ant_dbi - SENSITIVITY_DBM[phy] - body_loss_db - margin_db
    return 10 ** ((budget - FSPL_1M_DB) / 20)


def table():
    rows = ["| Station-Antenne | Tag-Sendeleistung | PHY | Reichweite ca. |", "|---|---|---|---|"]
    for name, gain in (("Platine (2 dBi)", 2), ("Rundstrahler (5 dBi)", 5),
                       ("Patch/Panel (9 dBi)", 9), ("Yagi (14 dBi)", 14)):
        for tx in (0, 4):
            for phy in ("1M", "coded"):
                rows.append(f"| {name} | {tx:+d} dBm | {phy} | {max_distance_m(tx, -2, gain, phy):.0f} m |")
    return "\n".join(rows)


if __name__ == "__main__":
    print(table())
