"""
Figures for AI-Consumption Threshold Model — v2 Week 2 Day 5 regeneration.

Uses the unified open-economy formulas + canonical BM additive (u,h) closure.
All 5 figures regenerated with:
- Fig 1: γ < p_AI masked (firm doesn't adopt region grayed out)
- Fig 2: ω_L sensitivity in the 3-channel decomposition framework
- Fig 3: Budget-normalized policy comparison (5% of Y_0 fiscal cost)
- Fig 4: BM equilibrium with common pre-shock intercept y*(0) = Y_0
- Fig 5: Two-panel MC (Short-Run Transition vs Long-Run Adjustment)

Usage: python src/plots_v2.py
Outputs: figures/fig1-5.png
"""

from __future__ import annotations

import sys
from pathlib import Path
from dataclasses import replace

import os
import matplotlib
# Headless-safe backend when run in CI / build pipelines
if os.environ.get("MPLBACKEND") is None and not os.environ.get("DISPLAY"):
    matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import model_v2 as mv

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 10,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "legend.fontsize": 9,
    "font.family": "DejaVu Sans",
    "text.usetex": False,  # use mathtext instead of full latex
    "mathtext.fontset": "cm",
})

# Okabe-Ito colorblind-safe palette (ROKE B&W print safe)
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

FIG_DIR = Path(__file__).resolve().parents[1] / "figures"
FIG_DIR.mkdir(exist_ok=True)


# ============================================================================
# Figure 1 — Phase diagram in (β, γ) with firm-adoption masking
# ============================================================================


def fig1_phase_diagram(save: bool = True):
    prim, shock_base, _ = mv.baseline()
    betas = np.linspace(0.0, 0.99, 400)
    gY = np.array([
        mv.gamma_Y_net(replace(shock_base, beta=b)) for b in betas
    ])
    gC = np.array([
        mv.gamma_C(prim, replace(shock_base, beta=b)) for b in betas
    ])

    fig, ax = plt.subplots(figsize=(9.5, 6.5))
    gamma_max = 6.0

    # Shade regions with Okabe-Ito colorblind-safe palette + hatching
    ax.fill_between(betas, 0, gY, color=OKABE_ITO["vermillion"], alpha=0.22,
                    hatch="..", label="Joint contraction")
    ax.fill_between(betas, gY, gC, color=OKABE_ITO["orange"], alpha=0.35,
                    hatch="xx", label="Paradox zone")
    ax.fill_between(betas, gC, gamma_max, color=OKABE_ITO["bluish_green"], alpha=0.25,
                    label="Joint expansion")

    # Mask γ < p_AI region (unprofitable adoption) — opaque gray
    ax.fill_between(betas, 0, shock_base.p_AI, color="#808080", alpha=0.75,
                    label=f"Unprofitable adoption ($\\gamma < p_{{AI}} = {shock_base.p_AI}$)")

    ax.plot(betas, gY, color=OKABE_ITO["vermillion"], lw=2.5,
            label=r"$\gamma_{Y,N} = (1-\beta) + m p_{AI}$")
    ax.plot(betas, gC, color=OKABE_ITO["blue"], lw=2.5,
            label=r"$\gamma_C$ (unified open-economy)")

    # Baseline point with offset callout
    ax.plot(shock_base.beta, shock_base.gamma, marker="*",
            color="black", markersize=20, zorder=5,
            label=rf"US baseline ($\beta={shock_base.beta}, \gamma={shock_base.gamma}$)")
    ax.annotate(
        rf"$\gamma_{{Y,N}} = {mv.gamma_Y_net(shock_base):.2f}$"
        "\n"
        rf"$\gamma_C = {mv.gamma_C(prim, shock_base):.2f}$",
        xy=(shock_base.beta, shock_base.gamma),
        xytext=(shock_base.beta + 0.15, 4.0),
        fontsize=10,
        arrowprops=dict(arrowstyle="->", color="k", alpha=0.7, lw=1.2),
        bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="k", alpha=0.95, lw=1.0),
    )

    ax.set_xlabel(r"Reinstatement rate $\beta$")
    ax.set_ylabel(r"AI output premium $\gamma$ (wage units)")
    ax.set_title(
        rf"Phase diagram — $m = {shock_base.m:.2f}$, "
        rf"$\omega_L = {shock_base.omega_L}$, "
        rf"$c_\ell/c_k = {prim.c_ell/prim.c_k:.2f}$"
    )
    ax.set_xlim(0, 1)
    ax.set_ylim(0, gamma_max)
    ax.legend(loc="upper right", framealpha=0.95, fontsize=8.5)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    if save:
        path = FIG_DIR / "fig1_phase_diagram.png"
        plt.savefig(path)
        print(f"Saved {path}")
    return fig


