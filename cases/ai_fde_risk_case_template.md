# Case template: AI / FDE deployment risk

Document enterprise AI or Forward Deployed Engineering programs where **deployment, demo, or reporting closure** may be mistaken for success. Supports risk assessment using `framework/audit_dimensions.md` and `framework/scoring_model.md`.

---

## Case metadata

| Field | Value |
|-------|-------|
| **Case ID** | e.g. `AI-2025-014` |
| **Title** | |
| **Organization type** | e.g. industrial conglomerate, bank, utility |
| **Context** | Office / Industrial / Mixed |
| **AI scope** | e.g. copilot, maintenance assist, quality vision, agent workflow |
| **FDE / vendor role** | In-house, Palantir-style FDE, SI, hyperscaler |
| **Phase** | Pilot / Scale / Production claim |
| **Time period** | |
| **Assessor / author** | |
| **Date documented** | YYYY-MM-DD |
| **Anonymization level** | Public summary / internal only |

---

## 1. Executive summary

**One paragraph:** Thesis of the case—why operational closure is at risk or already failed.

**Closure status (honest):**

| Closure type | Achieved? | Evidence summary |
|--------------|-----------|------------------|
| Plan closure | Y/N | |
| Reporting closure | Y/N | |
| Inspection closure | Y/N | |
| Deployment closure | Y/N | |
| Demo closure | Y/N | |
| Operational closure (运行闭环) | Y/N | |
| Pseudo-closure (伪闭环) | Y/N | Primary? |

---

## 2. Business and capital context

- Board/investor pressure timeline
- Efficiency or headcount narrative attached to AI
- Competitive or vendor-driven deadlines
- Success definition in contract or OKRs

---

## 3. Technical and FDE deployment

- Systems integrated; data sources
- Model/type (LLM, vision, rules hybrid); human review points
- FDE team size, location, duration
- Go-live criteria and who signed UAT

**Technical readiness (D1) notes:**

---

## 4. Workflow and industrial context

- Processes touched (office docs vs. line/equipment/maintenance)
- **班组** and shift patterns affected
- Exception paths before and after AI
- White-box (白盒学习) vs. black-box design choices

**Workflow fit (D2) notes:**

---

## 5. Frontline and adoption

- Who must use the system daily
- Observed vs. reported usage
- Workarounds (shadow IT, paper, verbal)
- Training quality and languages

**Frontline adoption (D3) notes:**

---

## 6. Incentives and labor

- KPI changes for affected roles
- **替代恐惧** — communications and credible policy
- Union/work council positions
- Incidents of monitoring concern or role compression

**Incentive alignment (D4) / Replacement fear (D5) notes:**

---

## 7. Responsibility and governance

- RACI for recommendations and overrides
- Incident example (anonymized): error, response, owner
- Regulatory or safety classification

**Responsibility chain (D6) notes:**

---

## 8. Management continuity

- Executive sponsor and tenure risk
- Line owner after pilot
- Budget line and year-2 plan
- Dependence on external FDE

**Management continuity (D7) notes:**

---

## 9. Data trust

- Known data gaps and user awareness
- Whether UI exposes uncertainty and lineage
- Gaming or stale data issues

**Data trustworthiness (D8) notes:**

---

## 10. Pseudo-closure indicators (伪闭环)

Check all observed:

- [ ] Impressive demo not reproducible in production
- [ ] KPI dashboard without floor verification
- [ ] Audit/checklist compliance without behavior change
- [ ] Training hours as primary success metric
- [ ] Parallel “innovation” process bypassed by main line
- [ ] 6S/lean history repeated (link case ID: ______)
- [ ] “AI transformation” comms ahead of ops reality

**D9 pseudo-closure risk score (raw):** ___ / 100

**Narrative:**

---

## 11. Operational closure assessment (运行闭环)

- 12-month prognosis with evidence
- What would need to change for sustained closure
- Comparable successful deployment (if any)—what differed

**D10 operational closure probability:** ___ / 100

---

## 12. Dimension scorecard

| Dim | Name | Score | Risk band | Top evidence |
|-----|------|-------|-----------|--------------|
| D1 | Technical readiness | | | |
| D2 | Workflow fit | | | |
| D3 | Frontline adoption | | | |
| D4 | Incentive alignment | | | |
| D5 | Replacement fear | | | |
| D6 | Responsibility chain | | | |
| D7 | Management continuity | | | |
| D8 | Data trustworthiness | | | |
| D9 | Pseudo-closure (raw) | | | |
| D10 | Operational closure | | | |

**Composite score:** ___ / 100 — **Risk level:** Low / Medium / High / Critical

**Scoring version:** `scoring_model_version` ___ | **Penalties applied:** Y/N (list)

---

## 13. Timeline

| Date | Event |
|------|-------|
| | Contract / pilot start |
| | Go-live |
| | Key comms or layoff news |
| | Observation |

---

## 14. Evidence log

| ID | Type | Description |
|----|------|-------------|
| | Interview | |
| | Log/export | |
| | Policy doc | |

---

## 15. Recommendations

**For sponsor:**

1.
2.
3.

**For FDE/vendor:**

1.
2.

**Stop / scale / redesign gate:**

---

## 16. Linkages

- Related 6S case: `6S-____`
- Lessons doc: `docs/02_ai_deployment_vs_6s.md`
- White-box stance: `docs/05_whitebox_ai_assistance.md`

---

## Appendix

- Quotes (anonymized)
- Screenshot descriptions (no confidential attachments in shared repo without clearance)
