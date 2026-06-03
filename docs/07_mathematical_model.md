# Mathematical Model: Dynamic Anchor and Pseudo-Closure in AI/FDE Deployment

MVP v1.0 — conceptual discrete-time simulation. Implementation: `models/operational_closure_model.py`.

---

## 1. Purpose

This model is **not** an empirical prediction engine. It does **not** claim that FDE or enterprise AI necessarily fails, nor does it forecast real KPIs from public data.

It is a **transparent dynamic simulation** that visualizes a mechanism:

> When **deployment closure** \(D(t)\) grows faster than **operational closure** \(O(t)\), **pseudo-closure risk**—measured by \(Q(t)=D(t)-O(t)\)—tends to rise.

The simulation is **intentionally parameterized** for mechanism visualization (MVP v1.0). Version 1.1 may calibrate coefficients using anonymized cases or field feedback.

**6S / lean analogy (deployment logic, not technology):** Many management programs fail not because the methods are worthless, but because **plan closure**, **reporting closure**, or **inspection closure** is mistaken for **operational closure (运行闭环)**. The same structural risk applies to AI/FDE rollouts when capital and vendor timelines outrun frontline absorption.

It is a tool for discussing why AI/FDE programs can exhibit:

- Fast **deployment closure** under capital and vendor pressure
- Slow or failed **operational closure (运行闭环)**
- **Pseudo-closure (伪闭环)** when \(Q(t) = D(t) - O(t)\) stays large
- **Strategic anchor drift** when error signals shift weight vector \(w(t)\)

The goal is to make structural tradeoffs visible before building rule-based audits (Phase 2+) and case libraries.

---

## 2. Core Variables

All primary states are normalized to \([0, 1]\).

| Symbol | Name | Meaning |
|--------|------|---------|
| \(D(t)\) | Deployment closure | Technical/demo/reporting rollout; dashboards, workflow setup, FDE activity |
| \(O(t)\) | Operational closure | Sustained absorption: real use, feedback, responsibility, continuity |
| \(A(t)\) | Frontline adoption | Real use by employees / **班组**, not license counts alone |
| \(R(t)\) | Frontline resistance | Rational defense, inertia, monitoring fear |
| \(P(t)\) | Capital pressure | Executive/board push for fast deploy and ROI proof |
| \(F(t)\) | FDE push strength | Vendor or internal FDE implementation intensity |
| \(B(t)\) | Employee benefit | Visible workload, risk, or security benefit |
| \(X(t)\) | Replacement fear | **替代恐惧** — job/role compression anxiety |
| \(M(t)\) | Management continuity | Sustained sponsorship vs. campaign-style management |
| \(C(t)\) | Responsibility clarity | Human/AI accountability chain |
| \(Q(t)\) | Pseudo-closure gap | \(Q(t) = D(t) - O(t)\) |

---

## 3. Pseudo-Closure Gap

\[
Q(t) = D(t) - O(t)
\]

**Interpretation:**

- \(Q \approx 0\): deployment and operations aligned
- \(Q \gg 0\): deployment metrics run ahead of real absorption (**伪闭环** risk)
- In MVP v1.0, scenarios are calibrated so \(O \le D\) for presentation clarity; repair reduces \(Q\) without implying “perfect success”

Deployment closure can be **accelerated** by \(P\) and \(F\). Operational closure depends on \(A\), \(M\), \(C\), and is damped by \(R\).

---

## 4. Dynamic Strategic Anchor

State vector:

\[
x(t) = [D,\ O,\ A,\ B,\ C,\ M,\ 1-R,\ 1-X]
\]

Weight vector (non-negative, \(\sum w_i = 1\)):

\[
w(t) = [w_D,\ w_O,\ w_A,\ w_B,\ w_C,\ w_M,\ w_{R\_safe},\ w_{X\_safe}]
\]

**Dynamic strategic anchor:**

\[
Z(t) = w(t) \cdot x(t)
\]

The project’s effective “direction” is **not fixed**. As error signals accumulate, \(w(t)\) shifts—modeling **white-box learning (白盒学习)**: discover error → shift anchor → update strategy emphasis.

Scenario flag `adaptive_anchor=False` keeps \(w\) fixed (blind deployment push). `adaptive_anchor=True` updates \(w\) each step.

---

## 5. Anchor Mismatch

Deployment-oriented anchor:

\[
Z_{deploy}(t) = 0.70\,D + 0.15\,P + 0.15\,F
\]

Operation-oriented anchor:

\[
Z_{operational}(t) = 0.25\,O + 0.20\,A + 0.15\,B + 0.15\,C + 0.15\,M + 0.10\,(1-R)
\]

**Mismatch:**

\[
G(t) = Z_{deploy}(t) - Z_{operational}(t)
\]

- **High \(G\)**: capital/vendor deployment logic dominates operational absorption
- **Low or negative \(G\)**: operational values align with or exceed deployment narrative

---

## 6. Dynamic Weight Update

Error-driven adjustment (when `adaptive_anchor=True`):

\[
w_{next} = \mathrm{normalize}\big(w + \eta \cdot \mathrm{adjustment}\big)
\]

Adjustment direction (conceptual):

| Signal | Weight response |
|--------|-----------------|
| High \(Q\) (one-sided \(\max(0,Q)\)) | Decrease \(w_D\); increase \(w_O\) |
| Low \(A\) | Increase \(w_A\) |
| High \(R\) or \(X\) | Increase \(w_B\) (primary); small \(w_{R\_safe}\), \(w_{X\_safe}\) |
| Low \(C\) | Increase \(w_C\) |
| Low \(M\) | Increase \(w_M\) |

