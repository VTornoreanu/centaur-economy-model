# Formal Derivation v2 — The AI–Consumption Threshold with Explicit AI Operating Costs

**v2 architecture (Week 2 Day 1 revision, 2026-12-02):**
- **Fix B static primitive**: pre-AI capital $K_0$ preserved; each non-reinstated worker reduces domestic value added by exactly $w_0$ (marginal labor product equals the wage, $MPL = w_0$). Fix A ($MPL = y_w = w_0/s$) treated only in Appendix B robustness.
- **Three-channel AI cost decomposition**: $\omega_L$ (domestic AI-sector labor) + $\omega_K$ (domestic AI-vendor capital) + $m$ (non-domestic / non-income leakage). $m = m_M + m_D$ separates imports ($m_M$) from capital depreciation ($m_D$).
- **Heterogeneous MPC**: distinct AI-sector labor MPC $c_{AI} \in [c_k, c_\ell]$ (AI engineers concentrated in top-decile, so $c_{AI} < c_\ell$).
- **Firm adoption constraint**: $\gamma \ge p_{AI}$ (using-firm positive-margin participation).
- **Two output thresholds**: gross-domestic $\gamma_{Y,G}$ (import leakage only) vs net-domestic $\gamma_{Y,N}$ (imports + depreciation).
- **Macro closure**: canonical Bhaduri–Marglin (1990, pp. 377–380) additive $(u, h)$ investment, $Y = C + I$ with endogenous output, autonomous $C_a, I_a(\alpha)$ calibrated so $y^*(0) = \bar Y_0$ and $C_0/\bar Y_0 \approx 0.68$.
- **Short-to-medium-run transition framing** (1–5 years): sticky nominal wages, lagged reinstatement, wide MPC asymmetry.
- **Nesting**: recovers v2 Week 1 at $(m=0, c_{AI}=c_\ell)$; recovers MoE 002 Fix B constant-$p_{AI}$ baseline at $(m=1, \omega_L=0)$.

Companion paper to SSRN 6631838. Supersedes Week 1 derivation after MoE 003 pre-review (Dec 2026).

---

## 1. Primitives

Let:
- $L_0$ = pre-AI labor force (normalized measure)
- $w_0 \equiv 1$ (wage numéraire — all other prices denominated in wage units; all dollar quantities scale linearly with $w_0$)
- $s \in (0,1)$ = pre-AI labor share: $s = w_0 L_0 / Y_0$
- $K_0$ = pre-AI capital stock
- $r_0$ = pre-AI rate of return on capital
- $r_0 K_0 = w_0 L_0 (1-s)/s$ = pre-AI capital income
- Pre-AI output: $\bar Y_0 = w_0 L_0 + r_0 K_0 = w_0 L_0/s$ ✓

**Fix B production primitive** (adopted for main text; Fix A in Appendix B):

Each displaced-and-not-reinstated worker reduces domestic value added by $w_0$ (competitive marginal product $MPL = w_0$). The pre-existing capital stock $K_0$ continues operating with reduced labor input but at scale, preserving $r_0 K_0$ as the "legacy" capital flow. This is the Fix B benchmark. See Appendix B for the $a \in [1, 1/s]$ nesting between Fix B ($a=1$) and Fix A ($a = 1/s$, average-product closure).

**Preference parameters (short-to-medium-run transition):**

- $c_\ell \in [0.45, 0.60]$ = MPC out of displaced/retained workers' wage income
  - Two-agent decomposition: $c_\ell = \lambda + (1-\lambda) c_p$, where $\lambda$ = hand-to-mouth share, $c_p$ = permanent-income MPC
  - Kaplan–Violante (2014) *transitory* fiscal transfer measurement supports $c_\ell \in [0.45, 0.60]$ as a 1–5 year **net** MPC on displacement-induced wage loss after partial UI replacement; see §10 for the correct UI formula (replacing wages, not scaling aggregate $c_\ell$).
- $c_k \in [0.10, 0.20]$ = MPC out of capital income
  - Di Maggio, Kermani & Majlesi (2020, *Journal of Finance*): MPC on unrealized capital gains ≈ 0.03–0.05; on distributed dividends ≈ 0.25–0.35.
  - Fagereng, Holm & Natvik (2021, *AEJ: Macroeconomics*): MPC heterogeneity from Norwegian lottery data.
  - Weighted-average, 1–3 year horizon with high corporate retention: $c_k \approx 0.12$.
- $c_{AI} \in [0.20, 0.50]$ = MPC out of domestic AI-sector labor income
  - AI engineers / semiconductor staff concentrated in top income deciles → lower MPC than displaced mid-skill workers.
  - Baseline: $c_{AI} \approx 0.30$.

**Assumption:** $c_\ell > c_{AI} \ge c_k > 0$. The paradox-generating ordering of MPCs.

---

## 2. AI shock parameterization — unified open-economy specification

AI adoption is parameterized by the exogenous tuple $(\alpha, \beta, \gamma, p_{AI}, \omega_L, \omega_K, m)$:

| Parameter | Range | Meaning |
|---|---|---|
| $\alpha$ | $[0,1]$ | Fraction of $L_0$ displaced by AI |
| $\beta$ | $[0,1]$ | Reinstatement rate: fraction of displaced workers reabsorbed into AI-complement tasks within same firm |
| $\gamma$ | $[p_{AI}, \infty)$ | AI gross output premium per displaced worker, in wage units; subject to firm participation $\gamma \ge p_{AI}$ |
| $p_{AI}$ | $[0, \infty)$ | AI operating cost per displaced worker, in wage units |
| $\omega_L$ | $[0, 1-m]$ | Share of $p_{AI}$ flowing to **domestic AI-sector labor** |
| $\omega_K$ | $[0, 1-m-\omega_L]$ | Share of $p_{AI}$ flowing to **domestic AI-vendor capital** |
| $m = m_M + m_D$ | $[0, 1]$ | Non-domestic / non-income leakage: $m_M$ = imports, $m_D$ = capital depreciation |

**Accounting identity:**
$$\omega_L + \omega_K + m = 1, \qquad m = m_M + m_D, \qquad \omega_L, \omega_K, m_M, m_D \ge 0$$

**Baseline calibration (US, 2026):** $\omega_L \approx 0.20, \omega_K \approx 0.30, m_M \approx 0.35, m_D \approx 0.15$.

**Baseline calibration (EU, 2026):** $\omega_L \approx 0.15, \omega_K \approx 0.20, m_M \approx 0.50, m_D \approx 0.15$ (higher chip import dependency).

**Special cases (nesting):**
- $m = 0, c_{AI} = c_\ell$: recovers v2 Week 1 formulation (closed economy, homogeneous AI-sector MPC).
- $m = 1, \omega_L = \omega_K = 0$: recovers MoE 002 Fix B with constant additive $p_{AI}$ as pure external cost.

---

## 3. Post-shock income flows (Fix B, $a=1$, static)

### 3.1 Employment and labor income

