"""Etyluno public hallucination evaluation and metric-hygiene utilities."""

from .metrics import (
    CoverageAdjustedReport,
    McNemarAudit,
    coverage_adjusted_report,
    net_hallucination_reduction,
    paired_mcnemar_audit,
    wilson_ci,
)

__all__ = [
    "CoverageAdjustedReport",
    "McNemarAudit",
    "coverage_adjusted_report",
    "net_hallucination_reduction",
    "paired_mcnemar_audit",
    "wilson_ci",
]
__version__ = "0.1.0"