After repair triggers, \(w_D\) is **capped** so deployment weight does not dominate again late in the run—preserving the narrative **error discovery → anchor shift → strategy update → operational re-evaluation**.

This captures: **pseudo-closure and fear are errors** that should pull strategy toward adoption, benefit, responsibility, and continuity—not only faster rollout.

---

## 7. Base Dynamics (discrete time)

\[
\begin{aligned}
D_{t+1} &= D_t + \alpha P (1-D_t) + \beta F (1-D_t) \\
R_{t+1} &= R_t + \gamma P + \eta X - \lambda B - \mu M \\
A_{t+1} &= A_t + \rho B M (1-A_t) - \sigma R A_t \\
O_{t+1} &= O_t + \theta A M C (1-O_t) - \kappa R O_t
\end{aligned}
\]

All states clamped to \([0,1]\). Coefficients \(\alpha,\beta,\ldots\) are documented constants in the Python module (tunable in v1.1).

**Scenario-specific hooks:**

- **6S-style**: \(M(t)\) decays over time (campaign management)
- **Adaptive repair**: when \(Q > 0.35\) or \(R > 0.65\), reduce \(P,F,X\); increase \(B,C,M\)

---

## 8. Scenario Interpretation

### A. Aggressive FDE Push (`aggressive_fde_push`)

High \(P,F\); low \(B\); high \(X\); partial \(C,M\); fixed weights.

**Expected:** \(D \uparrow\) fast; \(R \uparrow\); \(A\) stagnant; \(O\) low; \(Q,G\) large.

### B. White-Box Auxiliary Deployment (`whitebox_auxiliary_deployment`)

Moderate push; high \(B\); low \(X\); strong \(C,M\); adaptive weights.

**Expected:** slower \(D\); rising \(A,O\); moderate \(Q\); anchor drifts toward operational terms.

### C. 6S-Style Formalism (`six_s_style_formalism`)

Strong early push; weak benefit; **decaying** \(M(t)\).

**Expected:** early \(D \uparrow\); \(O\) plateaus; rising \(R\); persistent high \(Q\) — “AI as the new 6S.”

### D. Adaptive Repair After Failure (`adaptive_repair_after_failure`)

Starts like aggressive push; threshold intervention + adaptive \(w\).

**Expected:** initial \(Q\) peak; then \(A,O\) recover; \(Q\) falls vs. aggressive baseline; recommendation “Repair direction detected.”

---

## 9. Figure Guide

Run: `python3 models/operational_closure_model.py`

![Deployment vs Operational Closure](../figures/01_deployment_vs_operational_closure.png)

| Figure | File | Role |
|--------|------|------|
| Deployment vs operational | [01_deployment_vs_operational_closure.png](../figures/01_deployment_vs_operational_closure.png) | Core D/O split; shaded pseudo-closure (aggressive) |
| Pseudo-closure gap | [02_pseudo_closure_gap.png](../figures/02_pseudo_closure_gap.png) | \(Q(t)\) all scenarios |
| Resistance vs adoption | [03_resistance_vs_adoption.png](../figures/03_resistance_vs_adoption.png) | \(R(t)\) vs \(A(t)\) |
| Anchor drift (aggressive) | [04a_anchor_drift_aggressive.png](../figures/04a_anchor_drift_aggressive.png) | \(Z\), \(Z_{deploy}\), \(Z_{operational}\), \(G\) |
| Anchor drift (repair) | [04b_anchor_drift_adaptive_repair.png](../figures/04b_anchor_drift_adaptive_repair.png) | Repair shifts anchor |
| Weight evolution | [05_weight_evolution_adaptive_repair.png](../figures/05_weight_evolution_adaptive_repair.png) | \(w(t)\) under repair |
| Closure space | [06_closure_space_trajectory.png](../figures/06_closure_space_trajectory.png) | \(O\) vs \(D\) trajectories |
| Benefit vs fear | [07_phase_diagram_benefit_vs_fear.png](../figures/07_phase_diagram_benefit_vs_fear.png) | Final \(Q\) over \((B,X)\) |
| Capital vs management | [08_phase_diagram_capital_vs_management.png](../figures/08_phase_diagram_capital_vs_management.png) | Final \(O\) over \((P,M)\) |

Summary table: [reports/simulation_summary.csv](../reports/simulation_summary.csv)

---

## 10. MVP v1.0 Claim

This MVP **does not** predict real enterprise outcomes. It provides a **transparent structure** for discussing AI/FDE deployment risks beyond pure technical integration:

1. Fast deployment \(\not\Rightarrow\) operational absorption  
2. Pseudo-closure emerges when \(D\) grows faster than \(O\)  
3. Strategic anchor \(Z = w \cdot x\) is **not fixed**  
4. Error signals (\(Q,R,X,\ldots\)) can shift \(w\) even when FDE breakthrough is hard  
5. Computation can suggest **direction correction** before scaling failure modes  

---

## 11. Future v1.1

- Calibrate \(\alpha,\ldots\) and scenario priors from anonymized case library  
- Link grid outputs to `framework/scoring_model.md` dimensions  
- Rule-based audit forms (Phase 2) feeding initial conditions  
- Optional LLM-assisted **narrative** reports only (no ML scoring of risk)  

See also: `docs/06_tool_roadmap.md`, `framework/audit_dimensions.md`.
