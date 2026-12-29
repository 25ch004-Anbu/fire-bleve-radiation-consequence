"""BLEVE fireball geometry and point-source thermal radiation thresholds."""
from __future__ import annotations

import numpy as np


def bleve_fireball(mass_kg: float, dh_comb_j_kg: float = 4.6e7, rad_frac: float = 0.30, tau_a: float = 0.85) -> dict[str, object]:
    d_m = 5.8 * (mass_kg ** (1.0 / 3.0))
    t_s = 0.45 * (mass_kg ** (1.0 / 3.0))
    q_rad_w = rad_frac * mass_kg * dh_comb_j_kg / max(t_s, 1e-6)
    r_grid = np.linspace(30.0, 500.0, 200)
    flux_kw_m2 = (tau_a * q_rad_w / (4.0 * np.pi * r_grid**2)) / 1000.0
    thresholds = {}
    for lvl in (37.5, 12.5, 4.0):
        thresholds[f"r_{lvl}_kW_m2_m"] = float(np.sqrt(tau_a * q_rad_w / (4.0 * np.pi * lvl * 1000.0)))
    return {"diameter_m": float(d_m), "duration_s": float(t_s), "r_m": r_grid, "flux_kW_m2": flux_kw_m2, "thresholds_m": thresholds}
