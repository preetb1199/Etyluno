# Etyluno — Reliable Intelligence Beyond Hallucinations (`etyluno-eval` Public Utility)

- **Project Site:** https://www.preet-baxi.com/Etyluno/
- **Author:** [Preet Baxi](https://www.preet-baxi.com/) (University of Michigan)

---

## Scope & Pre-Publication Notice

**Etyluno** is an active research program investigating factual hallucination measurement, belief-state consistency, provenance-grounded verification, and recoverability limits in large language models.

To preserve pre-publication integrity while sharing useful evaluation primitives with the community, this public repository currently releases **`etyluno-eval` (`v0.1.0`)**—a lightweight, zero-dependency Python metric-hygiene toolkit that enforces strict separation between:

1. **Answered-only hallucination rate** vs. **coverage / abstention rate**,
2. **Fixed-population net hallucination reduction** ($R = 1 - H_{\text{after}} / H_{\text{before}}$),
3. **Paired Wrong-to-Correct (W2C) fixes vs. Correct-to-Wrong (C2W) regressions** via exact two-sided McNemar testing, and
4. **Exact Wilson score confidence intervals**.

Core intervention architectures, theoretical proofs, and multi-model experimental benchmarks are currently in active manuscript preparation and will be released upon publication.

## Quickstart ($0.00 Offline)

```bash
git clone https://github.com/preetb1199/Etyluno.git
cd Etyluno
python3 -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"

ruff check src tests
pytest -q
```

### Example Usage

```python
from etyluno_eval import coverage_adjusted_report, paired_mcnemar_audit

rep = coverage_adjusted_report(
    n_total=200,
    n_answered=160,
    n_hallucinated_answered=8,
    h_before=0.20,
)
print(f"Coverage: {rep.coverage:.1%} | Pop Correct: {rep.population_correct_rate:.1%} | Net R: {rep.net_reduction_vs_baseline:.1%}")

audit = paired_mcnemar_audit(w2c_fixed=24, c2w_regressed=2)
print(f"Net gain: +{audit.net_gain} | Exact two-sided p = {audit.exact_two_sided_p:.2e}")
```

## License

Released under the **MIT License** ([`LICENSE`](LICENSE)).
