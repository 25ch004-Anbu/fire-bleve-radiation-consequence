# `K-04` — Quantitative Pool-Fire, Jet-Fire & BLEVE Thermal Radiation Consequence Simulator

![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)
![Version](https://img.shields.io/badge/version-1.0.0-teal.svg)
![Cost](https://img.shields.io/badge/execution-₹0_open_source-brightgreen.svg)

> **Domain:** Process Safety & Risk | **Tier:** Intermediate | **Priority Score:** 8.02/10 (Rank #40)  
> **Contribution Class:** `Standard Implementation (QRA Screening)` | **Data Provenance:** `standard_ccps_equations`

## Engineering Problem
LPG/hydrocarbon storage tank failures produce BLEVEs (fireballs), pool fires, or jet fires capable of triggering domino-effect ruptures on neighboring tanks.

## Scope & Implementation Summary
Quantitative pool-fire Mudan flame-radiation flux model, BLEVE fireball diameter/duration/thermal-flux screening, and CCPS domino escalation distance thresholds (4, 12.5, 37.5 kW/m²).

## Mathematical Model & Governing Equations
- BLEVE fireball (TNO/CCPS): $D = 5.8 M^{1/3},\ t = 0.45 M^{1/3}$
- Point-source radiation: $q(r) = \frac{\tau_a \eta Q_{rad}}{4\pi r^2}$

## Verification Plot
![Verification Plot](results/overview.png)



## Quickstart (₹0 Local Reproduction)
```bash
git clone https://github.com/25ch004-Anbu/fire-bleve-radiation-consequence.git
cd fire-bleve-radiation-consequence
python -m pip install -e ".[dev]"
ruff check src tests
pytest -v
python -m fire_bleve.cli --out-dir results
```

## Repository Layout
```text
fire-bleve-radiation-consequence/
├── src/fire_bleve/          # Pure typed engineering model & CLI
├── tests/                   # Unit tests, conservation & benchmark checks
├── docs/LIMITATIONS.md      # Honest scope, bounds & upgrade path
├── results/                 # Reproducible summary JSON, report & PNG figure
├── .github/workflows/ci.yml # Automated ruff + pytest CI
├── CITATION.cff
├── LICENSE
└── pyproject.toml
```

## Known Limitations & Honest Scope
See [docs/LIMITATIONS.md](docs/LIMITATIONS.md). All computational results are strictly separated from unperformed physical lab measurements; zero experimental/CFD/GPU data is fabricated.

## References
- CCPS (2000). *Guidelines for Chemical Process Quantitative Risk Analysis* (2nd ed.). AIChE.

## Citation
Cite using [`CITATION.cff`](CITATION.cff) — `https://github.com/25ch004-Anbu/fire-bleve-radiation-consequence`.
