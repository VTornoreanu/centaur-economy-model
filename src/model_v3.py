"""v3.0 model with endogenous γ(α) task-based productivity.

Extends model_v2.py by replacing scalar γ with a pluggable GammaFunction.
Preserves v2.0 as special case (ConstantGamma).

Four functional forms per paper v2.2:
- LinearGamma (Form A)
- ExponentialGamma (Form B, normalized)
- PowerLawGamma (Form C)
- LogisticGamma (Form D, for jagged frontier)

Three thresholds per Prop 5-7:
- alpha_star: γ(α*) = γ_Y,N (social output peak)
- alpha_J_star: clip(γ⁻¹(γ_C), 0, 1) (social consumption peak, clamped)
- alpha_firm: clip(γ⁻¹(p_AI), 0, 1) (private equilibrium adoption)

All formulas follow nonparametric Props 5*-7* with form-specific specializations.
"""
from __future__ import annotations

import math
from dataclasses import dataclass
from typing import Protocol

from scipy.optimize import brentq


class GammaFunction(Protocol):
    """Endogenous γ(α) functional form.

    All implementations must be continuous and strictly decreasing on [0, 1]
    for Props 5*-7* to apply.
    """

    def gamma(self, u: float) -> float:
        """Marginal productivity at task u (the u-th wage-bill quantile)."""
        ...

    def gamma_bar(self, alpha: float) -> float:
        """Aggregate productivity at adoption α = (1/α) ∫₀^α γ(u) du."""
        ...

    def gamma_max(self) -> float:
        """Upper asymptote γ(0)."""
        ...

    def gamma_min(self) -> float:
        """Lower asymptote γ(1)."""
        ...


@dataclass(frozen=True)
class LinearGamma:
    """Form A: γ(u) = γ_max − (γ_max − γ_min)·u.

    Simplest form, closed-form thresholds via NP.4 / Form A corollary.
    """
    gm_max: float
    gm_min: float

    def __post_init__(self):
        assert self.gm_max > self.gm_min >= 0, "need γ_max > γ_min ≥ 0"

    def gamma(self, u: float) -> float:
        if u <= 0:
            return self.gm_max
        if u >= 1:
            return self.gm_min
        return self.gm_max - (self.gm_max - self.gm_min) * u

    def gamma_bar(self, alpha: float) -> float:
        if alpha <= 0:
            return self.gm_max
        if alpha >= 1:
            # ∫₀¹ γ(u) du / 1 = γ_max − Δ/2 = (γ_max + γ_min) / 2
            return (self.gm_max + self.gm_min) / 2
        return self.gm_max - (self.gm_max - self.gm_min) * alpha / 2

    def gamma_max(self) -> float:
        return self.gm_max

    def gamma_min(self) -> float:
        return self.gm_min


@dataclass(frozen=True)
class ExponentialGamma:
    """Form B: γ(u) = γ_min + (γ_max − γ_min)·(exp(−κu) − exp(−κ)) / (1 − exp(−κ)).

    Normalized so γ(0) = γ_max exactly, γ(1) = γ_min exactly.
    """
    gm_max: float
    gm_min: float
    kappa: float

    def __post_init__(self):
        assert self.gm_max > self.gm_min >= 0
        assert self.kappa > 0

    def gamma(self, u: float) -> float:
        if u <= 0:
            return self.gm_max
        if u >= 1:
            return self.gm_min
        # MoE 015 B10 fix: κ→0 limit uses linear form (avoids 0/0 at small κ)
        if self.kappa < 1e-8:
            return self.gm_max - (self.gm_max - self.gm_min) * u
        denom = 1 - math.exp(-self.kappa)
        return self.gm_min + (self.gm_max - self.gm_min) * (
            math.exp(-self.kappa * u) - math.exp(-self.kappa)
        ) / denom

    def gamma_bar(self, alpha: float) -> float:
        if alpha <= 0:
            return self.gm_max
        # MoE 015 R2 B10 fix: tiny-α cancellation guard
        if alpha <= 1e-12:
            return self.gamma(0.0)
        # MoE 015 R1 B10 fix: κ→0 limit uses linear form (triangle integral)
        if self.kappa < 1e-8:
            return self.gm_max - (self.gm_max - self.gm_min) * alpha / 2
        denom = 1 - math.exp(-self.kappa)
        integral = (1 - math.exp(-self.kappa * alpha)) / self.kappa - alpha * math.exp(-self.kappa)
        return self.gm_min + (self.gm_max - self.gm_min) / alpha * integral / denom

    def gamma_max(self) -> float:
        return self.gm_max

    def gamma_min(self) -> float:
        return self.gm_min