# ============================================================================
# Figure 2 — ω_L sensitivity (3-channel decomposition)
# ============================================================================


def fig2_omega_L_sensitivity(save: bool = True):
    prim, shock_base, _ = mv.baseline()
    betas = np.linspace(0.0, 0.99, 300)
    omega_L_values = [0.0, 0.1, 0.2, 0.3, 0.4]

    fig, ax = plt.subplots(figsize=(9.5, 6.5))
    # γ_Y_net invariant to ω_L (depends only on m)
    gY = np.array([
        mv.gamma_Y_net(replace(shock_base, beta=b)) for b in betas
    ])
    ax.plot(betas, gY, "k-", lw=2.5,
            label=r"$\gamma_{Y,N}$ (invariant to $\omega_L$)")

    colors = plt.cm.viridis(np.linspace(0.1, 0.85, len(omega_L_values)))
    for wL, c in zip(omega_L_values, colors):
        # Redistribute: keep m constant, adjust ω_K to keep sum = 1
        shock_adj = replace(shock_base, omega_L=wL,
                            omega_K=max(0.0, 1 - wL - shock_base.m))
        if shock_adj.omega_K + wL + shock_base.m > 1 + 1e-9:
            continue
        gC_vals = np.array([
            mv.gamma_C(prim, replace(shock_adj, beta=b)) for b in betas
        ])
        ax.plot(betas, gC_vals, color=c, lw=1.8,
                label=f"$\\gamma_C$ ($\\omega_L$={wL})")

    ax.set_xlabel(r"Reinstatement rate $\beta$")
    ax.set_ylabel(r"Threshold $\gamma$")
    ax.set_title(
        f"$\\omega_L$ sensitivity in 3-channel framework ($m$={shock_base.m:.2f} fixed)"
    )
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 5)
    ax.legend(loc="upper right", ncol=2)
    ax.grid(alpha=0.3)

    plt.tight_layout()
    if save:
        path = FIG_DIR / "fig2_omega_L_sensitivity.png"
        plt.savefig(path)
        print(f"Saved {path}")
    return fig


# ============================================================================
# Figure 3 — Budget-normalized policy comparison (5% of Y_0)
# ============================================================================