**Employment at using firms** (firms that deploy AI):
$$L_{\text{use}}(\alpha, \beta) = L_0 \cdot (1 - \alpha(1-\beta))$$

Interpretation: $\alpha L_0$ displaced, $\beta \alpha L_0$ reinstated into AI-complement tasks.

**Employment at AI vendor sector** (new AI supply-side jobs):
$$L_{AI}(\alpha, p_{AI}, \omega_L) = \omega_L \cdot p_{AI} \cdot \alpha L_0$$

Interpretation: of the $p_{AI} \alpha L_0$ AI operating cost, share $\omega_L$ pays domestic wages.

**Total labor income** (assuming sticky wage $w = w_0 = 1$ for all employed; endogenous wage robustness in Appendix A.3):
$$\boxed{W(\alpha) = w_0 L_0 + N \cdot [\omega_L p_{AI} - (1-\beta)]}$$

where $N \equiv w_0 \alpha L_0$ is the shock scale.

### 3.2 Output and capital income — Fix B derivation

Each non-reinstated displaced worker reduces domestic value added by $w_0$ (Fix B: $MPL = w_0$). The using-firm's AI operation produces $\gamma$ per displaced worker at cost $p_{AI}$, with fraction $m$ of that cost leaking abroad or to depreciation (non-income).

**Potential domestic Net Product** (preserves accounting identity $W + \Pi = \bar Y_N$):
$$\boxed{\bar Y_N(\alpha) = Y_0 + N \cdot [\gamma - (1-\beta) - m p_{AI}]}$$

**Potential domestic Gross Product** (adds back depreciation $m_D p_{AI} N$):
$$\boxed{\bar Y_G(\alpha) = \bar Y_N(\alpha) + N \cdot m_D p_{AI} = Y_0 + N \cdot [\gamma - (1-\beta) - m_M p_{AI}]}$$

**Capital income (net domestic):**
$$\boxed{\Pi_N(\alpha) = r_0 K_0 + N \cdot [(\gamma - p_{AI}) + \omega_K p_{AI}] = r_0 K_0 + N \cdot [\gamma - (\omega_L + m) p_{AI}]}$$

Decomposition of the AI-related capital flow:
- $(\gamma - p_{AI}) \cdot N$: using firm's net margin (profitable adoption requires $\gamma \ge p_{AI}$)
- $\omega_K p_{AI} \cdot N$: AI vendor's domestic capital income

**Identity check:** $W(\alpha) + \Pi_N(\alpha) = Y_0 + N[\gamma - (1-\beta) - m p_{AI}] = \bar Y_N(\alpha)$ ✓

The term $m p_{AI} N$ leaves domestic income (imports + depreciation), consistent with national accounts. This fixes the v2 Week 1 "broken window" pathology where $p_{AI}$ silently cancelled from $\bar Y$ via an unstated closed-economy assumption.

---

## 4. Aggregate consumption (heterogeneous MPC)

Let $W_{AI}(\alpha) = \omega_L p_{AI} N$ denote the AI-sector wage bill. The remaining labor income is $W_{\text{use}}(\alpha) = W(\alpha) - W_{AI}(\alpha)$, received by using-firm workers (both retained and reinstated) at MPC $c_\ell$. Capital change is $\Pi_N(\alpha) - r_0 K_0$, consumed at $c_k$.

$$C(\alpha) = C_0 + c_\ell \cdot [W_{\text{use}}(\alpha) - w_0 L_0] + c_{AI} \cdot W_{AI}(\alpha) + c_k \cdot [\Pi_N(\alpha) - r_0 K_0]$$

where $C_0 = c_\ell w_0 L_0 + c_k r_0 K_0$ is the pre-shock consumption level. (The $-w_0 L_0$ subtraction inside the $c_\ell$ bracket correctly isolates the labor-income *change*, avoiding double-counting the baseline wage bill which is already in $C_0$.)

Simplifying (substituting $W, \Pi_N$):

$$\boxed{C(\alpha) = C_0 + N \cdot \big[c_k \gamma - c_\ell (1-\beta) + (\omega_L (c_{AI} - c_k) - m c_k) p_{AI}\big]}$$

where $C_0 = c_\ell w_0 L_0 + c_k r_0 K_0$ is the pre-shock consumption level.

**Special-case verification:**
- Setting $m = 0, c_{AI} = c_\ell$: $C(\alpha) = C_0 + N[c_k \gamma - c_\ell(1-\beta) + \omega_L p_{AI}(c_\ell - c_k)]$ — exactly the v2 Week 1 formula. ✓
- Setting $m = 1, \omega_L = 0$: $C(\alpha) = C_0 + N[c_k \gamma - c_\ell(1-\beta) - c_k p_{AI}]$ — MoE 002 Fix B with constant $p_{AI}$. ✓

---

## 5. Thresholds — unified open-economy form

### 5.1 Output thresholds

**Net domestic output threshold** ($\partial \bar Y_N / \partial \alpha = 0$):
$$\boxed{\gamma_{Y,N} = (1-\beta) + m p_{AI}}$$

**Gross domestic output threshold** ($\partial \bar Y_G / \partial \alpha = 0$):
$$\boxed{\gamma_{Y,G} = (1-\beta) + m_M p_{AI}}$$

Depreciation ($m_D$) enters $\gamma_{Y,N}$ but not $\gamma_{Y,G}$. Use $\gamma_{Y,G}$ when the policy question is about gross GDP measurement (BEA Table 1.1.5); use $\gamma_{Y,N}$ when about domestic income distribution.

### 5.2 Consumption threshold

Setting $\partial C / \partial \alpha = 0$:
$$\boxed{\gamma_C = (1-\beta) \cdot \frac{c_\ell}{c_k} + \left[m - \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)\right] \cdot p_{AI}}$$

**Sign-signed sensitivity** (fixes v2 Week 1's broken-window pathology):
$$\frac{\partial \gamma_C}{\partial p_{AI}} = m - \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)$$

For **chip-importing economies** (EU: $m \approx 0.65, \omega_L \approx 0.15, c_{AI}/c_k \approx 2.5$): $\partial \gamma_C / \partial p_{AI} = 0.65 - 0.15 \cdot 1.5 = +0.425 > 0$ → higher AI costs **hurt** domestic demand (correct Post-Keynesian open-economy prediction).

For **autarkic economy** ($m = 0$): $\partial \gamma_C / \partial p_{AI} = -\omega_L(c_{AI}/c_k - 1) \le 0$ — AI costs partially recycled to domestic labor, lowering threshold. This is the only empirically realistic branch of the old v2 Week 1 claim.

### 5.3 Paradox window

Width (viable zone where firms adopt $\gamma \ge p_{AI}$ AND $\bar Y$ rises but $C$ falls):

$$\gamma_C - \gamma_{Y,N} = (1-\beta) \cdot \left(\frac{c_\ell}{c_k} - 1\right) - \omega_L p_{AI} \cdot \left(\frac{c_{AI}}{c_k} - 1\right)$$

