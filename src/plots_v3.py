"""Day 6 — Figures 7, 8, 9 for v3.0 paper (SSRN v2.2 Section 4.5 + Appendix C).

Figure 7: γ(α) empirical anchors + 4 fitted functional forms (A/B/C/D)
Figure 8: Fereastra paradox exogen (constant γ=1) vs endogen (γ(α) from fit)
Figure 9: Romania Joint Contraction evolution at α=0.0, 0.3, 0.7 under endogenous γ

Convention: Okabe-Ito colorblind-safe palette + STIX Two math via mathtext (CM fallback).
Output: figures/fig7.png, fig8.png, fig9.png at 300 DPI, 6x4.5 inches default.
"""
from __future__ import annotations

import os
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from model_v3 import (
    LinearGamma,
    LogisticGamma,
    alpha_firm,
    alpha_J_star,
    alpha_star,
)
from onet_calibration import (
    ANCHORS,
    anchor_arrays,
    fit_exponential,
    fit_linear,
    fit_logistic,
    fit_power,
)

# Style (consistent with plots_v2.py v2.0 convention)
plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 9,
    "font.family": "DejaVu Sans",
    "text.usetex": False,
    "mathtext.fontset": "cm",
})

OKABE_ITO = {
    "orange": "#E69F00",
    "sky_blue": "#56B4E9",
    "bluish_green": "#009E73",
    "yellow": "#F0E442",
    "blue": "#0072B2",
    "vermillion": "#D55E00",
    "reddish_purple": "#CC79A7",
    "black": "#000000",
}

OUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figures")


# ────────────────────────────────────────────────────────────────────
# Figure 7: γ(α) empirical anchors + 4 fitted forms
# ────────────────────────────────────────────────────────────────────


def figure_7():
    """Empirical anchor points + 4 fitted functional forms."""
    us, gammas = anchor_arrays()
    fits = {
        "A Linear": (fit_linear(us, gammas), OKABE_ITO["blue"], "-"),
        "B Exponential": (fit_exponential(us, gammas), OKABE_ITO["vermillion"], "--"),
        "C Power Law": (fit_power(us, gammas), OKABE_ITO["bluish_green"], "-."),
        "D Logistic": (fit_logistic(us, gammas), OKABE_ITO["orange"], ":"),
    }

    fig, ax = plt.subplots(figsize=(7, 4.8))
    u_grid = np.linspace(0, 1, 500)

    # Fitted curves
    for name, (gf, color, ls) in fits.items():
        y = [gf.gamma(u) for u in u_grid]
        ax.plot(u_grid, y, color=color, linestyle=ls, lw=2, label=name)

    # Empirical anchors with labels
    for a in ANCHORS:
        ax.scatter(a.u, a.gamma_channel_A, color=OKABE_ITO["black"],
                   s=70, zorder=5, edgecolor="white", lw=1.5)
        # Short label
        short = a.source.split()[0]
        if "Dell" in a.source:
            short = "Dell'Acqua"
            offset_y = 0.12 if a.u < 0.5 else -0.18
        elif "Noy" in a.source:
            short = "Noy-Zhang"
            offset_y = -0.18
        elif "Peng" in a.source:
            offset_y = 0.12
        elif "Cui" in a.source:
            offset_y = -0.18
        else:
            offset_y = 0.12
        ax.annotate(short, (a.u, a.gamma_channel_A),
                    xytext=(0, offset_y * 30), textcoords="offset points",
                    ha="center", fontsize=8, color="#444")

    # Reference horizontal lines
    ax.axhline(y=0.925, color="#888", linestyle=":", lw=1, alpha=0.7)
    ax.text(1.01, 0.925, r"$\gamma_{Y,N}=0.925$ (US)", fontsize=8,
            color="#555", va="center")
    ax.axhline(y=0.50, color="#AAA", linestyle=":", lw=1, alpha=0.5)
    ax.text(1.01, 0.50, r"$p_{AI}=0.50$", fontsize=8, color="#777", va="center")

    ax.set_xlabel(r"Wage-bill quantile $u$")
    ax.set_ylabel(r"AI productivity $\gamma(u)$ (in wage units)")
    ax.set_title("Figure 7 — Empirical anchors and 4 fitted functional forms for $\\gamma(u)$")
    ax.set_xlim(-0.03, 1.15)
    ax.set_ylim(0, 3.0)
    ax.grid(True, alpha=0.3, linestyle="--")
    ax.legend(loc="upper right", frameon=True, fancybox=True, framealpha=0.95)

    plt.tight_layout()
    fname = os.path.join(OUT_DIR, "fig7.png")
    plt.savefig(fname, bbox_inches="tight")
    plt.close()
    print(f"  ✓ {fname}")


# ────────────────────────────────────────────────────────────────────
# Figure 8: Paradox window exogenous vs endogenous γ
# ────────────────────────────────────────────────────────────────────


