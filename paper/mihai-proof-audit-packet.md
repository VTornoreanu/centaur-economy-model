---
title: "Mathematical Proof Audit Packet"
subtitle: "The AI–Consumption Threshold (v2.0) — for Prof. Mihai Chiș"
author: "Virgil Tornoreanu, BBA, MSc. DS \\& BA (Independent researcher, Timișoara)"
date: "December 2026 — target sign-off Wed 16 Dec 2026 (hard gate Fri 18 Dec 2026)"
geometry: "paperwidth=8.5in, paperheight=11in, margin=0.7in"
fontsize: 10pt
mainfont: "STIX Two Text"
mathfont: "STIX Two Math"
monofont: "Menlo"
header-includes:
  - \usepackage{amsmath,amssymb}
  - \usepackage{booktabs}
  - \usepackage{array}
  - \usepackage{xcolor}
  - \usepackage{framed}
  - \usepackage{hyperref}
  - \hypersetup{colorlinks=true,linkcolor=blue}
  - \setlength{\parskip}{0.3em}
  - \setlength{\parindent}{0pt}
---

**Document:** Mathematical Proof Audit Packet — *The AI–Consumption Threshold (v2.0)*
**Pentru:** Mihai Chiș (Facultatea de Informatică, UVT)
**Scop:** verificare formală Propoziții 1–4 + nesting Anexa B (estimat 4–6 ore)
**Țintă semnătură:** mercuri 16 decembrie 2026 (rezervă hard vineri 18 decembrie)
**Jurnal țintă:** *Review of Keynesian Economics* (rezerve: *SCED*, *Metroeconomica*)

---

## Page 1 — Standing Hypotheses and Formal Proposition Statements

### Standing Hypotheses (H1–H4)

- **(H1) Primitives & Numéraire:** $w_0 = 1$, $L_0 = 1$, pre-AI labor share $s \in (0,1)$, $h_0 = 1 - s$, pre-AI output $Y_0 = 1/s$, legacy capital income $r_0 K_0 = (1-s)/s$.
- **(H2) MPC Ordering:** $0 < c_k \le c_{AI} < c_\ell < 1$ (strict baseline: $c_k < c_{AI} < c_\ell$).
- **(H3) AI Cost Simplex & Adoption:** $\alpha \in [0,1]$, $\beta \in [0,1)$, $p_{AI} > 0$, $\gamma \ge p_{AI}$ (using-firm participation under Fix B, $a=1$), $\omega_L, \omega_K, m_M, m_D \ge 0$ with $m = m_M + m_D$, $\omega_L + \omega_K + m = 1$. Let $N \equiv w_0 \alpha L_0 = \alpha$.
- **(H4) Static Factor Flows & Macro Closure:**
  $$W_{\text{use}}(\alpha) = 1 - \alpha(1-\beta), \quad W_{AI}(\alpha) = \omega_L p_{AI} \alpha, \quad \Pi_N(\alpha) = \tfrac{1-s}{s} + \alpha[\gamma - (\omega_L + m) p_{AI}]$$
  $$\bar Y_N(\alpha) = W_{\text{use}} + W_{AI} + \Pi_N = Y_0 + \alpha[\gamma - (1-\beta) - m p_{AI}], \quad \bar Y_G = \bar Y_N + m_D p_{AI} \alpha$$

  Static potential consumption $J(\alpha) = c_\ell W_{\text{use}} + c_{AI} W_{AI} + c_k \Pi_N$. Weighted MPC $\bar c(\alpha) = J/\bar Y_N$. Profit share $h = \Pi_N/\bar Y_N$. Open-economy Bhaduri–Marglin equilibrium:
  $$y^*_{\text{open}}(\alpha) = \frac{A(\alpha)}{D(\alpha)}, \qquad A(\alpha) = C_a + I_{a,0} + i_{AI}\alpha Y_0 + i_h \bar Y_N(h - h_0) - m_M p_{AI} \alpha$$
  $$D(\alpha) = 1 - i_u - \bar c(\alpha), \qquad i_u, i_h, i_{AI} \ge 0$$

  Admissible domain $\mathcal{A}_+ = \{\alpha \in [0,1] : W_{\text{use}}, W_{AI}, \Pi_N \ge 0, \bar Y_N > 0\}$. Autocalibration: $(C_a, I_{a,0})$ chosen so $y^*_{\text{open}}(0) = Y_0$ and $C^*(0)/Y_0 = 0.68$. Realized consumption $C^*_{\text{open}}(\alpha) = C_a + \bar c(\alpha) y^*_{\text{open}}(\alpha)$ satisfies $\Delta C^*_{\text{open}} = \Delta J + \bar c(\alpha)[y^*_{\text{open}}(\alpha) - \bar Y_N(\alpha)]$.