**Proposition 1 (viable paradox existence).** The viable paradox zone $\mathcal{P}_N = (\max(\gamma_{Y,N}, p_{AI}), \gamma_C)$ is non-empty iff **both**:

1. **(Threshold ordering)** $\omega_L < \omega_L^* \equiv \dfrac{1-\beta}{p_{AI}} \cdot \dfrac{c_\ell - c_k}{c_{AI} - c_k}$
2. **(Profitable adoption)** $\gamma_C > p_{AI}$, equivalently $(1-\beta) c_\ell + (m - \omega_L(c_{AI}/c_k-1) - 1) c_k p_{AI} > 0$

### 5.4 Critical $\omega_L$ (ChatGPT R2 compact form)

$$\omega_{L,\text{crit}}^N = \frac{c_\ell (1-\beta) + c_k m p_{AI} - c_k \max\{\gamma_{Y,N}, p_{AI}\}}{(c_{AI} - c_k) p_{AI}} \quad (p_{AI} > 0, c_{AI} > c_k)$$

Intersect with feasible domain $[0, 1-m]$:
- $\omega_{L,\text{crit}}^N > 1 - m$: paradox cannot be dissolved by domestic industrial policy alone (combine with reinstatement or UBI).
- $\omega_{L,\text{crit}}^N \le 0$: paradox already absent at $\omega_L = 0$ (import leakage dominates).

**Baseline numerical** (US, $\beta=0.30, c_\ell=0.55, c_{AI}=0.30, c_k=0.12, m=0.50, p_{AI}=0.50$):

$\gamma_{Y,N} = 0.70 + 0.25 = 0.95$, $\gamma_C = 0.70 \cdot 4.58 + [0.50 - 0.20 \cdot 1.50] \cdot 0.50 = 3.21 + 0.10 = 3.31$, $\omega_L^* = (0.70/0.50) \cdot (0.43/0.18) = 3.34 \gg 1 - m = 0.50$. **Paradox is robust to feasible $\omega_L$ alone.**

---

## 6. Three regimes in $(\beta, \gamma)$ space — viable adoption only

| Regime | Condition | Economic interpretation |
|---|---|---|
| **Unprofitable** | $\gamma < p_{AI}$ | Firm does not adopt — mask on phase diagram |
| **Joint Contraction** | $p_{AI} \le \gamma < \gamma_{Y,N}$ | Both $\bar Y_N$ and $C$ fall as AI adoption rises |
| **Paradox Zone** | $\max(\gamma_{Y,N}, p_{AI}) < \gamma < \gamma_C$ | $\bar Y_N$ rises, $C$ falls — novel contribution |
| **Joint Expansion** | $\gamma > \gamma_C$ | Both $\bar Y_N$ and $C$ rise |

When $\gamma_C < \gamma_{Y,N}$ (which can occur for small $\beta$ combined with large $m, p_{AI}$), the regime between them becomes an *inverted paradox* ($C$ rises but $\bar Y_N$ falls) — robust regime classification is done by signs of $(\partial \bar Y_N / \partial \alpha, \partial C / \partial \alpha)$, not by inequalities between thresholds.

---

## 7. Macro closure — canonical Bhaduri–Marglin (1990) additive $(u, h)$

Static supply-side income flows do not close aggregate demand. To make $Y$ endogenous, we adopt the canonical Bhaduri–Marglin (1990, pp. 377–380) investment function with utilization $u$ and profit share $h$ entering **additively**:

$$I(\alpha) = I_a(\alpha) + i_u \cdot y^*(\alpha) + i_h \cdot \bar Y_N(\alpha) \cdot [h(\alpha) - h_0]$$

where:
- $y^*(\alpha)$ = endogenous realized output
- $u(\alpha) = y^*(\alpha) / \bar Y_N(\alpha)$ = capacity utilization
- $h(\alpha) = \Pi_N(\alpha) / \bar Y_N(\alpha)$ = profit share (potential, static); $h_0 = h(0)$
- $i_u \ge 0$ = investment response to utilization (demand channel)
- $i_h \ge 0$ = investment response to deviations in profit share (supply channel)
- $I_a(\alpha) = I_{a,0} + i_{AI} \alpha \bar Y_0$ = autonomous investment + explicit AI capex boom

**Endogenous income decomposition:** under realized output $y^*$ with static shares preserved:

$$W^*(\alpha) = (1 - h(\alpha)) y^*(\alpha), \qquad \Pi^*(\alpha) = h(\alpha) y^*(\alpha), \qquad W^* + \Pi^* \equiv y^*$$

**Consumption with heterogeneous MPC** (weighted by labor-mix shares $W_{\text{use}}/W$ and $W_{AI}/W$; macro benchmark uses $c_\ell$):

$$C = C_a + [c_\ell (1 - h(\alpha)) + c_k h(\alpha)] \cdot y^*(\alpha)$$

**Goods-market equilibrium** $y^* = C + I$ yields:

$$\boxed{y^*(\alpha) = \frac{C_a + I_a(\alpha) + i_h \bar Y_N(\alpha) [h(\alpha) - h_0]}{1 - i_u - c_\ell (1 - h(\alpha)) - c_k h(\alpha)}}$$

### 7.1 Pre-shock equilibrium calibration (fixes v2 Week 1 40% out-of-equilibrium bug)

At $\alpha = 0$: $h(0) = h_0$, so the numerator simplifies to $C_a + I_{a,0}$. Calibrate:

- $C_a = (0.68 - (c_\ell(1-h_0) + c_k h_0)) \cdot \bar Y_0$ so that $C_0 / \bar Y_0 = 0.68$ (US PCE/GDP)
- $I_{a,0}$ chosen so $y^*(0) = \bar Y_0$ (unity utilization, $u_0 = 1$):
  $$I_{a,0} = \bar Y_0 \cdot [1 - i_u - c_\ell(1-h_0) - c_k h_0] - C_a$$

Under this calibration, the pre-shock economy is in exact goods-market equilibrium. The v2 Week 1 $y^*(0) = 0.996 \ne Y_0 = 1.667$ pathology is eliminated.

### 7.2 Wage-led vs profit-led

Local sensitivity at $u^* = 1, \alpha = 0$: wage-led iff $c_\ell - c_k > i_h$, profit-led otherwise. Baseline $c_\ell = 0.55, c_k = 0.12, i_h = 0.15$: $0.43 > 0.15$ → **wage-led**.

### 7.3 Guardrails checked at every $\alpha$

1. Keynesian stability: $1 - i_u - c_\ell(1-h(\alpha)) - c_k h(\alpha) > 0$
2. Capacity bound: $0 < y^*(\alpha) \le \bar Y_N(\alpha)$ (if demand exceeds capacity, prices/inventories ration)
3. Accounting identity: $W^*(\alpha) + \Pi^*(\alpha) = y^*(\alpha) = C^*(\alpha) + I^*(\alpha)$ to $10^{-10}$

### 7.4 Open-economy closure — SNA 2025 reconciliation (Week 4 Day 2)