def figure_8():
    """
    Exogenous constant γ (v2.0): Y_N(α) and C(α) are LINEAR in α.
    Endogenous γ(α) (v3.0 Form A fit): Y_N(α) and C(α) are QUADRATIC in α (triangle integration).

    Show how the paradox 'window' bends from linear to concave under endogenous γ.
    """
    # US baseline (v2.0)
    gamma_YN = 0.925
    gamma_C = 3.2833
    c_k = 0.12
    c_ell = 0.55
    beta = 0.30
    m = 0.45
    p_AI = 0.50
    omega_L = 0.20
    c_AI = 0.30
    w_L_0 = 1.0  # w₀·L₀ normalized

    # ── EXOGENOUS case: γ = 1.0 constant ──
    gamma_const = 1.0
    alpha_range = np.linspace(0, 1, 100)

    # Static consumption and net output (v2.0 formulas)
    def Y_N_exog(alpha):
        return alpha * (gamma_const - gamma_YN) * w_L_0

    def C_exog(alpha):
        return alpha * c_k * (gamma_const - gamma_C) * w_L_0

    # ── ENDOGENOUS case: Form A fit (Day 4 empirical) ──
    us, gammas = anchor_arrays()
    gf = fit_linear(us, gammas)
    gm_max = gf.gm_max
    gm_min = gf.gm_min
    Delta = gm_max - gm_min

    def Y_N_endo(alpha):
        # Trapezoid: ∫₀^α [γ(u) − γ_YN] du
        return w_L_0 * ((gm_max - gamma_YN) * alpha - (Delta / 2) * alpha**2)

    def C_endo(alpha):
        return w_L_0 * c_k * ((gm_max - gamma_C) * alpha - (Delta / 2) * alpha**2)

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=False)

    # Left: Exogenous (v2.0)
    ax = axes[0]
    ax.plot(alpha_range, [Y_N_exog(a) for a in alpha_range],
            color=OKABE_ITO["blue"], lw=2.5, label=r"$\Delta Y_N(\alpha)$ (net output)")
    ax.plot(alpha_range, [C_exog(a) for a in alpha_range],
            color=OKABE_ITO["vermillion"], lw=2.5, label=r"$\Delta C(\alpha)$ (consumption)")
    ax.axhline(y=0, color="k", lw=0.5)
    ax.fill_between(alpha_range, [Y_N_exog(a) for a in alpha_range], 0,
                    where=[Y_N_exog(a) > 0 for a in alpha_range],
                    alpha=0.12, color=OKABE_ITO["blue"], label="_nolegend_")
    ax.fill_between(alpha_range, [C_exog(a) for a in alpha_range], 0,
                    where=[C_exog(a) < 0 for a in alpha_range],
                    alpha=0.12, color=OKABE_ITO["vermillion"], label="_nolegend_")
    ax.set_xlabel(r"Adoption $\alpha$")
    ax.set_ylabel(r"$\Delta$ (units of $w_0 L_0$)")
    ax.set_title(r"(a) Exogenous $\gamma = 1.0$ (v2.0): linear")
    ax.grid(True, alpha=0.3, linestyle="--")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_xlim(0, 1)

    # Right: Endogenous (v3.0 Form A fit)
    ax = axes[1]
    ax.plot(alpha_range, [Y_N_endo(a) for a in alpha_range],
            color=OKABE_ITO["blue"], lw=2.5, label=r"$\Delta Y_N(\alpha)$ (net output)")
    ax.plot(alpha_range, [C_endo(a) for a in alpha_range],
            color=OKABE_ITO["vermillion"], lw=2.5, label=r"$\Delta C(\alpha)$ (consumption)")

    # Mark α*
    a_star = alpha_star(gf, gamma_YN)
    ax.axvline(x=a_star, color="#444", linestyle=":", lw=1.5, alpha=0.7)
    ax.text(a_star + 0.01, ax.get_ylim()[1] * 0.85, f"$\\alpha^* = {a_star:.3f}$",
            fontsize=9, color="#444")

    ax.axhline(y=0, color="k", lw=0.5)
    ax.fill_between(alpha_range, [Y_N_endo(a) for a in alpha_range], 0,
                    where=[Y_N_endo(a) > 0 for a in alpha_range],
                    alpha=0.12, color=OKABE_ITO["blue"], label="_nolegend_")
    ax.fill_between(alpha_range, [C_endo(a) for a in alpha_range], 0,
                    where=[C_endo(a) < 0 for a in alpha_range],
                    alpha=0.12, color=OKABE_ITO["vermillion"], label="_nolegend_")
    ax.set_xlabel(r"Adoption $\alpha$")
    ax.set_ylabel(r"$\Delta$ (units of $w_0 L_0$)")
    ax.set_title(r"(b) Endogenous $\gamma(\alpha)$ (v3.0 Form A fit): quadratic")
    ax.grid(True, alpha=0.3, linestyle="--")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_xlim(0, 1)

    fig.suptitle("Figure 8 — Paradox window: constant-γ (v2.0) vs endogenous γ(α) (v3.0)",
                 fontsize=12, y=1.02)
    plt.tight_layout()
    fname = os.path.join(OUT_DIR, "fig8.png")
    plt.savefig(fname, bbox_inches="tight")
    plt.close()
    print(f"  ✓ {fname}")


