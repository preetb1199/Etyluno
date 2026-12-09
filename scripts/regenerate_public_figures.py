#!/usr/bin/env python3
"""Deterministically regenerate all 4 Etyluno v0.1.0 public metric-hygiene figures
(PNG 300 DPI, SVG, PDF) strictly from analytical evaluation primitives ($0.00 API).
Zero unpublished intervention algorithms or private benchmark results included.
"""
from __future__ import annotations

import math
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
OUT_PNG = ROOT / "docs" / "figures"
OUT_SVG = OUT_PNG / "svg"
OUT_PDF = OUT_PNG / "pdf"

NAVY, NAVY_DARK, SLATE, TEAL = "#1B365D", "#102440", "#3B6EA5", "#167C80"
AMBER, CRIMSON, GRAY, LIGHT, BORDER = "#B45309", "#B91C1C", "#64748B", "#F8FAFC", "#CBD5E1"


def setup_style() -> None:
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
        "axes.edgecolor": BORDER, "axes.linewidth": 0.9,
        "axes.grid": True, "grid.color": "#E2E8F0", "grid.linewidth": 0.7,
        "axes.axisbelow": True, "axes.titlesize": 11.2, "axes.titleweight": "bold",
        "axes.labelsize": 9.6, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "legend.fontsize": 8.2, "figure.facecolor": "white", "axes.facecolor": "white",
        "savefig.facecolor": "white", "svg.fonttype": "none", "pdf.fonttype": 42,
    })


def save_all(fig: plt.Figure, stem: str) -> None:
    for d in (OUT_PNG, OUT_SVG, OUT_PDF):
        d.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PNG / f"{stem}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT_SVG / f"{stem}.svg", bbox_inches="tight")
    fig.savefig(OUT_PDF / f"{stem}.pdf", bbox_inches="tight")
    plt.close(fig)
    print(f"wrote {stem}")


def fig01_architecture_pipeline() -> None:
    fig, ax = plt.subplots(figsize=(13.2, 5.2))
    ax.set_xlim(0, 13.2)
    ax.set_ylim(0, 5.2)
    ax.axis("off")

    ax.text(0.25, 4.88, "Etyluno (etyluno-eval v0.1.0) — Hallucination Evaluation & Metric-Hygiene Architecture",
            fontsize=13.0, fontweight="bold", color=NAVY_DARK)
    ax.text(0.25, 4.55, "Separating selective abstention, coverage loss, fixed-population net hallucination reduction, and paired C2W regressions",
            fontsize=9.2, color=GRAY)

    boxes = [
        (0.25, 2.15, 2.25, 2.10, "#EEF2FF", NAVY, "1. Fixed Population",
         "Paired item benchmark\n• Fixed N items\n• Baseline rate H_before\n• Pre- & post-mitigation\n  per-item outcomes"),
        (2.85, 2.15, 2.35, 2.10, "#FEF3C7", AMBER, "2. Coverage Audit",
         "Abstention separation\n• Coverage c = N_ans / N\n• Abstention a = 1 − c\n• Answered risk H_ans\n• Blocks refusal illusions"),
        (5.55, 2.15, 2.25, 2.10, "#F0FDFA", TEAL, "3. Fixed-Pop Net R",
         "True net reduction\n• H_pop = c · H_ans\n• R = 1 − H_pop / H_before\n• Pop Correct = c(1−H_ans)\n• Joint utility accounting"),
        (8.15, 2.15, 2.35, 2.10, "#EFF6FF", SLATE, "4. Paired McNemar",
         "Transition accounting\n• W2C fixes vs C2W churn\n• Exact 2-sided binomial p\n• Regression-to-fix ratio\n• Catches hidden churn"),
        (10.85, 2.15, 2.10, 2.10, "#FEF2F2", CRIMSON, "5. Exact Wilson CIs",
         "Finite-sample bounds\n• Pure Python stdlib\n• Exact 0% / 100% edges\n• Zero normal breakdown\n• CI-verified package"),
    ]
    for x, y, w, h, fc, ec, title, body in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                    facecolor=fc, edgecolor=ec, linewidth=1.6))
        ax.text(x + 0.12, y + h - 0.24, title, fontsize=9.8, fontweight="bold", color=ec, va="top")
        ax.text(x + 0.12, y + h - 0.54, body, fontsize=8.0, color="#1E293B", va="top", linespacing=1.35)

    for x0, x1 in [(2.56, 2.79), (5.26, 5.49), (7.86, 8.09), (10.56, 10.79)]:
        ax.annotate(
            "",
            xy=(x1, 3.20),
            xytext=(x0, 3.20),
            arrowprops={"arrowstyle": "-|>", "color": NAVY, "lw": 1.8, "mutation_scale": 13},
        )

    ax.add_patch(FancyBboxPatch((0.25, 0.26), 12.70, 1.50, boxstyle="round,pad=0.06,rounding_size=0.10",
                                facecolor=LIGHT, edgecolor=BORDER, linewidth=1.2))
    ax.text(0.45, 1.52, "Core Metric-Hygiene Identities & Pre-Publication Notice", fontsize=9.5, fontweight="bold", color=NAVY_DARK)
    ax.text(0.45, 1.15,
            r"$R_{\mathrm{pop}} = 1 - \frac{H_{\mathrm{pop}}}{H_{\mathrm{before}}}$"
            r"    |    $\mathrm{Correct}_{\mathrm{pop}} = (1 - a)(1 - H_{\mathrm{ans}})$"
            r"    |    $p_{\mathrm{McNemar}} = 2 \sum_{i=0}^{\min(b,c)} \binom{b+c}{i} 2^{-(b+c)}$",
            fontsize=9.1, color="#0F172A")
    ax.text(0.45, 0.62,
            "Pre-publication notice: Etyluno's core intervention architectures, proofs, and multi-model benchmarks remain in active manuscript\n"
            "preparation and are intentionally withheld until publication. This MIT repository releases open evaluation primitives only.",
            fontsize=7.7, color=GRAY, linespacing=1.35)
    save_all(fig, "fig01_architecture_pipeline")