Per MoE 005 R2 — the depreciation flow $m_D p_{AI} N$ is **not** a balance-of-payments item but a consumption-of-fixed-capital (CFC) flow in the national accounts. The $NX$ identity must therefore distinguish import leakage from CFC:

**Gross identity** (if $I$ is gross capital formation):
$$y_G = C + I_G + NX, \qquad NX_{AI} = -m_M p_{AI} N$$
$$y_N = y_G - \text{CFC} = y_G - m_D p_{AI} N$$

**Net identity** (if $I$ is net investment):
$$y_N = C + I_N + NX = C + I_N - m_M p_{AI} N$$
$$I_G = I_N + \text{CFC}$$

Our main-text closure (§7, eqs. implemented in `model_v2.equilibrium_output_open`) uses the **net** form with $y_N$ as the state variable and $NX_{AI} = -m_M p_{AI} N$. Depreciation $m_D p_{AI} N$ **never enters $NX$**; it bridges $y_G \leftrightarrow y_N$ and $I_G \leftrightarrow I_N$. See `src/figaro_extraction.py` for the empirical CFC/$m_D$ extraction methodology from Eurostat FIGARO.

### 7.5 Capacity-rationing boundary

The BM demand equilibrium $y^*$ is a demand-constrained quantity that must satisfy capacity:

$$0 < y^*(\alpha) \le \bar Y_N(\alpha) \quad \Longleftrightarrow \quad u(\alpha) \in (0, 1]$$

When $y^* > \bar Y_N$ (inflationary demand excess), prices or inventories ration demand to $\bar Y_N$. Figures and tables that plot $y^* > \bar Y_N$ must flag this as unconstrained demand with a dashed capacity ceiling (per MoE 005 Fig 4 critique). In the implementation, `check_capacity_bound()` returns `capacity_binding: true` when this occurs; `model_v2.py` does not auto-ration but exposes the diagnostic to downstream code.

### 7.6 AI capex boom and the "temporary masking" of the paradox

With $i_{AI} > 0$, the AI investment boom $i_{AI} \alpha \bar Y_0$ can temporarily sustain $y^*(\alpha)$ while $C$ contracts (ChatGPT R2 observation). The effective-GDP paradox $(\Delta y^* > 0$ AND $\Delta C < 0)$ requires $\Delta I > -\Delta C$ at goods-market equilibrium — making the paradox horizon-dependent.

---

## 8. Baseline calibration (US transition, 2026)

| Parameter | Value | Source |
|---|---|---|
| $s$ | 0.60 | BEA NIPA Table 1.14 (corporate labor share, proprietor-adjusted) |
| $c_\ell$ | 0.55 | K&V (2014) transitory + displacement loss literature, 1–5 yr, net of UI $b=0.5$ |
| $c_{AI}$ | 0.30 | Top-decile income, Fagereng (2021) upper quartile |
| $c_k$ | 0.12 | Di Maggio (2020, *J. of Finance*): unrealized gains 0.03–0.05; weighted with retained earnings |
| $\beta_{SR}$ | 0.30 | Acemoglu-Restrepo (2019) *illustrative*, NOT a point estimate |
| $p_{AI}$ | 0.50 | 2026 frontier LLM per-FTE (bundled enterprise); range $[0.20, 0.60]$ |
| $\omega_L$ | 0.20 | US weighted: chip 0.15, electricity 0.05, AI engineers 0.30 (top-decile), data center ops 0.10 |
| $\omega_K$ | 0.30 | NVIDIA/OpenAI margins + domestic cloud providers |
| $m_M$ | 0.35 | Chip imports (TSMC/Samsung), model licensing |
| $m_D$ | 0.15 | GPU depreciation + server retirement, 3–5 year horizon |
| $i_u$ | 0.10 | Standard utilization sensitivity |
| $i_h$ | 0.15 | Post-Keynesian literature median |
| $i_{AI}$ | 0.08 | Tentative; $\alpha = 0.20$ → $i_{AI} \alpha \bar Y_0 \approx 1.6\%$ GDP additional investment |
| $h_0 = 1 - s$ | 0.40 | Pre-AI profit share |

**Computed baseline thresholds:**
$$\gamma_{Y,N} = 0.70 + 0.50 \cdot 0.50 = 0.95$$
$$\gamma_{Y,G} = 0.70 + 0.35 \cdot 0.50 = 0.875$$
$$\gamma_C = 0.70 \cdot (0.55/0.12) + [0.50 - 0.20 \cdot (0.30/0.12 - 1.0)] \cdot 0.50 = 3.21 + 0.10 = 3.31$$
$$\omega_L^* = (0.70 / 0.50) \cdot (0.55 - 0.12)/(0.30 - 0.12) = 1.40 \cdot 2.39 = 3.34 \gg 0.50 = 1 - m$$

**Paradox window: $(\max(0.95, 0.50), 3.31) = (0.95, 3.31)$, width 2.36.** Baseline $\gamma = 1.0$ sits in paradox zone, just above $\gamma_{Y,N}$.

---

## 9. Policy counterfactuals (corrected)

### 9.1 UBI (capital-tax-financed, redistributed to workers)

Rate $\tau_k$ on $\Pi_N$, redistributed at MPC $c_\ell$. Effective capital MPC:
$$\tilde c_k(\tau_k) = c_k(1 - \tau_k) + c_\ell \tau_k = c_k + \tau_k(c_\ell - c_k)$$

New threshold formula: substitute $c_k \to \tilde c_k$ in $\gamma_C$.

### 9.2 Automation tax (on AI net margin, redistributed)

Rate $\tau_{AI}$ on $\max(0, \gamma - p_{AI}) \alpha L_0$ (ChatGPT R3 refinement: no subsidy on losses):

$$\tilde c_{AI\_margin}(\tau_{AI}) = c_k + \tau_{AI}(c_\ell - c_k)$$

**Correction of v2 Week 1 published ranking:** at $\tau_{AI} = 0.30$, $\gamma_C^{\text{auto}} = 1.633$ (−42.7% vs baseline $2.85$), placing **automation tax at rank #2** (not #3 as stated in week1-build.pdf). To be regenerated in Week 2 Day 4.

### 9.3 Reinstatement subsidy

Direct lift $\beta \to \beta + \Delta\beta$. Lowers **both** $\gamma_{Y,N}$ and $\gamma_C$ proportionally:
$$\gamma_C^{\text{reinst}}(\Delta\beta) = (1-\beta-\Delta\beta) \cdot \frac{c_\ell}{c_k} + [m - \omega_L(c_{AI}/c_k - 1)] p_{AI}$$

At $\Delta\beta = 0.30$ (unified open-economy baseline $m=0.5$, $c_{AI}=0.30$, $c_k=0.12$): $\gamma_C^{\text{reinst}} = (1-0.60) \cdot (0.55/0.12) + [0.50 - 0.20 \cdot (0.30/0.12 - 1)] \cdot 0.50 = 1.933$ (−41.6% reduction, strongest single lever).