### Formal Statements

**Proposition 1 (Viable Paradox Existence & Non-Existence of Strict Inverted Paradox).**
Let $\gamma_{Y,N} = (1-\beta) + m p_{AI}$ and $\gamma_C = (1-\beta)\tfrac{c_\ell}{c_k} + [m - \omega_L(\tfrac{c_{AI}}{c_k} - 1)] p_{AI}$. Under (H1)–(H4):

1. The viable paradox zone $\mathcal{P}_N = (\max\{\gamma_{Y,N}, p_{AI}\}, \gamma_C)$ is non-empty iff **both** (i) $(1-\beta)(c_\ell - c_k) > \omega_L p_{AI}(c_{AI} - c_k)$ (equivalently $\omega_L < \omega_L^*$ when $c_{AI} > c_k$), and (ii) $(1-\beta) c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$.
2. On viable adoption $\gamma \ge p_{AI}$, a **strictly inverted paradox** ($\partial\bar Y_N/\partial\alpha < 0$ *and* $\partial J/\partial\alpha > 0$) **cannot exist**.

**Proposition 2 (Existence, Uniqueness, and Dynamic Stability).**
Define $\bar\alpha = \inf\{\alpha \in \mathcal{A}_+ : D(\alpha) \le 0\}$ (with $\bar\alpha = \sup \mathcal{A}_+$ if $D > 0$ throughout). If $D(0) > 0$:

1. On $[0, \bar\alpha) \cap \mathcal{A}_+$, $y^*_{\text{open}}(\alpha) = A/D$ is unique, continuous, $C^\infty$.
2. Under $\dot y = \kappa(A - D y)$ with $\kappa > 0$ (fixed $\alpha$), $y^*_{\text{open}}$ is globally asymptotically stable with rate $\kappa D(\alpha) > 0$.
3. **Sufficient global bound:** If $i_u + c_\ell < 1$, then $D(\alpha) \ge 1 - i_u - c_\ell > 0$ for all $\alpha \in \mathcal{A}_+$. Economic feasibility $0 < u \le 1$ iff $0 < A(\alpha) \le D(\alpha) \bar Y_N(\alpha)$.

**Proposition 3 (Signed Cost-Sensitivity & Simplex Onshoring Dominance).**
Under (H1)–(H4):

1. $\partial\gamma_C/\partial p_{AI} = m - \omega_L(c_{AI}/c_k - 1)$ (and $\partial J/\partial p_{AI} = -\alpha c_k \cdot \partial\gamma_C/\partial p_{AI}$), strictly positive iff $m > \omega_L(c_{AI}/c_k - 1)$.
2. Along the simplex $\omega_L + \omega_K + m = 1$: domestic labor onshoring ($dm = -d\omega_L$) yields $d\gamma_C/d\omega_L = -(c_{AI}/c_k) p_{AI} < 0$; capital onshoring ($dm = -d\omega_K$) yields $d\gamma_C/d\omega_K = -p_{AI} < 0$. Labor onshoring dominates capital onshoring by factor $c_{AI}/c_k > 1$.

**Proposition 4 (Exact Open-Economy Onshoring Monotonicity).**
Fix $(\alpha, \beta, \gamma, p_{AI}, \omega_L, m_D)$ with $\alpha p_{AI} > 0$, and vary $m_M$ with $d\omega_K = -dm_M$. On $\alpha \in \mathcal{A}_+$ with $D > 0, 0 < u \le 1$:

$$\boxed{\frac{\partial y^*_{\text{open}}}{\partial m_M} = -\frac{\alpha p_{AI}}{D(\alpha)}\big[1 + i_h s - u(\alpha)(\bar c(\alpha) - c_k)\big] < 0}$$