def fig3_policy_counterfactuals(save: bool = True):
    prim, shock, _ = mv.baseline()
    g_base = mv.gamma_C(prim, shock)

    # Raw lever levels
    policies_raw = [
        ("Baseline\n(no policy)", g_base, "#808080", ""),
        ("UBI\n(τ_k=0.15)", mv.gamma_C_UBI(prim, shock, 0.15), "#1F77B4", ""),
        ("Automation tax\n(τ_AI=0.30)", mv.gamma_C_auto_tax(prim, shock, 0.30), "#2CA02C", ""),
        ("Reinstatement\n(Δβ=+0.30)", mv.gamma_C_reinstatement(prim, shock, 0.30), "#D62728", ""),
        ("CHIPS Act\n(ω_L: 0.20→0.35)", mv.gamma_C_chips_act(prim, shock, 0.35), "#FF7F0E", ""),
    ]

    # Budget-normalized (5% of Y_0)
    budget_rank = mv.budget_normalized_ranking(prim, shock, 0.05)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

    # Left panel — raw lever
    names_raw = [p[0] for p in policies_raw]
    gs_raw = [p[1] for p in policies_raw]
    colors_raw = [p[2] for p in policies_raw]
    bars1 = ax1.bar(names_raw, gs_raw, color=colors_raw, edgecolor="k", linewidth=1.0)
    for bar, v in zip(bars1, gs_raw):
        reduction = (v - g_base) / g_base * 100
        label = f"γ_C={v:.2f}" if reduction == 0 else f"γ_C={v:.2f}\n({reduction:+.1f}%)"
        ax1.text(bar.get_x() + bar.get_width() / 2, v + 0.08, label,
                 ha="center", fontsize=9)

    gY_N = mv.gamma_Y_net(shock)
    ax1.axhline(gY_N, color="#D62728", linestyle="--", lw=2, alpha=0.6,
                label=f"γ_Y_N baseline = {gY_N:.2f}")
    ax1.set_ylabel(r"$\gamma_C$")
    ax1.set_title("Raw-lever ranking (apples-to-oranges)")
    ax1.set_ylim(0, max(gs_raw) * 1.25)
    ax1.legend(loc="upper right")
    ax1.grid(axis="y", alpha=0.3)
    ax1.tick_params(axis='x', rotation=15)

    # Right panel — budget-normalized at 5% of Y_0
    ordered_names = ["Baseline", "UBI", "AutoTax", "Reinstatement", "CHIPS"]
    gs_bnd = [g_base]  # baseline
    for name in ["UBI", "AutoTax", "Reinstatement", "CHIPS"]:
        lever, d_gC, feas = budget_rank[name]
        val = g_base + d_gC if feas else float("nan")
        gs_bnd.append(val)
    colors_bnd = ["#808080", "#1F77B4", "#2CA02C", "#D62728", "#FF7F0E"]

    bars2 = ax2.bar(ordered_names, gs_bnd, color=colors_bnd, edgecolor="k", linewidth=1.0)
    for bar, v, name in zip(bars2, gs_bnd, ordered_names):
        if np.isnan(v):
            ax2.text(bar.get_x() + bar.get_width() / 2, 0.3, "infeasible",
                     ha="center", fontsize=9, color="red")
            continue
        reduction = (v - g_base) / g_base * 100
        label = f"γ_C={v:.2f}" if reduction == 0 else f"γ_C={v:.2f}\n({reduction:+.1f}%)"
        ax2.text(bar.get_x() + bar.get_width() / 2, v + 0.08, label,
                 ha="center", fontsize=9)

    ax2.axhline(gY_N, color="#D62728", linestyle="--", lw=2, alpha=0.6,
                label=f"γ_Y_N = {gY_N:.2f}")
    ax2.set_ylabel(r"$\gamma_C$")
    ax2.set_title("Budget-normalized ranking (fixed fiscal cost = 5% of $Y_0$)")
    max_feas = max([v for v in gs_bnd if not np.isnan(v)]) * 1.25
    ax2.set_ylim(0, max_feas)
    ax2.legend(loc="upper right")
    ax2.grid(axis="y", alpha=0.3)
    ax2.tick_params(axis='x', rotation=15)

    plt.tight_layout()
    if save:
        path = FIG_DIR / "fig3_policy_counterfactuals.png"
        plt.savefig(path)
        print(f"Saved {path}")
    return fig


# ============================================================================
# Figure 4 — BM equilibrium with common pre-shock intercept
# ============================================================================