# ────────────────────────────────────────────────────────────────────
# Figure 9: Romania Joint Contraction evolution under endogenous γ
# ────────────────────────────────────────────────────────────────────


def figure_9():
    """
    Show how endogenous γ(α) changes Romania's trajectory at 3 adoption levels.
    Romania: m = 0.75, high leakage → Joint Contraction universally.
    """
    # Romania baseline
    gamma_YN_RO = 1.075  # higher than US due to m=0.75
    gamma_C_RO = 3.095
    c_k = 0.12
    m_RO = 0.75
    p_AI = 0.50
    m_M_RO = 0.60

    # γ_C,open for Romania (Prop 8*)
    gamma_C_open_RO = gamma_C_RO + m_M_RO * p_AI / c_k  # = 3.095 + 2.5 = 5.595

    # Fit Form A to empirical anchors
    us, gammas = anchor_arrays()
    gf = fit_linear(us, gammas)
    gm_max = gf.gm_max
    gm_min = gf.gm_min
    Delta = gm_max - gm_min
    w_L_0 = 1.0

    def Y_N_endo(alpha):
        return w_L_0 * ((gm_max - gamma_YN_RO) * alpha - (Delta / 2) * alpha**2)

    def C_endo(alpha):
        return w_L_0 * c_k * ((gm_max - gamma_C_RO) * alpha - (Delta / 2) * alpha**2)

    def y_star_open_endo(alpha):
        # Realized output under BM open: y*(α) = Y_N(α) − leakage(α)
        # Simplified (per Prop 8*): y* = Y_N − w_L_0·m_M·p_AI·α (leakage subtracts)
        return Y_N_endo(alpha) - w_L_0 * m_M_RO * p_AI * alpha

    # Three snapshots: α = 0.0, 0.3, 0.7
    snapshots = [0.0, 0.3, 0.7]
    labels = ["α = 0.0", "α = 0.3", "α = 0.7"]

    fig, ax = plt.subplots(figsize=(8.5, 5.5))

    # Smooth curves
    alpha_range = np.linspace(0, 1, 100)
    ax.plot(alpha_range, [Y_N_endo(a) for a in alpha_range],
            color=OKABE_ITO["blue"], lw=2.5, label=r"$\Delta Y_N(\alpha)$ potential net output")
    ax.plot(alpha_range, [C_endo(a) for a in alpha_range],
            color=OKABE_ITO["vermillion"], lw=2.5, label=r"$\Delta C(\alpha)$ consumption (static)")
    ax.plot(alpha_range, [y_star_open_endo(a) for a in alpha_range],
            color=OKABE_ITO["bluish_green"], lw=2.5, linestyle="--",
            label=r"$\Delta y^*_{open}(\alpha)$ realized (BM, with leakage)")

    # Mark snapshot points
    for alpha_i, label_i in zip(snapshots, labels):
        y_N_val = Y_N_endo(alpha_i)
        c_val = C_endo(alpha_i)
        y_star_val = y_star_open_endo(alpha_i)
        ax.scatter([alpha_i] * 3, [y_N_val, c_val, y_star_val],
                   color="k", s=60, zorder=5, marker="o", edgecolor="white", lw=1.5)
        ax.text(alpha_i, ax.get_ylim()[1] * 0.92, label_i,
                fontsize=10, ha="center", fontweight="bold")

    ax.axhline(y=0, color="k", lw=0.8)
    ax.set_xlabel(r"Adoption $\alpha$ (wage-bill quantile displaced)")
    ax.set_ylabel(r"$\Delta$ (units of $w_0 L_0$)")
    ax.set_title("Figure 9 — Romania Joint Contraction under endogenous $\\gamma(\\alpha)$\n"
                 r"(baseline: $m = 0.75$, $\gamma_{Y,N} = 1.075$, $\gamma_C = 3.095$, $\gamma_{C,open} = 5.595$)")
    ax.grid(True, alpha=0.3, linestyle="--")
    ax.legend(loc="lower left", fontsize=9)
    ax.set_xlim(0, 1)

    # Annotation box
    note_text = (
        "All three variables are in net losses across adoption range\n"
        "(Romania Joint Contraction regime: no safe window exists)"
    )
    ax.text(0.98, 0.02, note_text, transform=ax.transAxes,
            fontsize=9, color="#333", ha="right", va="bottom",
            bbox=dict(boxstyle="round,pad=0.5", fc="#fffde7", ec="#999", lw=0.8))

    plt.tight_layout()
    fname = os.path.join(OUT_DIR, "fig9.png")
    plt.savefig(fname, bbox_inches="tight")
    plt.close()
    print(f"  ✓ {fname}")


# ────────────────────────────────────────────────────────────────────
# Main
# ────────────────────────────────────────────────────────────────────


if __name__ == "__main__":
    os.makedirs(OUT_DIR, exist_ok=True)
    print("Day 6 — Generating Figures 7, 8, 9 (v3.0 endogenous γ)")
    print("=" * 60)
    figure_7()
    figure_8()
    figure_9()
    print("\nAll 3 figures saved to figures/ directory.")