def fig02_abstention_illusion_frontier() -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.7))

    abst = np.linspace(0.0, 0.80, 81)
    cov = 1.0 - abst
    h_base = 0.20
    # Compare answered hallucination levels H_ans = 2%, 5%, 10%
    for h_ans, col, lab in [(0.02, TEAL, "H_ans = 2%"), (0.06, SLATE, "H_ans = 6%"), (0.12, AMBER, "H_ans = 12%")]:
        r_pop = (1.0 - (cov * h_ans) / h_base) * 100
        corr_pop = cov * (1.0 - h_ans) * 100
        ax1.plot(abst * 100, r_pop, lw=2.2, color=col, label=lab)
        ax2.plot(abst * 100, corr_pop, lw=2.2, color=col, label=lab)

    ax1.set_xlabel("Abstention Rate a (%)")
    ax1.set_ylabel("Apparent Population Hallucination Reduction R (%)")
    ax1.set_title("(A) Abstention Inflates R Even Without Genuine Repair")
    ax1.legend(loc="lower right", frameon=True)

    ax2.axhline(80.0, color=CRIMSON, ls="--", lw=1.6, label="Baseline Correctness (80% at a=0%)")
    ax2.set_xlabel("Abstention Rate a (%)")
    ax2.set_ylabel("True Fixed-Population Correctness (%)")
    ax2.set_title("(B) Simultaneous Collapse in Population Correctness")
    ax2.legend(loc="upper right", frameon=True)

    fig.tight_layout(w_pad=2.5)
    save_all(fig, "fig02_abstention_illusion_frontier")