### 9.4 Industrial policy (CHIPS Act / onshoring)

Reduces $m$ into $\omega_L$ (domestic labor) at $dm = -d\omega_L$. **Both thresholds fall:**
$$d\gamma_{Y,N} / d\omega_L = -p_{AI} < 0, \qquad d\gamma_C / d\omega_L = -(c_{AI}/c_k) p_{AI} < 0$$

At $\omega_L: 0.20 \to 0.35, m: 0.50 \to 0.35$ (CHIPS Act):
$$\gamma_{Y,N}^{\text{chips}} = 0.70 + 0.35 \cdot 0.50 = 0.875$$
$$\gamma_C^{\text{chips}} = 3.21 + [0.35 - 0.35 \cdot 1.50] \cdot 0.50 = 3.21 - 0.0875 = 3.12$$

(−5.7% reduction. Modest single lever; complements reinstatement.)

**Correction of v2 Week 1 CHIPS Act double-count:** the old $2.85 \to 2.22$ computation incorrectly subtracted the full $0.35 \cdot 0.50 \cdot 3.58 = 0.63$. The correct calculation accounts for $\Delta \omega_L = +0.15$ (not $0.35$ itself), yielding $\gamma_C: 2.85 \to 2.58$ in v2 Week 1 convention, or $3.31 \to 3.12$ in v2 Week 2 unified convention.

### 9.5 Policy ranking by equal fiscal cost (Week 2 Day 4 deliverable)

Raw-lever rankings are apples-to-oranges. The honest comparison fixes fiscal cost (% of GDP) and ranks by $\Delta \gamma_C$. To be computed in Week 2 Day 4; pending.

---

## 10. UI replacement correction (Week 1 §1 error)

v2 Week 1 wrote $c_\ell^{\text{net}} = c_\ell (1 - b\alpha)$ — incorrect. UI is a **transfer** financed by taxation; it modifies household *disposable income* and therefore **consumption**, but does NOT change the physical **output** of displaced workers. The correct treatment: UI replaces fraction $b$ of displaced workers' lost wages via transfer, financed by a lump-sum tax on capital income at rate $\tau_{UI} = b(1-\beta)\alpha w_0 L_0 / \Pi_N$.

Effect on domestic income flows (static, Fix B, keeping physical output $\bar Y_N$ unchanged):
$$W^{UI}(\alpha) = w_0 L_0 + N \cdot [\omega_L p_{AI} - (1-b)(1-\beta)]$$
$$\Pi^{UI}_N(\alpha) = \Pi_N(\alpha) - b(1-\beta) N$$

**Output thresholds are UNCHANGED:** $\gamma_{Y,N}^{UI} = \gamma_{Y,N} = (1-\beta) + m p_{AI}$ (UI is a transfer, not real output).

**Consumption threshold shifts** (UI redistributes from capital $c_k$ to displaced workers $c_\ell$):
$$\gamma_C^{UI}(b) = (1-\beta)(1-b)\frac{c_\ell}{c_k} + b(1-\beta) + [m - \omega_L(c_{AI}/c_k - 1)] p_{AI}$$