\newpage

## Page 2 — Proof Sketches and Admissibility

### Proof 1 (Prop 1)
1. $\gamma_C > \gamma_{Y,N} \iff c_k(\gamma_C - \gamma_{Y,N}) = (1-\beta)(c_\ell - c_k) - \omega_L p_{AI}(c_{AI} - c_k) > 0$. Valid even at $c_{AI} = c_k$ (then LHS $= (1-\beta)(c_\ell - c_k) > 0$ since $\beta < 1, c_\ell > c_k$).

2. $\gamma_C > p_{AI} \iff (1-\beta)c_\ell + [m - 1 - \omega_L(c_{AI}/c_k - 1)] c_k p_{AI} > 0$. Using $1 - m = \omega_L + \omega_K$: $(1-\beta)c_\ell > (\omega_L c_{AI} + \omega_K c_k) p_{AI}$.

3. *No strict inverted paradox on $\gamma \ge p_{AI}$:* Assume $\gamma \ge p_{AI}$ and $\partial\bar Y_N/\partial\alpha < 0$, i.e., $\gamma < (1-\beta) + m p_{AI}$. Then $p_{AI} < (1-\beta) + m p_{AI} \implies 1-\beta > (1-m)p_{AI} = (\omega_L + \omega_K) p_{AI} \ge \omega_L p_{AI}$. Substituting into Step 1: $c_k(\gamma_C - \gamma_{Y,N}) > \omega_L p_{AI}(c_\ell - c_{AI}) \ge 0 \implies \gamma < \gamma_{Y,N} < \gamma_C \implies \partial J/\partial\alpha < 0$. Contradiction with $\partial J/\partial\alpha > 0$. $\blacksquare$

### Proof 2 (Prop 2 & Corrected Multiplier Derivative)
1. On $\mathcal{A}_+$, weights $(W_{\text{use}}/\bar Y_N, W_{AI}/\bar Y_N, \Pi_N/\bar Y_N)$ are non-negative and sum to 1, so $\bar c(\alpha) \in [c_k, c_\ell]$ is a convex combination (critical: without $\Pi_N \ge 0$, weights can exit $[0,1]$ and push $\bar c > c_\ell$).

2. $J, \bar Y_N$ affine in $\alpha$ with $\bar Y_N > 0$, so $\bar c, D$ are $C^\infty$ rational in $\alpha$. Any root $\bar\alpha$ of $D = 0$ solves linear $(1 - i_u)\bar Y_N(\alpha) - J(\alpha) = 0$.

3. On $[0, \bar\alpha) \cap \mathcal{A}_+$, $D > 0$, so $A - Dy = 0$ has unique $C^\infty$ root $y^* = A/D$. $\dot y = -\kappa D(y - y^*)$ yields $y(t) - y^* = (y_0 - y^*) e^{-\kappa D t} \to 0$ exponentially.

4. If $i_u + c_\ell < 1$: $\bar c \le c_\ell \implies D \ge 1 - i_u - c_\ell > 0$. Capacity $0 < u \le 1 \iff 0 < A \le D \bar Y_N$.

5. *Corrected A.2 multiplier derivative:*
$$A'(\alpha) = i_{AI} Y_0 + i_h \frac{\partial[\bar Y_N(h - h_0)]}{\partial\alpha} - m_M p_{AI}, \quad D'(\alpha) = -\bar c'(\alpha)$$
with $\bar c = c_k + (c_\ell - c_k)\tfrac{W_{\text{use}}}{\bar Y_N} + (c_{AI} - c_k)\tfrac{W_{AI}}{\bar Y_N}$:
$$D'(\alpha) = -(c_\ell - c_k)\frac{\partial(W_{\text{use}}/\bar Y_N)}{\partial\alpha} - (c_{AI} - c_k)\frac{\partial(W_{AI}/\bar Y_N)}{\partial\alpha}. \qquad \blacksquare$$