def fig03_mcnemar_c2w_regression_map() -> None:
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from etyluno_eval import paired_mcnemar_audit

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.7))

    # Panel A: Exact two-sided McNemar -log10(p) heatmap over (W2C fixes, C2W regressions)
    w2c = np.arange(0, 31)
    c2w = np.arange(0, 21)
    grid = np.zeros((len(c2w), len(w2c)))
    for i, c in enumerate(c2w):
        for j, b in enumerate(w2c):
            p = paired_mcnemar_audit(int(b), int(c)).exact_two_sided_p
            grid[i, j] = -math.log10(max(p, 1e-10))
    im = ax1.imshow(grid, origin="lower", aspect="auto", cmap="YlGnBu", vmin=0, vmax=5)
    ax1.contour(w2c, c2w, grid, levels=[-math.log10(0.05)], colors=[CRIMSON], linewidths=2.0)
    cbar = fig.colorbar(im, ax=ax1, fraction=0.046, pad=0.04)
    cbar.set_label(r"$-\log_{10}(p_{\mathrm{McNemar}})$")
    ax1.set_xlabel("Wrong-to-Correct Fixes (W2C)")
    ax1.set_ylabel("Correct-to-Wrong Regressions (C2W)")
    ax1.set_title("(A) Exact Paired McNemar Significance Map (Red = p=0.05)")

    # Panel B: Fixed net gain (+10 items) with rising C2W churn destroys significance
    churn = np.arange(0, 26)
    pvals = [paired_mcnemar_audit(10 + int(c), int(c)).exact_two_sided_p for c in churn]
    ax2.semilogy(churn, pvals, "o-", color=NAVY, lw=2.2, ms=5, label="Exact p (Fixed Net Gain = +10)")
    ax2.axhline(0.05, color=CRIMSON, ls="--", lw=1.6, label="Significance Threshold p = 0.05")
    ax2.set_xlabel("Hidden C2W Regressions (with W2C = 10 + C2W)")
    ax2.set_ylabel("Exact Two-Sided McNemar p-value (log)")
    ax2.set_title("(B) Why Net Accuracy Hides Destructive C2W Churn")
    ax2.legend(loc="lower right", frameon=True)

    fig.tight_layout(w_pad=2.5)
    save_all(fig, "fig03_mcnemar_c2w_regression_map")


def fig04_wilson_vs_wald_coverage() -> None:
    import sys
    sys.path.insert(0, str(ROOT / "src"))
    from etyluno_eval import wilson_ci

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.8, 4.7))
    ps = np.linspace(0.01, 0.25, 25)
    z = 1.959963984540054

    for ax, n, title in [
        (ax1, 50, "(A) Exact Binomial 95% Coverage at n = 50"),
        (ax2, 150, "(B) Exact Binomial 95% Coverage at n = 150"),
    ]:
        cov_w, cov_wald = [], []
        for p in ps:
            ks = np.arange(n + 1)
            probs = np.array([math.comb(n, int(k)) * (p ** k) * ((1 - p) ** (n - k)) for k in ks])
            cw, cwa = 0.0, 0.0
            for k, pr in zip(ks, probs):
                lo, hi = wilson_ci(int(k), n)
                if lo <= p <= hi:
                    cw += pr
                ph = k / n
                se = math.sqrt(ph * (1 - ph) / n)
                if ph - z * se <= p <= ph + z * se:
                    cwa += pr
            cov_w.append(cw * 100)
            cov_wald.append(cwa * 100)
        ax.plot(ps * 100, cov_w, color=TEAL, lw=2.3, label="Wilson CI (etyluno_eval.wilson_ci)")
        ax.plot(ps * 100, cov_wald, "--", color=CRIMSON, lw=1.9, label="Naive Wald CI (Collapses near 0%)")
        ax.axhline(95.0, color=NAVY, ls=":", lw=1.3, label="Nominal 95%")
        ax.set_ylim(35, 102)
        ax.set_xlabel("True Hallucination Rate (%)")
        ax.set_ylabel("Exact Binomial Coverage (%)")
        ax.set_title(title)
        ax.legend(loc="lower right", frameon=True)

    fig.tight_layout(w_pad=2.5)
    save_all(fig, "fig04_wilson_vs_wald_coverage")


def main() -> None:
    setup_style()
    fig01_architecture_pipeline()
    fig02_abstention_illusion_frontier()
    fig03_mcnemar_c2w_regression_map()
    fig04_wilson_vs_wald_coverage()


if __name__ == "__main__":
    main()
