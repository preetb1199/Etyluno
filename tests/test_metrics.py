"""Unit tests for Etyluno metric-hygiene primitives."""

from __future__ import annotations

import math

import pytest

from etyluno_eval import (
    coverage_adjusted_report,
    net_hallucination_reduction,
    paired_mcnemar_audit,
    wilson_ci,
)


def test_wilson_ci_bounds_and_validation() -> None:
    lo, hi = wilson_ci(25, 100)
    assert 0.17 < lo < 0.25 < hi < 0.35
    assert wilson_ci(0, 50)[0] == 0.0
    assert wilson_ci(50, 50)[1] == 1.0
    with pytest.raises(ValueError):
        wilson_ci(-1, 10)
    with pytest.raises(ValueError):
        wilson_ci(1, 0)


def test_net_hallucination_reduction() -> None:
    assert math.isclose(net_hallucination_reduction(0.20, 0.05), 0.75)
    assert math.isclose(net_hallucination_reduction(0.20, 0.20), 0.0)
    with pytest.raises(ValueError):
        net_hallucination_reduction(0.0, 0.1)


def test_coverage_adjusted_report_separates_abstention_from_repair() -> None:
    # 200 items, 50% abstention -> 100 answered, 5 hallucinations among answered
    rep = coverage_adjusted_report(
        n_total=200,
        n_answered=100,
        n_hallucinated_answered=5,
        h_before=0.20,
    )
    assert math.isclose(rep.coverage, 0.50)
    assert math.isclose(rep.abstention_rate, 0.50)
    assert math.isclose(rep.answered_hallucination_rate, 0.05)
    assert math.isclose(rep.population_hallucination_rate, 0.025)
    assert math.isclose(rep.population_correct_rate, 0.475)
    assert rep.net_reduction_vs_baseline is not None
    assert math.isclose(rep.net_reduction_vs_baseline, 0.875)
    assert rep.apparent_answered_reduction is not None
    assert math.isclose(rep.apparent_answered_reduction, 0.75)


def test_paired_mcnemar_audit() -> None:
    res = paired_mcnemar_audit(w2c_fixed=20, c2w_regressed=2)
    assert res.net_gain == 18
    assert res.exact_two_sided_p < 0.001
    assert math.isclose(res.regression_to_fix_ratio, 0.10)

    tie = paired_mcnemar_audit(0, 0)
    assert tie.exact_two_sided_p == 1.0
    assert tie.regression_to_fix_ratio == 0.0
