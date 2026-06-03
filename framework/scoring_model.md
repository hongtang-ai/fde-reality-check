# Scoring model (v1)

Preliminary **transparent, rule-based** scoring for FDE / OpsClosure assessments. Version 1 explicitly rejects black-box or ML-derived risk scores.

---

## Overview

| Item | Specification |
|------|----------------|
| **Scale** | 0–100 per dimension; composite 0–100 |
| **Direction** | Higher = healthier / higher closure likelihood (except pseudo-closure risk: higher score = *lower* risk; see below) |
| **Risk bands** | Low, Medium, High, Critical |
| **Transparency** | Every point traceable to checklist answers and cited evidence |
| **v1 rule** | No black-box scoring; no undisclosed weights in production assessments |

---

## Composite score

**Default (equal weights):**

```
Composite = round( mean( D1..D10 adjusted ) )
```

Where **D9 Pseudo-closure risk** is stored as *risk* but converted for averaging:

```
D9_contribution = 100 - D9_risk_score
```

So high pseudo-closure risk reduces the composite.

**Optional profiles** (industrial, office, labor-tension): multiply dimension contributions by documented weights that sum to 1.0; show weight table in report.

---

## Risk levels (composite)

| Level | Composite range | Interpretation |
|-------|-----------------|----------------|
| **Low** | 70–100 | Strong path to operational closure; monitor known gaps |
| **Medium** | 50–69 | Material risks; targeted remediation before scale |
| **High** | 30–49 | Likely pseudo-closure or stall; do not declare enterprise success |
| **Critical** | 0–29 | Stop or redesign; high harm or waste probability |

Bands apply to **composite**; individual dimensions may be Critical while composite is Medium—report must surface **weakest dimensions**.

### Per-dimension risk bands

Same breakpoints (70/50/30) on each dimension’s 0–100 score. For **D9 pseudo-closure risk**, use inverted interpretation on the *risk* scale:

| D9 risk score (raw) | Risk level |
|---------------------|------------|
| 0–29 | Low pseudo-closure risk |
| 30–49 | Medium |
| 50–69 | High |
| 70–100 | Critical |

---

## How each dimension is scored (v1 method)

Each dimension uses **5–12 checklist items** (Phase 2). Each item maps to a point band.

**Per-item scoring:**

| Answer | Points |
|--------|--------|
| Strong evidence met | 2 |
| Partially met / unclear | 1 |
| Not met / contradicted | 0 |

**Dimension raw:**

```
dimension_raw = (sum(item_points) / max_possible_points) * 100
```

Assessors may apply **documented penalties** (−5 to −15 each, max −30 per dimension) for verified contradictions, e.g.:

- Stated adoption contradicted by shift observation
- Responsibility RACI missing for industrial assist

Penalties require **written justification** in the case file.

### Dimension-specific guidance

| ID | Dimension | Scoring emphasis |
|----|-----------|------------------|
| D1 | Technical readiness | Integration prod-like, SLOs, security |
| D2 | Workflow fit | Exceptions and handoffs covered |
| D3 | Frontline adoption | Breadth across shifts/班组, not volunteers only |
| D4 | Incentive alignment | KPI compatibility demonstrated |
| D5 | Replacement fear | Credible policy + aligned comms |
| D6 | Responsibility chain | Named owners for override/error |
| D7 | Management continuity | Budget + owner beyond pilot |
| D8 | Data trustworthiness | Known gaps visible; correction loop |
| D9 | Pseudo-closure risk | **Higher raw score = worse** (plan/reporting/demo gap) |
| D10 | Operational closure probability | Holistic; **must cite cross-dimension conflicts** |

**D10 rule:** Assessor cannot score D10 > 20 points above the **unweighted mean of D3, D6, D9_contribution** without executive review note explaining why.

---

## D9 pseudo-closure risk (inverted for composite)

Checklist items measure symptoms:

- Plan/reporting/inspection closure without usage
- Training hours without behavior change
- Consultant-dependent audits
- Historical 6S/lean failure pattern repeated

```
D9_risk_score = (sum(item_points) / max) * 100   // high = bad
D9_contribution = 100 - D9_risk_score              // for composite mean
```

Report both **D9 risk (raw)** and **D9 contribution** to avoid confusion.

---

## Transparency requirements (v1)

1. **Show the math** — item scores, penalties, dimension raw, composite formula in every export.
2. **Evidence links** — each non-max item cites source (doc ID, interview date, log snippet).
3. **No ML override** — LLM may draft text (Phase 5) but **cannot** change numeric scores.
4. **Version stamp** — `scoring_model_version: 1.0.0` and `checklist_version` on output.
5. **Assessor attribution** — primary and reviewer IDs for accountability.

---

## Example (illustrative only)

| Dimension | Score |
|-----------|-------|
| D1 Technical | 82 |
| D2 Workflow | 61 |
| D3 Frontline | 44 |
| D4 Incentives | 38 |
| D5 Replacement fear | 35 |
| D6 Responsibility | 40 |
| D7 Management continuity | 52 |
| D8 Data trust | 58 |
| D9 Risk (raw) | 68 → contribution 32 |
| D10 Operational closure | 41 |

```
Mean adjusted ≈ (82+61+44+38+35+40+52+58+32+41) / 10 = 48.3 → Composite 48 (High risk)
```

Weakest: frontline adoption, incentives, replacement fear, pseudo-closure—typical **伪闭环** pattern despite solid technical readiness.

---

## Future versions (not v1)

- Weighted profiles in UI with user-visible sliders (bounded)
- Bayesian or ML models **only** if separately labeled v2+ and never mixed with v1 audits without consent

v1 remains the **default for contractual or investment-grade** assessments until explicitly upgraded.
