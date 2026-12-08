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

    # Empirical anchors with labels (clearer offsets to avoid collisions)
    for a in ANCHORS:
        ax.scatter(a.u, a.gamma_channel_A, color=OKABE_ITO["black"],
                   s=70, zorder=5, edgecolor="white", lw=1.5)
        # Short label + distinguish Dell'Acqua points by frontier status
        if "Dell" in a.source:
            short = "Dell'Acqua (in)" if "within" in a.source else "Dell'Acqua (out)"
        elif "Noy" in a.source:
            short = "Noy–Zhang"
        elif "Peng" in a.source:
            short = "Peng"
        elif "Cui" in a.source:
            short = "Cui"
        else:
            short = a.source.split()[0]
        # Larger offsets to prevent collision
        if a.u < 0.25:
            dx, dy = 30, 12  # right+up for leftmost point
        elif a.u < 0.45:
            dx, dy = -5, -22  # below
        elif a.u < 0.6:
            dx, dy = 18, -5  # right side
        else:
            dx, dy = -10, -22  # below-left
        ax.annotate(short, (a.u, a.gamma_channel_A),
                    xytext=(dx, dy), textcoords="offset points",
                    ha="center" if abs(dx) < 15 else ("left" if dx > 0 else "right"),
                    fontsize=8, color="#444")

    # Threshold vertical markers (α* and α_firm for Form A Linear fit)
    gf_A = fits["A Linear"][0]
    alpha_star_val = (gf_A.gm_max - 0.925) / (gf_A.gm_max - gf_A.gm_min)
    alpha_firm_val = (gf_A.gm_max - 0.50) / (gf_A.gm_max - gf_A.gm_min)
    ax.axvline(x=alpha_star_val, color="#666", linestyle=":", lw=1, alpha=0.6)
    ax.text(alpha_star_val, 2.85, f"$\\alpha^*$={alpha_star_val:.2f}", fontsize=8,
            color="#555", rotation=90, va="top", ha="right")
    ax.axvline(x=alpha_firm_val, color="#666", linestyle=":", lw=1, alpha=0.6)
    ax.text(alpha_firm_val, 2.85, f"$\\alpha_{{firm}}$={alpha_firm_val:.2f}", fontsize=8,
            color="#555", rotation=90, va="top", ha="right")

    # Reference horizontal lines (MoE 015 R2: labels at x=1.02 to clear spine)
    ax.axhline(y=0.925, color="#888", linestyle=":", lw=1, alpha=0.7)
    ax.text(1.02, 0.925, r"$\gamma_{Y,N}=0.925$ (US)", fontsize=8,
            color="#555", va="center")
    ax.axhline(y=0.50, color="#AAA", linestyle=":", lw=1, alpha=0.5)
    ax.text(1.02, 0.50, r"$p_{AI}=0.50$", fontsize=8, color="#777", va="center")

    ax.set_xlabel(r"Wage-bill quantile $u$")
    ax.set_ylabel(r"AI productivity $\gamma(u)$ (in wage units)")
    ax.set_title("Figure 7 — Empirical anchors and 4 fitted functional forms for $\\gamma(u)$ (US baseline)")
    ax.set_xlim(-0.03, 1.30)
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

    fig, axes = plt.subplots(1, 2, figsize=(11, 4.8), sharey=True)  # MoE 015 M4: shared y

    # Left: Exogenous (v2.0)
    ax = axes[0]
    ax.plot(alpha_range, [Y_N_exog(a) for a in alpha_range],
            color=OKABE_ITO["blue"], lw=2.5, label=r"$\Delta Y_N(\alpha)$ (net output)")
    ax.plot(alpha_range, [C_exog(a) for a in alpha_range],
            color=OKABE_ITO["vermillion"], lw=2.5, label=r"$\Delta J(\alpha)$ (static consumption)")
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
            color=OKABE_ITO["vermillion"], lw=2.5, label=r"$\Delta J(\alpha)$ (static consumption)")

    # Mark α* AND α_firm
    a_star = alpha_star(gf, gamma_YN)
    a_firm_val = (gm_max - 0.50) / (gm_max - gm_min)
    ax.axvline(x=a_star, color="#444", linestyle=":", lw=1.5, alpha=0.7)
    # R3 fix: stagger heights to prevent α*/α_firm label collision
    ax.text(a_star - 0.015, 0.42, f"$\\alpha^* = {a_star:.3f}$",
            fontsize=9, color="#444", ha="right")
    ax.axvline(x=a_firm_val, color="#444", linestyle=":", lw=1.5, alpha=0.7)
    ax.text(a_firm_val - 0.015, 0.30, f"$\\alpha_{{firm}} = {a_firm_val:.3f}$",
            fontsize=9, color="#444", ha="right")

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
    """MoE 015 B6 fix:
    - Correct Romania c_k from 0.12 (US) to 0.15 (RO canonical)
    - Replace double-subtracted "Y_N - m_M·p_AI·α" with true impact demand
      ΔD_open(α) = ΔJ(α) − m_M·p_AI·α (per Prop 8* exact)
    - Rewrite callout to match actual visual content (Paradox regime, not Joint Contraction)
    - Show α* and α_firm markers
    """
    # Romania baseline — FIXED canonical MPCs (MoE 015 B5)
    gamma_YN_RO = 1.075
    beta_RO = 0.30
    m_RO = 0.75  # m_M + m_D = 0.60 + 0.15
    p_AI = 0.50
    m_M_RO = 0.60
    c_k_RO = 0.15  # FIXED (was 0.12)
    c_ell_RO = 0.60
    c_AI_RO = 0.35
    omega_L_RO = 0.12

    # Compute γ_C from primitives (B5 fix)
    gamma_C_RO = (c_ell_RO * (1 - beta_RO) - (omega_L_RO * (c_AI_RO - c_k_RO) - m_RO * c_k_RO) * p_AI) / c_k_RO
    # → 3.095 exact (matches v2.0 Table 1)
    gamma_C_open_RO = gamma_C_RO + m_M_RO * p_AI / c_k_RO  # = 3.095 + 2.0 = 5.095

    # Fit Form A to empirical anchors
    us, gammas = anchor_arrays()
    gf = fit_linear(us, gammas)
    gm_max = gf.gm_max
    gm_min = gf.gm_min
    Delta = gm_max - gm_min
    w_L_0 = 1.0

    def Y_N_endo(alpha):
        return w_L_0 * ((gm_max - gamma_YN_RO) * alpha - (Delta / 2) * alpha**2)

    def J_endo(alpha):
        """Static consumption J(α) — the correct target for Prop 8*."""
        return w_L_0 * c_k_RO * ((gm_max - gamma_C_RO) * alpha - (Delta / 2) * alpha**2)

    def D_open_endo(alpha):
        """Static open-economy impact demand ΔD_open(α) = ΔJ(α) − m_M·p_AI·α
        per Prop 8* (no double-subtraction of m_M·p_AI·α)."""
        return J_endo(alpha) - w_L_0 * m_M_RO * p_AI * alpha

    # Thresholds for annotation
    alpha_star_RO = (gm_max - gamma_YN_RO) / Delta  # ≈ 0.573
    alpha_firm_val = (gm_max - p_AI) / Delta  # ≈ 0.825

    snapshots = [0.0, 0.3, 0.7]
    labels = [r"$\alpha = 0.0$", r"$\alpha = 0.3$", r"$\alpha = 0.7$"]

    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    alpha_range = np.linspace(0, 1, 100)

    ax.plot(alpha_range, [Y_N_endo(a) for a in alpha_range],
            color=OKABE_ITO["blue"], lw=2.5,
            label=r"$\Delta Y_N(\alpha)$ potential net output")
    ax.plot(alpha_range, [J_endo(a) for a in alpha_range],
            color=OKABE_ITO["vermillion"], lw=2.5,
            label=r"$\Delta J(\alpha)$ static consumption")
    ax.plot(alpha_range, [D_open_endo(a) for a in alpha_range],
            color=OKABE_ITO["bluish_green"], lw=2.5, linestyle="--",
            label=r"$\Delta D_{open}(\alpha)$ impact demand (with leakage)")

    # Threshold vertical lines
    ax.axvline(x=alpha_star_RO, color="#666", linestyle=":", lw=1.2, alpha=0.7)
    ax.text(alpha_star_RO + 0.005, ax.get_ylim()[1] * 0.60 if ax.get_ylim()[1] > 0 else 0.3,
            f"$\\alpha^* = {alpha_star_RO:.3f}$",
            fontsize=9, color="#555", rotation=90, va="bottom")
    ax.axvline(x=alpha_firm_val, color="#666", linestyle=":", lw=1.2, alpha=0.7)
    ax.text(alpha_firm_val + 0.005, ax.get_ylim()[1] * 0.60 if ax.get_ylim()[1] > 0 else 0.3,
            f"$\\alpha_{{firm}} = {alpha_firm_val:.3f}$",
            fontsize=9, color="#555", rotation=90, va="bottom")

    # Snapshot points
    for alpha_i, label_i in zip(snapshots, labels):
        y_N_val = Y_N_endo(alpha_i)
        j_val = J_endo(alpha_i)
        d_val = D_open_endo(alpha_i)
        ax.scatter([alpha_i] * 3, [y_N_val, j_val, d_val],
                   color="k", s=50, zorder=5, marker="o", edgecolor="white", lw=1.5)

    # Snapshot labels: offset right of spine so α=0.0 doesn't clash
    for alpha_i, label_i in zip(snapshots, labels):
        ax.text(alpha_i + 0.012, ax.get_ylim()[1] * 0.92 if ax.get_ylim()[1] > 0 else 0.35,
                label_i, fontsize=10, ha="left", fontweight="bold")

    ax.axhline(y=0, color="k", lw=0.8)
    ax.set_xlabel(r"Adoption $\alpha$ (wage-bill quantile displaced)")
    ax.set_ylabel(r"$\Delta$ (units of $w_0 L_0$)")
    ax.set_title("Figure 9 — Romania under endogenous $\\gamma(\\alpha)$ "
                 "(empirical Form A fit)\n"
                 fr"Params: $m_M={m_M_RO:.2f}$, $c_k={c_k_RO:.2f}$, "
                 fr"$\gamma_{{Y,N}}={gamma_YN_RO:.3f}$, "
                 fr"$\gamma_C={gamma_C_RO:.3f}$, $\gamma_{{C,open}}={gamma_C_open_RO:.3f}$")
    ax.grid(True, alpha=0.3, linestyle="--")
    # MoE 015 R3 fix: move legend OUTSIDE below x-axis (upper left overlapped snapshot labels)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.14), ncol=3, fontsize=9, frameon=True)
    ax.set_xlim(-0.02, 1)

    gap_pp = (alpha_firm_val - alpha_star_RO) * 100
    note_text = (
        f"Paradox regime for α ≤ α*: potential output expands "
        f"to α* = {alpha_star_RO:.3f},\n"
        f"while static consumption ΔJ and impact demand ΔD_open "
        f"contract across all α > 0.\n"
        f"Market-failure gap α_firm − α* = "
        f"{alpha_firm_val - alpha_star_RO:.3f} ({gap_pp:.0f}pp over-adoption)."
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