@dataclass(frozen=True)
class PowerLawGamma:
    """Form C: γ(u) = γ_min + (γ_max − γ_min)·(1 − u)^η.

    η=1 reduces to Form A. η>1 convex-decreasing (fatter tail).
    """
    gm_max: float
    gm_min: float
    eta: float

    def __post_init__(self):
        assert self.gm_max > self.gm_min >= 0
        assert self.eta > 0

    def gamma(self, u: float) -> float:
        if u <= 0:
            return self.gm_max
        if u >= 1:
            return self.gm_min
        return self.gm_min + (self.gm_max - self.gm_min) * (1 - u) ** self.eta

    def gamma_bar(self, alpha: float) -> float:
        if alpha <= 0:
            return self.gm_max
        # MoE 015 R2 B10 fix: tiny-α cancellation guard
        if alpha <= 1e-12:
            return self.gamma(0.0)
        if alpha >= 1:
            # Full integration: (1/1)·∫₀¹ γ(u) du = γ_min + (γ_max − γ_min)/(η+1)
            return self.gm_min + (self.gm_max - self.gm_min) / (self.eta + 1)
        integral = (1 - (1 - alpha) ** (self.eta + 1)) / (self.eta + 1)
        return self.gm_min + (self.gm_max - self.gm_min) / alpha * integral

    def gamma_max(self) -> float:
        return self.gm_max

    def gamma_min(self) -> float:
        return self.gm_min


@dataclass(frozen=True)
class LogisticGamma:
    """Form D: γ(u) = γ_min + (γ_max − γ_min) / (1 + exp(k·(u − x₀))).

    Captures Dell'Acqua "jagged frontier" plateau-then-cliff.
    k = cliff steepness, x₀ = inflection point.
    """
    gm_max: float
    gm_min: float
    k: float
    x0: float

    def __post_init__(self):
        assert self.gm_max > self.gm_min >= 0
        assert self.k > 0
        assert 0 < self.x0 < 1

    def gamma(self, u: float) -> float:
        # Overflow-safe sigmoid: 1/(1+exp(z)) using stable form
        z = self.k * (u - self.x0)
        if z >= 0:
            sigma = math.exp(-z) / (1.0 + math.exp(-z))
        else:
            sigma = 1.0 / (1.0 + math.exp(z))
        return self.gm_min + (self.gm_max - self.gm_min) * sigma

    def gamma_bar(self, alpha: float) -> float:
        if alpha <= 0:
            # lim α→0⁺ γ̄(α) = γ(0), not the γ_max asymptote
            return self.gamma(0.0)
        # MoE 015 R2 B10 fix: tiny-α cancellation guard (log-sum-exp loses precision)
        if alpha <= 1e-12:
            return self.gamma(0.0)
        # Overflow-safe log-sum-exp: use softplus(z) = log(1+exp(z))
        # stable form: max(z, 0) + log(1 + exp(-|z|))
        def _softplus(z: float) -> float:
            return max(z, 0.0) + math.log(1.0 + math.exp(-abs(z)))
        log_term = _softplus(self.k * self.x0) - _softplus(-self.k * (alpha - self.x0))
        return self.gm_min + (self.gm_max - self.gm_min) / (self.k * alpha) * log_term

    def gamma_max(self) -> float:
        return self.gm_max

    def gamma_min(self) -> float:
        return self.gm_min