def fig4_bhaduri_marglin(save: bool = True):
    prim, shock_base, _ = mv.baseline()
    alphas = np.linspace(0.0, 0.5, 60)

    # Use baseline i_h = 0.15, i_AI = 0.08 per MoE 004 (not stale 0.10/0.05)
    wage_led_raw = mv.MacroClosure(i_u=0.10, i_h=0.15, i_AI=0.08, C_to_Y_target=0.68)
    profit_led_raw = mv.MacroClosure(i_u=0.10, i_h=0.55, i_AI=0.08, C_to_Y_target=0.68)
    wage_led = mv.autocalibrate_macro(prim, wage_led_raw)
    profit_led = mv.autocalibrate_macro(prim, profit_led_raw)

    def series(macro):
        y_arr, y_open_arr, C_arr, Y_N_arr = [], [], [], []
        for a in alphas:
            s = replace(shock_base, alpha=a)
            try:
                y = mv.equilibrium_output(prim, s, macro)
            except ValueError:
                y = np.nan
            try:
                y_o = mv.equilibrium_output_open(prim, s, macro)
            except ValueError:
                y_o = np.nan
            y_arr.append(y)
            y_open_arr.append(y_o)
            C_arr.append(mv.realized_consumption(prim, macro, s, y) if not np.isnan(y) else np.nan)
            Y_N_arr.append(mv.output_net(prim, s))
        return (np.asarray(y_arr), np.asarray(y_open_arr),
                np.asarray(C_arr), np.asarray(Y_N_arr))

    y_w, y_w_open, C_w, Y_N = series(wage_led)
    y_p, _, C_p, _ = series(profit_led)

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5.5))

    # LEFT: y* closed + open + capacity ceiling Y_N(α)
    ax1.plot(alphas, Y_N, color=OKABE_ITO["black"], ls="--", lw=1.5,
             label=r"Capacity ceiling $\bar Y_N(\alpha)$")
    ax1.plot(alphas, y_w, color=OKABE_ITO["blue"], lw=2.5,
             label=r"$y^*$ wage-led, closed")
    ax1.plot(alphas, y_w_open, color=OKABE_ITO["blue"], ls="-.", lw=2.0, alpha=0.9,
             label=r"$y^*_{\text{open}}$ wage-led (incl. $NX_{AI}$)")

    # Flag profit-led curve above capacity as "unconstrained demand"
    y_p_feasible = np.where(y_p <= Y_N, y_p, np.nan)
    y_p_breach = np.where(y_p > Y_N, y_p, np.nan)
    ax1.plot(alphas, y_p_feasible, color=OKABE_ITO["vermillion"], lw=2.5,
             label=r"$y^*$ profit-led (feasible)")
    ax1.plot(alphas, y_p_breach, color=OKABE_ITO["vermillion"], ls=":", lw=2.0, alpha=0.7,
             label=r"Unconstrained demand above capacity (rationed)")
    ax1.axhline(prim.Y_0, color="#808080", ls=":", alpha=0.6,
                label=rf"$Y_0 = {prim.Y_0:.3f}$")
    ax1.set_xlabel(r"AI adoption $\alpha$ (comparative statics)")
    ax1.set_ylabel(r"$y^*(\alpha)$ (wage units)")
    ax1.set_title(r"Bhaduri--Marglin equilibrium: closed vs open, wage-led vs profit-led")
    ax1.legend(fontsize=8.0, framealpha=0.95)
    ax1.grid(alpha=0.3)

    # RIGHT: realized consumption
    ax2.plot(alphas, C_w, color=OKABE_ITO["blue"], lw=2.5, label=r"$C^*$ wage-led")
    ax2.plot(alphas, C_p, color=OKABE_ITO["vermillion"], lw=2.5, label=r"$C^*$ profit-led")
    ax2.axhline(C_w[0], color="#808080", ls=":", alpha=0.6,
                label=rf"$C^*(0) = {C_w[0]:.3f}$")
    ax2.set_xlabel(r"AI displacement $\alpha$ (comparative statics)")
    ax2.set_ylabel(r"Realized consumption $C^*(\alpha)$")
    ax2.set_title(
        rf"$C^*$ trajectory (paradox at $\gamma = {shock_base.gamma} < "
        rf"\gamma_C = {mv.gamma_C(prim, shock_base):.2f}$)"
    )
    ax2.legend()
    ax2.grid(alpha=0.3)

    plt.tight_layout()
    if save:
        path = FIG_DIR / "fig4_bhaduri_marglin.png"
        plt.savefig(path)
        print(f"Saved {path}")
    return fig


