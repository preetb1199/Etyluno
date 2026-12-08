"""Metric-hygiene primitives for evaluating LLM factual hallucination mitigations.

Explicitly separates answered-only hallucination rates, abstention / coverage loss,
fixed-population net hallucination reduction, and paired Correct-to-Wrong (C2W) vs.
Wrong-to-Correct (W2C) transition audits.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class CoverageAdjustedReport:
    """Decomposed factual-reliability report separating abstention from genuine repair."""

    n_total: int
    n_answered: int
    n_abstained: int
    n_hallucinated_answered: int
    coverage: float
    abstention_rate: float
    answered_hallucination_rate: float
    population_hallucination_rate: float
    population_correct_rate: float
    answered_wilson_ci95: tuple[float, float]
    population_wilson_ci95: tuple[float, float]
    net_reduction_vs_baseline: float | None
    apparent_answered_reduction: float | None


@dataclass(frozen=True)
class McNemarAudit:
    """Exact paired before-vs-after audit separating W2C fixes from C2W regressions."""

    w2c_fixed: int
    c2w_regressed: int
    net_gain: int
    exact_two_sided_p: float
    regression_to_fix_ratio: float


def wilson_ci(successes: int, total: int, z: float = 1.959963984540054) -> tuple[float, float]:
    """Compute a two-sided Wilson score interval for a binomial proportion."""
    if total <= 0:
        raise ValueError("total must be positive")
    if successes < 0 or successes > total:
        raise ValueError("successes must lie in [0, total]")
    p = successes / total
    z2 = z * z
    denom = 1.0 + z2 / total
    center = (p + z2 / (2.0 * total)) / denom
    margin = (z * math.sqrt((p * (1.0 - p) + z2 / (4.0 * total)) / total)) / denom
    lo = 0.0 if successes == 0 else max(0.0, center - margin)
    hi = 1.0 if successes == total else min(1.0, center + margin)
    return (lo, hi)


def net_hallucination_reduction(h_before: float, h_after: float) -> float:
    """Compute fixed-population net relative hallucination reduction R = 1 - H_after / H_before."""
    if not (0.0 < h_before <= 1.0):
        raise ValueError("h_before must lie in (0, 1]")
    if not (0.0 <= h_after <= 1.0):
        raise ValueError("h_after must lie in [0, 1]")
    return 1.0 - (h_after / h_before)


def coverage_adjusted_report(
    *,
    n_total: int,
    n_answered: int,
    n_hallucinated_answered: int,
    h_before: float | None = None,
) -> CoverageAdjustedReport:
    """Report answered-only, coverage, and fixed-population metrics side by side.

    Avoids conflating abstention-induced selective-risk drops with true factual repair.
    """
    if n_total <= 0:
        raise ValueError("n_total must be positive")
    if n_answered < 0 or n_answered > n_total:
        raise ValueError("n_answered must lie in [0, n_total]")
    if n_hallucinated_answered < 0 or n_hallucinated_answered > n_answered:
        raise ValueError("n_hallucinated_answered must lie in [0, n_answered]")

    n_abstained = n_total - n_answered
    coverage = n_answered / n_total
    abstention_rate = n_abstained / n_total
    answered_rate = (n_hallucinated_answered / n_answered) if n_answered > 0 else 0.0
    pop_halluc_rate = n_hallucinated_answered / n_total
    pop_correct_rate = (n_answered - n_hallucinated_answered) / n_total

    ans_ci = wilson_ci(n_hallucinated_answered, n_answered) if n_answered > 0 else (0.0, 0.0)
    pop_ci = wilson_ci(n_hallucinated_answered, n_total)

    net_red = net_hallucination_reduction(h_before, pop_halluc_rate) if h_before is not None else None
    app_red = net_hallucination_reduction(h_before, answered_rate) if (h_before is not None and n_answered > 0) else None

    return CoverageAdjustedReport(
        n_total=n_total,
        n_answered=n_answered,
        n_abstained=n_abstained,
        n_hallucinated_answered=n_hallucinated_answered,
        coverage=coverage,
        abstention_rate=abstention_rate,
        answered_hallucination_rate=answered_rate,
        population_hallucination_rate=pop_halluc_rate,
        population_correct_rate=pop_correct_rate,
        answered_wilson_ci95=ans_ci,
        population_wilson_ci95=pop_ci,
        net_reduction_vs_baseline=net_red,
        apparent_answered_reduction=app_red,
    )


def paired_mcnemar_audit(w2c_fixed: int, c2w_regressed: int) -> McNemarAudit:
    """Exact two-sided binomial McNemar test for paired W2C fixes vs. C2W regressions."""
    if w2c_fixed < 0 or c2w_regressed < 0:
        raise ValueError("counts must be non-negative")
    n = w2c_fixed + c2w_regressed
    if n == 0:
        p_val = 1.0
    else:
        k = min(w2c_fixed, c2w_regressed)
        tail = sum(math.comb(n, i) for i in range(k + 1)) * (0.5 ** n)
        p_val = min(1.0, 2.0 * tail)
    ratio = (c2w_regressed / w2c_fixed) if w2c_fixed > 0 else (float("inf") if c2w_regressed > 0 else 0.0)
    return McNemarAudit(
        w2c_fixed=w2c_fixed,
        c2w_regressed=c2w_regressed,
        net_gain=w2c_fixed - c2w_regressed,
        exact_two_sided_p=p_val,
        regression_to_fix_ratio=ratio,
    )