(The second term reflects that redistributed UI transfers earn $c_\ell$ on workers' side and simultaneously subtract $c_k$ from capital income; the net effect is $(c_\ell - c_k) b(1-\beta)$ added to consumption.)

---

## 11. Appendix A — Formal proofs and robustness

### A.0 Standing hypotheses (H1–H4)

Throughout Appendix A, we assume:

- **(H1) Primitives & Numéraire:** $w_0 = 1$, $L_0 = 1$, pre-AI labor share $s \in (0, 1)$, $h_0 = 1 - s$, $Y_0 = 1/s$, $r_0 K_0 = (1-s)/s$.
- **(H2) MPC Ordering:** $0 < c_k \le c_{AI} < c_\ell < 1$ (strict baseline: $c_k < c_{AI} < c_\ell$).
- **(H3) AI Cost Simplex & Adoption:** $\alpha \in [0,1]$, $\beta \in [0,1)$, $p_{AI} > 0$, $\gamma \ge p_{AI}$ (firm participation at $a=1$), $\omega_L, \omega_K, m_M, m_D \ge 0$, $\omega_L + \omega_K + m = 1$ with $m = m_M + m_D$. Let $N = \alpha$ (with $w_0 = L_0 = 1$).
- **(H4) Static Factor Flows & Macro:** $W_{\text{use}}, W_{AI}, \Pi_N$ per §3; weighted MPC $\bar c(\alpha) = J(\alpha)/\bar Y_N(\alpha)$ where $J = c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N$; $D(\alpha) = 1 - i_u - \bar c(\alpha)$, $i_u, i_h, i_{AI} \ge 0$. The admissible non-negativity domain is $\mathcal{A}_+ = \{\alpha \in [0,1] : W_{\text{use}}(\alpha) \ge 0, W_{AI}(\alpha) \ge 0, \Pi_N(\alpha) \ge 0, \bar Y_N(\alpha) > 0\}$.

### A.1 Proof of Proposition 1 (viable paradox existence)

**Step 1: Threshold ordering.** $\gamma_C > \gamma_{Y,N}$ iff $(c_\ell/c_k - 1)(1-\beta) > \omega_L p_{AI}(c_{AI}/c_k - 1)$, giving $\omega_L < \omega_L^*$.

**Step 2: Profitable adoption.** $\gamma_C > p_{AI}$ iff $(1-\beta) c_\ell + [(m - \omega_L(c_{AI}/c_k-1)) - 1] c_k p_{AI} > 0$, i.e., $(1-\beta) c_\ell > (1 - m + \omega_L(c_{AI}/c_k-1)) c_k p_{AI}$. Expanding $1 - m = \omega_L + \omega_K$: $(1-\beta) c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$.

Combining: $\mathcal{P}_N \ne \varnothing$ iff both (i) $\omega_L < \omega_L^*$ and (ii) $(1-\beta) c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$. ∎

### A.2 Keynesian multiplier structure (quotient rule applied)

From Bhaduri–Marglin closure (§7), $y^* = A(\alpha) / D(\alpha)$, where $A(\alpha)$ is the numerator and $D(\alpha) = 1 - i_u - \bar c(\alpha)$. Applying the quotient rule:
$$\frac{\partial y^*}{\partial \alpha} = \frac{A'(\alpha) - y^*(\alpha) \cdot D'(\alpha)}{D(\alpha)}$$

where
$$A'(\alpha) = I_a'(\alpha) + i_h \cdot \frac{\partial [\bar Y_N (h - h_0)]}{\partial \alpha}$$
$$D'(\alpha) = -\bar c'(\alpha) = -(c_\ell - c_{AI}) \frac{\partial (W_{use}/\bar Y_N)}{\partial \alpha} - (c_{AI} - c_k) \frac{\partial (W_{AI}/\bar Y_N)}{\partial \alpha}$$

Numerator sign (incl. the $-y^* D'$ feedback term) determines whether $y^*$ rises; denominator positivity $D > 0$ is the Keynesian stability condition. For wage-led regimes with sufficient import leakage, the demand-side contraction dominates and $y^*$ falls with AI displacement. ∎

### A.3 Robustness: endogenous wages (corrected sign)

**Correction of v2 Week 1 Appendix A.3 sign error** (contradicted Keynes Ch. 19 / Kalecki):

Let $w = w_0(1 - \eta_w \alpha)$ with $\eta_w \ge 0$ (downward wage flexibility). Labor income:
$$W^{\text{flex}}(\alpha) = w_0(1-\eta_w\alpha) \cdot [L_0(1 - \alpha(1-\beta)) + \omega_L p_{AI} \alpha L_0 / w_0]$$

Holding $\bar Y_N(\alpha)$ fixed (Fix B), $\Pi_N = \bar Y_N - W^{\text{flex}}$ **rises** by $\eta_w w_0 L_0$ at $\alpha = 0$. Consumption derivative:
$$\left.\frac{\partial C}{\partial \alpha}\right|_{\alpha=0} = \text{(baseline)} - \eta_w (c_\ell - c_k) w_0 L_0$$

Since $c_\ell > c_k$, downward wage cuts **reduce** $\partial C / \partial \alpha$ **MORE negative**, equivalently **RAISE** $\gamma_C$:

$$\gamma_C^{\text{wage}}(\eta_w) = \gamma_C^{\text{base}} + \eta_w \cdot (c_\ell/c_k - 1)$$

Wage cuts **worsen** the demand contraction (Keynes 1936, Ch. 19; Kalecki 1971). v2 Week 1's claim that wage flexibility lowers $\gamma_C$ was sign-inverted. ∎

### A.4 Robustness: diminishing returns to AI

Replace $\gamma$ with $\gamma(\alpha) = \gamma_0 (1 - \phi \alpha), \phi \in [0,1]$ (AI replaces easy tasks first). Thresholds become implicit; numerical solution required.

### A.5 Proposition 2: Existence, Uniqueness, and Dynamic Stability of Open-Economy Equilibrium

**Proposition 2.** Under (H1)–(H4), define $\bar\alpha = \inf\{\alpha \in \mathcal{A}_+ : D(\alpha) \le 0\}$ (with $\bar\alpha = \sup \mathcal{A}_+$ if $D > 0$ on $\mathcal{A}_+$). If $D(0) > 0$:
1. On $[0, \bar\alpha) \cap \mathcal{A}_+$, $y^*_{\text{open}}(\alpha) = A(\alpha)/D(\alpha)$ is unique, continuous, and $C^\infty$.
2. Under Keynesian quantity adjustment $\dot y = \kappa(A(\alpha) - D(\alpha) y)$ with $\kappa > 0$ (α fixed), $y^*_{\text{open}}(\alpha)$ is globally asymptotically stable with rate $\kappa D(\alpha) > 0$.
3. **Sufficient global bound:** If $i_u + c_\ell < 1$, then $D(\alpha) \ge 1 - i_u - c_\ell > 0$ for *all* $\alpha \in \mathcal{A}_+$. Economic feasibility $0 < u(\alpha) \le 1$ holds additionally iff $0 < A(\alpha) \le D(\alpha) \bar Y_N(\alpha)$.

**Proof.** Step 1: On $\mathcal{A}_+$, the shares $(W_{\text{use}}, W_{AI}, \Pi_N)/\bar Y_N$ are non-negative and sum to 1, so $\bar c(\alpha) \in [c_k, c_\ell]$ is a genuine convex combination (crucial: without $\Pi_N \ge 0$, weights can exit $[0,1]$ and push $\bar c > c_\ell$). Step 2: $J, \bar Y_N$ are affine in $\alpha$ with $\bar Y_N > 0$, so $\bar c(\alpha), D(\alpha)$ are $C^\infty$ rational functions of $\alpha$. Step 3: On $[0, \bar\alpha) \cap \mathcal{A}_+$, $D > 0$; linear equation $A - D y = 0$ has unique root $y^* = A/D$, and $\dot y = -\kappa D (y - y^*) \Rightarrow y(t) - y^* = (y_0 - y^*) e^{-\kappa D t} \to 0$. Step 4: If $i_u + c_\ell < 1$, convexity of $\bar c$ in $[c_k, c_\ell]$ gives $D(\alpha) \ge 1 - i_u - c_\ell > 0$. ∎

*Note:* The implicit function theorem is unnecessary — goods-market equilibrium is linear in $y^*$, yielding the explicit rational function $y^* = A/D$.

### A.6 Proposition 3: Signed comparative statics — the open-economy ∂γ_C/∂p_AI

*(Scaffolding for Mihai Chiș, Week 4 Day 3)*

**Proposition.** Fix $(\beta, c_\ell, c_{AI}, c_k, \omega_L, \omega_K)$ with $c_\ell > c_{AI} \ge c_k > 0$. Then:
$$\frac{\partial \gamma_C}{\partial p_{AI}} = m - \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)$$
is strictly positive iff
$$m > \omega_L \cdot \left(\frac{c_{AI}}{c_k} - 1\right)$$

**Economic interpretation.** The LHS is total non-income leakage; RHS is domestic-labor MPC uplift scaled by AI-sector share. For chip-importing economies (high $m$, modest $\omega_L$, modest $c_{AI}/c_k$), the inequality strictly holds — higher AI operating cost contracts domestic consumption. For high-$\omega_L$ economies with substantial AI-sector wage share, the sign may reverse.

**Proof.** Direct differentiation of $\gamma_C = (1-\beta)(c_\ell/c_k) + [m - \omega_L(c_{AI}/c_k - 1)] p_{AI}$. The sign of $\partial \gamma_C / \partial p_{AI}$ is exactly $m - \omega_L(c_{AI}/c_k - 1)$ since $(1-\beta)(c_\ell/c_k)$ does not depend on $p_{AI}$. ∎

**Baseline numerical** (US: $m = 0.44, \omega_L = 0.20, c_{AI}/c_k = 2.5$):
$\partial \gamma_C / \partial p_{AI} = 0.44 - 0.20 \cdot 1.5 = +0.14 > 0$.
EU ($m = 0.65$): $+0.425 > 0$.
Romania ($m = 0.75$): $+0.59 > 0$.

All three I/O-calibrated economies satisfy the inequality.

### A.7 Proposition 4: Exact Open-Economy Onshoring Monotonicity

**Proposition 4.** Fix $(\alpha, \beta, \gamma, p_{AI}, \omega_L, m_D)$ with $\alpha p_{AI} > 0$, and vary $m_M$ with $d\omega_K = -dm_M$ to preserve $\omega_L + \omega_K + m_M + m_D = 1$. On any feasible capacity-bounded equilibrium ($\alpha \in \mathcal{A}_+$, $D(\alpha) > 0$, $0 < u(\alpha) \le 1$):

$$\boxed{\frac{\partial y^*_{\text{open}}}{\partial m_M} = -\frac{\alpha p_{AI}}{D(\alpha)}\,\Big[\,1 + i_h s - u(\alpha)\big(\bar c(\alpha) - c_k\big)\,\Big] < 0.}$$

**Proof (exact quotient rule).** Let $b \equiv \alpha p_{AI} > 0$. Under the simplex substitution $d\omega_K = -dm_M$ with other primitives fixed: $\partial W_{\text{use}}/\partial m_M = \partial W_{AI}/\partial m_M = 0$, while $\partial \bar Y_N / \partial m_M = \partial \Pi_N / \partial m_M = -b$. Using $\bar Y_N(h - h_0) = s \bar Y_N - W$ where $W = W_{\text{use}} + W_{AI}$ is invariant:

$$\frac{\partial A}{\partial m_M} = i_h s (-b) - b = -b(1 + i_h s) < 0$$

For $D = 1 - i_u - \bar c$, since $\bar c = (c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N)/\bar Y_N$:

$$\frac{\partial \bar c}{\partial m_M} = \frac{c_k(-b)\bar Y_N - J(-b)}{\bar Y_N^2} = \frac{b(\bar c - c_k)}{\bar Y_N} \implies \frac{\partial D}{\partial m_M} = -\frac{b(\bar c - c_k)}{\bar Y_N}$$

Quotient rule: $\partial y^*_{\text{open}}/\partial m_M = (A' - y^*_{\text{open}} D')/D$. Substituting $u = y^*_{\text{open}}/\bar Y_N$:

$$\frac{\partial y^*_{\text{open}}}{\partial m_M} = \frac{-b(1 + i_h s) - u(-b(\bar c - c_k))}{D} = -\frac{b}{D}\,\big[\,1 + i_h s - u(\bar c - c_k)\,\big]$$

**Sufficient strict negativity:** On $\mathcal{A}_+$ with $0 < u \le 1$, $\bar c \in [c_k, c_\ell] \subset [0,1)$, so $\bar c - c_k < 1$. Combined with $i_h s \ge 0$, we get $u(\bar c - c_k) < 1 \le 1 + i_h s$, yielding $\partial y^*_{\text{open}}/\partial m_M < 0$ strictly. ∎

**Numerical verification (canonical US baseline $m=0.45$, $\alpha = 0.20$, $D = 0.558$, $u = 0.944$, $\bar c = 0.342$):**
$$\frac{\partial y^*_{\text{open}}}{\partial m_M} = -\frac{0.10}{0.558} \cdot [1 + 0.15 \cdot 0.60 - 0.944 \cdot (0.342 - 0.12)] = -0.157777$$
Finite-difference (central, $\varepsilon = 10^{-6}$): $-0.157777$ (matches to 6 decimals ✓).

**Romania onshoring example** ($m_M : 0.60 \to 0.40$, exact): $\Delta y^*_{\text{open}} \approx 0.20 \cdot 0.169 = +0.0338$ wage units ≈ $+2.22\%$ on baseline $y^*_{\text{open}} \approx 1.53$ (not $+2.7\%$ as naive proof suggested — 27% overestimate in earlier sketch).

---

## 12. Appendix B — Fix A / Fix B nesting with marginal labor value $a$

Let $a \in [1, 1/s]$ parameterize the marginal labor value of displaced workers:
- $a = 1$: Fix B ($MPL = w_0$), adopted in main text
- $a = 1/s$: Fix A ($MPL = y_w = w_0/s$, average product)

**Key assumption on wage vs output incidence:** With sticky wages, displaced workers lose exactly $w_0$ regardless of $a$ (wage is unchanged). But potential output falls by $a \cdot w_0$ per non-reinstated worker. The extra $(a-1) w_0$ output loss is absorbed by **capital income** (reduced firm value added).

Under general $a$ with this incidence:
$$\bar Y_N^a(\alpha) = Y_0 + N \cdot [\gamma - a(1-\beta) - m p_{AI}]$$
$$\gamma_{Y,N}^a = a(1-\beta) + m p_{AI}$$
$$W^a(\alpha) = W(\alpha) \quad \text{(unchanged — sticky wage)}$$
$$\Pi_N^a(\alpha) = \Pi_N(\alpha) - (a-1)(1-\beta) \cdot N$$

Consumption threshold (capital absorbs the extra loss, earning MPC $c_k$):
$$\boxed{\gamma_C^a = \gamma_C^{a=1} + (a-1)(1-\beta)}$$

(Each extra unit of output loss to capital translates 1-for-1 into required γ, not weighted by MPC ratios, because the output threshold equation balances marginal income inflow against marginal output change.)

At baseline Fix A ($a = 1/s = 1.6667$, $s = 0.60$):
$$\gamma_{Y,N}^{FixA} = 1.6667 \cdot 0.70 + 0.50 \cdot 0.50 = 1.167 + 0.25 = 1.4167$$
$$\gamma_C^{FixA} = 3.3083 + (1.6667 - 1) \cdot 0.70 = 3.3083 + 0.4667 = 3.775$$

Baseline $\gamma = 1$ sits below $\gamma_{Y,N}^{FixA} = 1.42$ — **in Fix A, the economy is in Joint Contraction at $\gamma = 1$** (both $\bar Y_N$ and $C$ fall). The choice between Fix A and Fix B is thus economically consequential and must be defended by the production primitive, not left ambiguous. The **sign boundary** $\gamma_{Y,N}^a = 1$ occurs at $a^* = (1 - m p_{AI})/(1-\beta) = (1 - 0.25)/0.70 = 1.0714$. Measuring the true marginal output loss per non-reinstated worker is therefore a **first-order empirical priority** (Week 3 work package).

ROKE main text uses Fix B as benchmark; Fix A reported as robustness for completeness.

---

## 13. Empirical bridge — Acemoglu-Hulten task-cost mapping (Week 3 Day 1)

The model's AI output premium $\gamma$ is defined as *incremental output per **displaced-worker FTE**, in wage units* — a macro quantity. The empirical literature instead measures *task-level time savings* under AI assistance in randomized experiments. This section bridges the two using Acemoglu's (2025) Hulten-style aggregation.

### 13.1 Mapping

Let $t$ = proportional task time saved by AI assistance (empirical measurement). The corresponding **task-level upper bound** for $\gamma$ is:

$$\gamma_{\max}^{\text{task}} = \frac{t}{1-t}$$

This is the maximum $\gamma$ assuming (i) 100% of worker time is spent on the AI-automatable task, (ii) quality is retained, and (iii) full FTE replacement rather than augmentation.

**Realized macro $\gamma$** applies four scaling factors:

$$\boxed{\gamma_{\text{realized}} = \psi \cdot \frac{t}{1-t}, \qquad \psi = \text{exposure} \cdot \text{quality} \cdot \text{deployment} \cdot \text{adoption}}$$

- **Exposure share** $\in [0,1]$: fraction of worker time on AI-automatable tasks
- **Quality retention** $\in [0,1]$: AI output quality relative to human
- **Deployment realization** $\in [0,1]$: fraction of theoretical speedup realized in practice (coordination overhead, error correction)
- **Adoption depth** $\in [0,1]$: fraction of workflow actually using AI

**Hulten multi-task aggregation**: $\gamma_{\text{agg}} = \sum_i s_i \cdot t_i / (1-t_i)$ where $s_i$ are cost-share weights.

### 13.2 Four published empirical anchors

| Study | Domain | $t$ | Speedup $1/(1-t)$ | $\gamma_{\max}^{\text{task}}$ | Quality |
|---|---|---:|---:|---:|---|
| Noy-Zhang (2023) *Science* | Prof. writing | 0.40 | 1.67× | 0.667 | Improved |
| Peng et al. (2023) Copilot | Software (HTTP server) | 0.558 | 2.26× | 1.262 | Retained |
| Dell'Acqua et al. (2023) BCG | Consulting | 0.251 | 1.34× | 0.335 | Improved |
| Cui et al. (2024) Microsoft | Software (field, N=4867) | 0.206 | 1.26× | 0.259 | Retained |

### 13.3 Realized γ under three scenarios

Using baseline composite scaling:

$$\psi_{\text{optimistic}} = 0.70 \cdot 0.95 \cdot 0.80 \cdot 1.00 = 0.532$$
$$\psi_{\text{central}} = 0.50 \cdot 0.90 \cdot 0.60 \cdot 1.00 = 0.270$$
$$\psi_{\text{pessimistic}} = 0.30 \cdot 0.85 \cdot 0.50 \cdot 0.80 = 0.102$$

| Study | $\gamma_{\text{opt}}$ | $\gamma_{\text{central}}$ | $\gamma_{\text{pess}}$ |
|---|---:|---:|---:|
| Noy-Zhang | 0.355 | 0.180 | 0.068 |
| Peng/Copilot | **0.672** | 0.341 | 0.129 |
| Dell'Acqua/BCG | 0.178 | 0.090 | 0.034 |
| Cui/Microsoft | 0.138 | 0.070 | 0.026 |

### 13.4 Interpretation for the macro model baseline

The model baseline $\gamma = 1.0$ sits **ABOVE** the realistic realized range for **all four studies** at central scaling. Even Peng/Copilot (the most AI-amenable domain, software engineering) reaches only $\gamma = 0.672$ at **optimistic** scaling.

**Three implications for ROKE interpretation:**

1. **Baseline $\gamma = 1.0$ is an upper-bound illustrative scenario, not a central empirical projection.** The paper's paradox claim is STRENGTHENED under realistic lower $\gamma$: lower $\gamma$ places the economy deeper into the joint-contraction and unprofitable-adoption regions.

2. **Augmentation ≠ replacement.** Published studies measure AI augmentation (time-savings under assistance) with quality often retained or improved. Converting this to the model's $\gamma$ requires assuming autonomous task replacement AND full FTE substitution, which published evidence does NOT yet document at scale. The Humlum-Vestergaard (2025) Danish evidence of limited net displacement supports the view that realized $\gamma$ at the firm level is much lower than $\gamma_{\max}^{\text{task}}$.

3. **Sector-specific calibration matters.** Software (Peng, Cui) is the AI-amenable high outlier; management consulting (Dell'Acqua) and writing (Noy-Zhang) show $\gamma_{\max}^{\text{task}} < 0.70$. Cross-sector heterogeneity in $\gamma$ is a first-order empirical priority for WP1.

### 13.5 Empirical bridge code

Reproducible module at `src/empirical_bridge.py`. Verified by 18 pytest assertions (see `tests/test_empirical_bridge.py`), including:
- Formula correctness: $\gamma_{\max}^{\text{task}} = t/(1-t)$ for all four studies
- Realization scaling monotonicity: optimistic > central > pessimistic
- Hulten aggregation with simplex-normalized shares
- Model baseline $\gamma = 1.0$ exceeds realistic $\gamma$ for all studies at central $\psi$

The table is auto-generated via `build_empirical_table()` and exported into `metrics.json` for cross-document consistency guards.

---

## 14. Summary of key equations (unified, Week 2 Day 1)

| Equation | Formula |
|---|---|
| Accounting | $\omega_L + \omega_K + m = 1$, $m = m_M + m_D$ |
| Firm participation | $\gamma \ge p_{AI}$ |
| Labor income | $W = w_0 L_0 + N(\omega_L p_{AI} - (1-\beta))$ |
| Capital income | $\Pi_N = r_0 K_0 + N(\gamma - (\omega_L + m) p_{AI})$ |
| Net output | $\bar Y_N = Y_0 + N(\gamma - (1-\beta) - m p_{AI})$ |
| Consumption | $C = C_0 + N[c_k \gamma - c_\ell(1-\beta) + (\omega_L(c_{AI} - c_k) - m c_k) p_{AI}]$ |
| Output threshold (net) | $\gamma_{Y,N} = (1-\beta) + m p_{AI}$ |
| Output threshold (gross) | $\gamma_{Y,G} = (1-\beta) + m_M p_{AI}$ |
| Consumption threshold | $\gamma_C = (1-\beta)(c_\ell/c_k) + [m - \omega_L(c_{AI}/c_k - 1)] p_{AI}$ |
| Critical $\omega_L$ | $\omega_L^* = ((1-\beta)/p_{AI}) \cdot (c_\ell - c_k)/(c_{AI} - c_k)$ |
| Signed MC-sensitivity | $\partial \gamma_C / \partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$ |
| BM equilibrium | $y^* = [C_a + I_a(\alpha) + i_h \bar Y_N(\alpha)(h(\alpha) - h_0)] / [1 - i_u - c_\ell(1-h(\alpha)) - c_k h(\alpha)]$ |
| Accounting (BM) | $W^* + \Pi^* = y^* = C^* + I^*$ |

---

## 15. Nesting verification (Week 2 Day 1 acceptance criteria)

**v2 Week 1 recovery** at $(m = 0, c_{AI} = c_\ell)$:
- $\gamma_{Y,N} = (1-\beta) + 0 = 1 - \beta$ ✓
- $\gamma_C = (1-\beta)(c_\ell/c_k) + [0 - \omega_L(c_\ell/c_k - 1)] p_{AI} = (1-\beta)(c_\ell/c_k) - \omega_L p_{AI}(c_\ell/c_k - 1)$ ✓

**MoE 002 Fix B recovery** at $(m = 1, \omega_L = \omega_K = 0)$ (pure external cost):
- $\gamma_{Y,N} = (1-\beta) + p_{AI}$ ✓ (matches MoE 002 ChatGPT η-nested baseline)
- $\gamma_C = (1-\beta)(c_\ell/c_k) + p_{AI}$ ✓

**Week 2 Day 1 deliverable: verified numerically to $10^{-12}$ via SymPy in `tests/test_derivation_identities.py`.** See accompanying test file.