### Proof 3 (Prop 3)
Direct partial of $\gamma_C$ w.r.t. $p_{AI}$. Simplex total differentials: $dm = -d\omega_L$ gives $d\gamma_C = [-1 - (c_{AI}/c_k - 1)]p_{AI}\, d\omega_L = -(c_{AI}/c_k) p_{AI}\, d\omega_L$; $dm = -d\omega_K$ gives $d\gamma_C = -p_{AI}\, d\omega_K$. Ratio $c_{AI}/c_k > 1$ by (H2). $\blacksquare$

### Proof 4 (Prop 4 — Exact Quotient Rule)
Let $b \equiv \alpha p_{AI} > 0$. Under $d\omega_K = -dm_M$ with other primitives fixed: $\partial W_{\text{use}}/\partial m_M = \partial W_{AI}/\partial m_M = 0$, $\partial\bar Y_N/\partial m_M = \partial\Pi_N/\partial m_M = -b$. Using $\bar Y_N(h-h_0) = s\bar Y_N - W$ where $W = W_{\text{use}} + W_{AI}$ is invariant:
$$\frac{\partial A}{\partial m_M} = i_h s(-b) - b = -b(1 + i_h s) < 0$$

For $D = 1 - i_u - \bar c$:
$$\frac{\partial\bar c}{\partial m_M} = \frac{c_k(-b)\bar Y_N - J(-b)}{\bar Y_N^2} = \frac{b(\bar c - c_k)}{\bar Y_N} \implies \frac{\partial D}{\partial m_M} = -\frac{b(\bar c - c_k)}{\bar Y_N}$$

Quotient rule with $u = y^*_{\text{open}}/\bar Y_N$:
$$\frac{\partial y^*_{\text{open}}}{\partial m_M} = \frac{A' - y^*_{\text{open}} D'}{D} = -\frac{b}{D}[1 + i_h s - u(\bar c - c_k)]$$

*Strict negativity on $\mathcal{A}_+$:* $\bar c \le c_\ell < 1 \implies \bar c - c_k < 1$. With $0 < u \le 1$ and $i_h s \ge 0$: $u(\bar c - c_k) < 1 \le 1 + i_h s$, so $\partial y^*_{\text{open}}/\partial m_M < 0$ strictly. $\blacksquare$

### Appendix B Nesting
With marginal output loss $a \in [1, 1/s]$ (capital absorbs output difference): $\bar Y_N^a = \bar Y_N - (a-1)(1-\beta)\alpha$, $\Pi_N^a = \Pi_N - (a-1)(1-\beta)\alpha$, $W^a = W$. Hence $\gamma_{Y,N}^a = a(1-\beta) + m p_{AI}$, $\gamma_C^a = \gamma_C^{a=1} + (a-1)(1-\beta)$, firm participation $\gamma \ge p_{AI} + (a-1)(1-\beta)$. Sign boundary at $\gamma = 1$: $a^* = (1 - m p_{AI})/(1-\beta)$.

\newpage

## Page 3 — Numerical Verification Table

*(Canonical US baseline per MoE 006: $\alpha = 0.20, \beta = 0.30, \gamma = 1.00, p_{AI} = 0.50, i_u = 0.10, i_h = 0.15, i_{AI} = 0.08$. Primitives: $Y_0 = w_0 L_0/s$ scales by country-specific $s$. All analytical derivatives match central finite differences at $\varepsilon = 10^{-6}$ to 6 decimals.)*