@dataclass(frozen=True)
class ConstantGamma:
    """v2.0 backward-compatibility: γ(u) ≡ γ_const for all u.

    Trivially satisfies gamma_bar(α) = γ_const. Not strictly decreasing →
    Props 5*-7* give degenerate thresholds (0 or 1), as expected.
    """
    gm_const: float

    def gamma(self, u: float) -> float:
        return self.gm_const

    def gamma_bar(self, alpha: float) -> float:
        return self.gm_const

    def gamma_max(self) -> float:
        return self.gm_const

    def gamma_min(self) -> float:
        return self.gm_const


# ────────────────────────────────────────────────────────────
# Threshold solvers (Props 5*-7* nonparametric)
# ────────────────────────────────────────────────────────────


def _invert_gamma(gf: GammaFunction, target: float) -> float:
    """Solve γ(α) = target for α ∈ [0, 1], clamped to [0, 1]."""
    g0, g1 = gf.gamma(0.0), gf.gamma(1.0)
    if target >= g0:
        return 0.0  # corner / no interior root
    if target <= g1:
        return 1.0  # saturated
    return brentq(lambda u: gf.gamma(u) - target, 0.0, 1.0, xtol=1e-10)


def alpha_star(gf: GammaFunction, gamma_Y_N: float) -> float:
    """Prop 5* social output peak: γ(α*) = γ_Y,N, clamped."""
    return _invert_gamma(gf, gamma_Y_N)


def alpha_J_star(gf: GammaFunction, gamma_C: float) -> float:
    """Prop 6* social consumption peak: clamped γ⁻¹(γ_C)."""
    return _invert_gamma(gf, gamma_C)


def alpha_firm(gf: GammaFunction, p_AI: float) -> float:
    """Prop 7* private equilibrium adoption: clamped γ⁻¹(p_AI)."""
    return _invert_gamma(gf, p_AI)


def three_thresholds(
    gf: GammaFunction, gamma_Y_N: float, gamma_C: float, p_AI: float
) -> dict:
    """Return all three thresholds + gap diagnostics."""
    aJ = alpha_J_star(gf, gamma_C)
    aS = alpha_star(gf, gamma_Y_N)
    aF = alpha_firm(gf, p_AI)
    return {
        "alpha_J_star": aJ,
        "alpha_star": aS,
        "alpha_firm": aF,
        "prudence_gap": aS - aJ,
        "market_failure_gap": aF - aS,
        "ordering_holds": (aJ <= aS + 1e-9) and (aS <= aF + 1e-9),
    }


# ────────────────────────────────────────────────────────────
# Example: US baseline reproducing Day 2 numerical results
# ────────────────────────────────────────────────────────────

if __name__ == "__main__":
    # v2.0 canonical US baseline
    GAMMA_Y_N_US = 0.925
    GAMMA_C_US = 3.2833
    P_AI_US = 0.50

    forms = {
        "A Linear (γ_max=3, γ_min=0.5)": LinearGamma(3.0, 0.5),
        "B Exponential (κ=2)": ExponentialGamma(3.0, 0.5, 2.0),
        "C Power Law (η=2)": PowerLawGamma(3.0, 0.5, 2.0),
        "D Logistic Dell'Acqua": LogisticGamma(1.40, 0.81, 12.0, 0.65),
    }

    print(f"{'Form':<35} α_J*    α*     α_firm   gap_mkt")
    print("─" * 70)
    for name, gf in forms.items():
        t = three_thresholds(gf, GAMMA_Y_N_US, GAMMA_C_US, P_AI_US)
        print(
            f"{name:<35} "
            f"{t['alpha_J_star']:.3f}   "
            f"{t['alpha_star']:.3f}  "
            f"{t['alpha_firm']:.3f}    "
            f"{t['market_failure_gap']:.3f}"
        )