# ============================================================================
# Figure 5 — Two-panel Monte Carlo (SR vs LR)
# ============================================================================


def fig5_monte_carlo_two_panel(save: bool = True):
    gammas = np.linspace(0.05, 5.5, 50)

    def band(ranges):
        p_un, p_cn, p_pa, p_ex, p_in = [], [], [], [], []
        for g in gammas:
            r = mv.monte_carlo_paradox_probability(
                gamma_fixed=float(g), ranges=ranges, n_samples=10_000, seed=42
            )
            p_un.append(r["p_unprofitable"])
            p_cn.append(r["p_joint_contraction"])
            p_pa.append(r["p_paradox"])
            p_ex.append(r["p_joint_expansion"])
            p_in.append(r["p_inverted_paradox"])
        return (np.asarray(p_un), np.asarray(p_cn),
                np.asarray(p_pa), np.asarray(p_ex), np.asarray(p_in))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6.5), sharey=True)

    prim, shock, _ = mv.baseline()
    gY_ref = mv.gamma_Y_net(shock)
    gC_ref = mv.gamma_C(prim, shock)

    def plot_panel(ax, ranges, title):
        p_un, p_cn, p_pa, p_ex, p_in = band(ranges)
        ax.fill_between(gammas, 0, p_un, color="#808080", alpha=0.75,
                        hatch="///", label=r"Unprofitable ($\gamma < p_{AI}$)")
        ax.fill_between(gammas, p_un, p_un + p_cn, color=OKABE_ITO["vermillion"],
                        alpha=0.75, hatch="..", label="Joint contraction")
        ax.fill_between(gammas, p_un + p_cn, p_un + p_cn + p_pa,
                        color=OKABE_ITO["orange"], alpha=0.80, hatch="xx",
                        label="Paradox")
        ax.fill_between(gammas, p_un + p_cn + p_pa, p_un + p_cn + p_pa + p_ex,
                        color=OKABE_ITO["bluish_green"], alpha=0.75,
                        label="Joint expansion")
        ax.fill_between(gammas, p_un + p_cn + p_pa + p_ex, 1.0,
                        color=OKABE_ITO["reddish_purple"], alpha=0.5,
                        label=r"Inverted (null under $c_\ell \geq c_{AI} \geq c_k$)")
        ax.axvline(gY_ref, color=OKABE_ITO["black"], ls="--", lw=1.2, alpha=0.8,
                   label=rf"US baseline $\gamma_{{Y,N}} = {gY_ref:.2f}$")
        ax.axvline(gC_ref, color=OKABE_ITO["black"], ls=":", lw=1.2, alpha=0.8,
                   label=rf"US baseline $\gamma_C = {gC_ref:.2f}$")
        ax.set_xlabel(r"AI output premium $\gamma$ (wage units)")
        ax.set_title(title)
        ax.set_xlim(0, 5.5)
        ax.set_ylim(0, 1)
        ax.grid(alpha=0.3)

    plot_panel(ax1, mv.short_run_ranges(),
               r"Short-Run Transition (1–5 yr)" + "\n"
               r"$\beta \in [0.1, 0.4]$, $c_k \in [0.10, 0.20]$")
    plot_panel(ax2, mv.long_run_ranges(),
               r"Long-Run Adjustment (10+ yr)" + "\n"
               r"$\beta \in [0.4, 0.8]$, $c_k \in [0.15, 0.35]$")
    ax1.set_ylabel(r"Parameter-space regime share (bounded-simplex MC, $n = 10{,}000$)")
    # Legend placed OUTSIDE the data region (per MoE 004)
    handles, labels = ax1.get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper center", ncol=4,
               bbox_to_anchor=(0.5, -0.02), fontsize=8.5, framealpha=0.95)

    plt.tight_layout(rect=[0, 0.08, 1, 1])
    if save:
        path = FIG_DIR / "fig5_monte_carlo_bands.png"
        plt.savefig(path, bbox_inches="tight")
        print(f"Saved {path}")
    return fig