| Metric / Check | United States | EU27 | România | Sign/Bound |
|---|---:|---:|---:|---|
| $s$ (labor share) | 0.60 | 0.55 | 0.48 | — |
| $(\omega_L, \omega_K, m_M, m_D)$ | $(0.20, 0.35, 0.30, 0.15)$ | $(0.15, 0.20, 0.50, 0.15)$ | $(0.12, 0.13, 0.60, 0.15)$ | $\sum = 1$ $\checkmark$ |
| $(c_\ell, c_{AI}, c_k)$ | $(0.55, 0.30, 0.12)$ | $(0.55, 0.30, 0.12)$ | $(0.60, 0.35, 0.15)$ | $0 < c_k < c_{AI} < c_\ell < 1$ $\checkmark$ |
| **Prop 1:** $\gamma_{Y,N}$ / $\gamma_{Y,G}$ | $0.9250$ / $0.8500$ | $1.0250$ / $0.9500$ | $1.0750$ / $1.0000$ | US paradox; EU/RO NDP $< 0$ at $\gamma=1$ |
| **Prop 1:** $\gamma_C$ / $\omega_L^*$ | $3.2833$ / $3.344$ | $3.4208$ / $3.344$ | $3.0950$ / $3.150$ | $\omega_L \ll \omega_L^*$ $\checkmark$ |
| **Prop 1 (ii):** $(1-\beta)c_\ell$ vs. $(\omega_L c_{AI}+\omega_K c_k)p_{AI}$ | $0.3850 > 0.051$ | $0.3850 > 0.034$ | $0.4200 > 0.031$ | Strict $\checkmark$ |
| **Prop 2 Domain $\mathcal{A}_+$:** $(W_{\text{use}}, W_{AI}, \Pi_N, \bar Y_N)$ | $(0.860, 0.020, 0.802, 1.682)$ | $(0.860, 0.015, 0.787, 1.662)$ | $(0.860, 0.012, 0.780, 1.652)$ | All $> 0$ $\checkmark$ |
| **Prop 2:** $\bar c(\alpha)$ / $D(\alpha)$ | $0.3420$ / $0.5580$ | $0.3442$ / $0.5558$ | $0.3858$ / $0.5142$ | $i_u + c_\ell < 1$, $D > 0$ $\checkmark$ |
| **Prop 2 feas.:** $y^*_{\text{open}}$ ($\Delta$%) / $u$ | $1.5880$ ($-4.72\%$) / $0.944$ | $1.5562$ ($-6.63\%$) / $0.937$ | $1.5256$ ($-8.46\%$) / $0.924$ | $0 < u \le 1$ $\checkmark$ |
| Realized $C^*_{\text{open}}$ vs $C_0 = 1.1333$ | $1.0465$ ($-7.66\%$) | $1.0389$ ($-8.33\%$) | $1.0218$ ($-9.84\%$) | $\Delta C^* < 0$ $\checkmark$ |
| **Prop 3:** $\partial\gamma_C/\partial p_{AI}$ | $+0.1500$ | $+0.4250$ | $+0.5900$ | Strict $> 0$ $\checkmark$ |
| **Prop 4 analytical:** $\partial y^*_{\text{open}}/\partial m_M$ | $\mathbf{-0.157777}$ | $\mathbf{-0.154577}$ | $\mathbf{-0.158993}$ | Strict $< 0$ $\checkmark$ |
| **Prop 4 finite-diff** ($\varepsilon = 10^{-6}$) | $-0.157777$ | $-0.154577$ | $-0.158993$ | Match to 6 decimals $\checkmark$ |
| **Appendix B:** $a^*$ at $\gamma = 1$ | $1.1071$ | $0.9643$ | $0.8929$ | Sensitive near $a = 1$ |

### Casetă semnătură Mihai

- `[ ]` **Prop 1** + inexistența paradoxului strict inversat pe domeniul $\gamma \ge p_{AI}$ verificate
- `[ ]` **Prop 2** domeniul $\mathcal{A}_+$ + stabilitate ajustare de cantitate + derivata A.2 corectată verificate
- `[ ]` **Prop 3** sensibilitate semnată + dominanța onshoring-ului de muncă verificate
- `[ ]` **Prop 4** demonstrație exactă prin regula raportului + match finite-diff la 6 zecimale + nesting Anexa B verificate

### Mesaj

Mihai,

dacă ai 4–6 ore libere până mercuri 16 decembrie (rezervă hard vineri 18), te rog să verifici cele patru propoziții și să-mi scrii direct orice revizuire pe PDF sau prin reply la email. După semnătura ta trimit pachetul privat de review la 4 macroeconomiști externi (Wildauer, Obst, Nikiforos, Bădărău) — *fără semnătura ta, niciun email nu pleacă*.

Mulțumesc pentru rigoare,
Virgil Tornoreanu, BBA, MSc. DS \& BA

---

*Reproducibil:* Toate numerele de pe Pagina 3 provin direct din execuția `src/model_v2.py` și `src/calibration_IO.py` la commit curent. Verification pytest: `python3 -m pytest tests/ --cache-clear -q` returnează 262+ teste pass.
