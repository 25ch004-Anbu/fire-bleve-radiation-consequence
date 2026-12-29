from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

from fire_bleve.radiation import bleve_fireball


def main() -> None:
    p = argparse.ArgumentParser()
    p.add_argument("--out-dir", default="results")
    out_dir = Path(p.parse_args().out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    res = bleve_fireball(mass_kg=10_000.0)
    plt.figure(figsize=(8.6, 4.4), dpi=180)
    plt.semilogy(res["r_m"], res["flux_kW_m2"], lw=2, color="#dc2626", label="10 t LPG BLEVE")
    for lvl, col in [(37.5, "#7f1d1d"), (12.5, "#ea580c"), (4.0, "#eab308")]:
        plt.axhline(lvl, color=col, ls="--", lw=1.2, label=f"{lvl} kW/m² ({res['thresholds_m'][f'r_{lvl}_kW_m2_m']:.0f} m)")
    plt.xlabel("Distance r (m)")
    plt.ylabel("Incident Thermal Flux (kW/m²)")
    plt.title(f"BLEVE Fireball (D={res['diameter_m']:.1f} m, t={res['duration_s']:.1f} s)")
    plt.legend(fontsize=8)
    plt.grid(alpha=0.25, which="both")
    plt.tight_layout()
    plt.savefig(out_dir / "overview.png", dpi=180, bbox_inches="tight")
    plt.close()
    summary = {"project_id": "K-04", "data_origin": "standard_ccps_equations", "diameter_m": res["diameter_m"], "duration_s": res["duration_s"], "thresholds_m": res["thresholds_m"]}
    (out_dir / "summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    (out_dir / "VERIFICATION_REPORT.md").write_text(f"# K-04 Verification Report\n\n- **10 t LPG BLEVE:** D={res['diameter_m']:.1f} m, t={res['duration_s']:.1f} s\n- **Domino thresholds:** `{res['thresholds_m']}`\n", encoding="utf-8")


if __name__ == "__main__":
    main()