# ============================================================================
# Main
# ============================================================================


def fig6_empirical_bridge(save: bool = True):
    """
    Visual empirical bridge from published task-level AI assistance studies
    to macro α bounds under fixed-output consolidation (Channel B).
    Under Channel B, published studies map to α_implied, not γ.
    """
    import empirical_bridge as eb

    fig, ax = plt.subplots(figsize=(10, 6.5))

    studies = eb.PUBLISHED_STUDIES
    names = [s.name.split(" ")[0] + "\n(" + s.task_domain.split(" ")[0].rstrip(",") + ")"
             for s in studies]
    # Two-channel bridge: published studies move α (headcount consolidation under
    # fixed-output demand), not γ (per-FTE output). Formal result in Appendix A.3.
    a_opt = [eb.gamma_bound(s, eb.OPTIMISTIC_REALIZATION,
                            channel="augmentation")["alpha_implied"] for s in studies]
    a_cen = [eb.gamma_bound(s, eb.CENTRAL_REALIZATION,
                            channel="augmentation")["alpha_implied"] for s in studies]
    a_pes = [eb.gamma_bound(s, eb.PESSIMISTIC_REALIZATION,
                            channel="augmentation")["alpha_implied"] for s in studies]
    S_max = [s.speedup_S_max - 1.0 for s in studies]  # max α if ψ=1

    import numpy as np
    x = np.arange(len(studies))
    width = 0.20

    ax.bar(x - 1.5*width, [s.t_proportion_saved / s.speedup_S_max * s.speedup_S_max / (s.speedup_S_max) * 0 + (1 - 1/s.speedup_S_max) for s in studies],
           width, color=OKABE_ITO["black"], alpha=0.5,
           label=r"$\alpha_{\max} = 1 - 1/S_{\max}$ (upper bound, $\psi=1$)")
    ax.bar(x - 0.5*width, a_opt, width, color=OKABE_ITO["bluish_green"],
           label=r"Optimistic $\psi=0.53$")
    ax.bar(x + 0.5*width, a_cen, width, color=OKABE_ITO["blue"],
           label=r"Central $\psi=0.27$")
    ax.bar(x + 1.5*width, a_pes, width, color=OKABE_ITO["vermillion"], alpha=0.7,
           label=r"Pessimistic $\psi=0.10$")

    # Model baseline α = 0.20 reference line
    prim, shock, _ = mv.baseline()
    ax.axhline(shock.alpha, color="black", ls="--", lw=1.8, alpha=0.8,
               label=rf"Model baseline $\alpha = {shock.alpha}$")

    ax.set_xticks(x)
    ax.set_xticklabels(names, fontsize=9)
    ax.set_ylabel(r"Implied headcount consolidation $\alpha_{\mathrm{implied}} = 1 - 1/S$")
    ax.set_title(
        r"Empirical bridge --- two-channel mapping:"
        "\n"
        r"Published studies move $\alpha$ (headcount), not $\gamma$ (per-FTE output)."
        "\n"
        r"Channel B — augmentation-driven consolidation, fixed-output $\gamma_{\mathrm{equiv}} \equiv 1.0$"
    )
    ax.legend(loc="upper right", fontsize=8.5, framealpha=0.95)
    ax.grid(axis="y", alpha=0.3)
    ax.set_ylim(0, 0.8)

    plt.tight_layout()
    if save:
        path = FIG_DIR / "fig6_empirical_bridge.png"
        plt.savefig(path)
        print(f"Saved {path}")
    return fig


if __name__ == "__main__":
    print("Generating v2 Week 2+3 figures...")
    fig1_phase_diagram()
    fig2_omega_L_sensitivity()
    fig3_policy_counterfactuals()
    fig4_bhaduri_marglin()
    fig5_monte_carlo_two_panel()
    fig6_empirical_bridge()
    print(f"All figures saved to {FIG_DIR}")
