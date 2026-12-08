# Etyluno — Reliable Intelligence Beyond Hallucinations (`etyluno-eval` v0.1.0)

<p align="center">
  <strong>Zero-dependency hallucination metric-hygiene toolkit separating selective abstention, fixed-population net reduction, exact Wilson CIs, and paired W2C/C2W McNemar audits.</strong>
</p>

<p align="center">
  <a href="https://github.com/preetb1199/Etyluno/actions"><img src="https://img.shields.io/badge/tests-4%20passing-167C80.svg" alt="Tests"></a>
  <a href="https://www.python.org/downloads/"><img src="https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12-3776AB.svg" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-167C80.svg" alt="MIT License"></a>
  <a href="https://www.preet-baxi.com/Etyluno/"><img src="https://img.shields.io/badge/release-v0.1.0-1B365D.svg" alt="v0.1.0"></a>
  <a href="https://www.preet-baxi.com/Etyluno/"><img src="https://img.shields.io/badge/project%20webpage-live-3B6EA5.svg" alt="Project Webpage"></a>
</p>

<p align="center">
  <a href="https://www.preet-baxi.com/Etyluno/">Project Webpage</a> &middot;
  <a href="docs/ETYLUNO_RESEARCH_OVERVIEW.pdf">1-Page Overview (PDF)</a> &middot;
  <a href="docs/MATHEMATICS.md">Mathematical Foundations</a> &middot;
  <a href="docs/ARCHITECTURE.md">Architecture</a> &middot;
  <a href="#offline-quick-start">Quick Start</a>
</p>

---

## Abstract

**Etyluno** is an active research program studying factual hallucination mechanisms, belief-state consistency, provenance-grounded verification, and recoverability limits in LLMs. To share rigorous evaluation primitives while preserving pre-publication integrity, this repository releases **`etyluno-eval` (`v0.1.0`)**—pure-Python statistical hygiene tools that prevent abstention illusions, Wald CI collapse, and hidden Correct-to-Wrong (`C2W`) churn.

> **Pre-Publication Notice:** Core Etyluno intervention architectures, theoretical proofs, and multi-model benchmarks remain in active manuscript preparation and are intentionally withheld until publication.

---

## Architecture & Analytical Figures

All four figures below are deterministically regenerated offline (`$0.00` API) via `python3 scripts/regenerate_public_figures.py`:

### Metric-Hygiene Evaluation Pipeline
![Etyluno Metric Hygiene Pipeline](docs/figures/fig01_architecture_pipeline.png)
*([SVG](docs/figures/svg/fig01_architecture_pipeline.svg) · [PDF](docs/figures/pdf/fig01_architecture_pipeline.pdf))*

### Abstention Illusion Frontier: Apparent Reduction vs. Population Correctness
![Abstention Illusion Frontier](docs/figures/fig02_abstention_illusion_frontier.png)
*([SVG](docs/figures/svg/fig02_abstention_illusion_frontier.svg) · [PDF](docs/figures/pdf/fig02_abstention_illusion_frontier.pdf))*

### Additional Figures (Full Gallery on [Project Webpage](https://www.preet-baxi.com/Etyluno/))
- **Fig. 3 — Exact Paired McNemar Significance Map & C2W Churn Sensitivity:** [PNG](docs/figures/fig03_mcnemar_c2w_regression_map.png) · [SVG](docs/figures/svg/fig03_mcnemar_c2w_regression_map.svg) · [PDF](docs/figures/pdf/fig03_mcnemar_c2w_regression_map.pdf)
- **Fig. 4 — Exact Binomial 95% Coverage: Wilson CI vs. Naive Wald Collapse:** [PNG](docs/figures/fig04_wilson_vs_wald_coverage.png) · [SVG](docs/figures/svg/fig04_wilson_vs_wald_coverage.svg) · [PDF](docs/figures/pdf/fig04_wilson_vs_wald_coverage.pdf)

---

## Offline Quick Start ($0.00)

```bash
git clone https://github.com/preetb1199/Etyluno.git
cd Etyluno
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

ruff check src tests
pytest -q
python3 scripts/regenerate_public_figures.py
```

## License

Released under the **MIT License** ([`LICENSE`](LICENSE)).
