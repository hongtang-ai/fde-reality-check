# Audit dimensions

Ten dimensions for assessing whether an AI/FDE program is likely to reach **operational closure (运行闭环)** or stall in **pseudo-closure (伪闭环)**. Each dimension should be scored with **cited evidence** (documents, interviews, shift observations, system logs)—not assessor intuition alone.

Scoring mechanics: see `framework/scoring_model.md`.

---

## 1. Technical readiness

**Question:** Can the system integrate, run reliably, and meet baseline security and data requirements?

**Evidence examples:**

- Architecture review, integration test results, latency/uptime in pilot
- Security and access control sign-off
- Model/version governance

**Common pseudo-closure signal:** Flawless demo environment unlike production data and load.

**Not sufficient alone:** High technical readiness does not imply adoption or closure.

---

## 2. Workflow fit

**Question:** Does the solution attach to how work actually flows—including exceptions, handoffs, and 班组 practices?

**Evidence examples:**

- Process walkthroughs with frontline users
- Exception path documentation
- Before/after workflow maps validated by operators

**Red flags:** Solution exists only in parallel “innovation” process; official SOP unchanged.

---

## 3. Frontline adoption

**Question:** Do people who perform the work use the system voluntarily and correctly under normal pressure—not only during audits?

**Evidence examples:**

- Usage logs tied to real shifts (not cherry-picked weeks)
- Interviews with 班组 leads and rotating roles
- Observed behavior vs. stated policy

**Red flags:** Power users carry the metric; majority bypass with spreadsheets or verbal workarounds.

---

## 4. Incentive alignment

**Question:** Do rewards, KPIs, and local management behavior encourage correct use?

**Evidence examples:**

- Performance metrics before/after rollout
- Whether speed/quality bonuses conflict with AI-assisted steps
- Union or employee council feedback

**Red flags:** Leadership celebrates AI KPIs while shop-floor KPIs unchanged.

---

## 5. Replacement fear (替代恐惧)

**Question:** Is fear of role loss or monitoring addressed credibly—not dismissed?

**Evidence examples:**

- Written scope: assist vs. automate vs. replace
- Retraining budget, timeline, headcount policy
- Anonymous pulse or interview themes

**Red flags:** “AI won’t replace you” with simultaneous headcount targets in same function.

---

## 6. Responsibility chain

**Question:** When the system recommends or records an action, who is accountable for approval, override, and error correction?

**Evidence examples:**

- RACI for AI-assisted decisions
- Incident logs showing owned follow-up
- Legal/regulatory sign-off where applicable

**Red flags:** “The algorithm decided” or ambiguous sign-off on industrial actions.

---

## 7. Management continuity

**Question:** Will sponsorship, budget, and attention survive sponsor rotation and budget cycles beyond the pilot?

**Evidence examples:**

- Multi-year roadmap in operating budget (not only innovation fund)
- Named operational owner (not only project manager)
- Historical track record of sustaining prior transformations

**Red flags:** One-year pilot with no line ownership; dependency on external FDE indefinitely.

---

## 8. Data trustworthiness

**Question:** Is data complete, timely, and understood by users who rely on AI outputs?

**Evidence examples:**

- Data quality metrics, lineage, known gaps disclosed in UI
- Frontline belief in sensor/ERP/MES accuracy
- Correction workflows when data is wrong

**Red flags:** AI trained on stale or gamed data; users learned to distrust source systems.

---

## 9. Pseudo-closure risk (伪闭环)

**Question:** How much of “success” is plan, reporting, inspection, or demo closure without operational change?

**Evidence examples:**

- Audit of artifacts vs. floor reality
- Checklist gaming, training hours without behavior change
- 6S/lean history in same org

**Scoring note:** High pseudo-closure risk **lowers** operational closure probability; this dimension captures structural deception risk, not malice alone.

---

## 10. Operational closure probability (运行闭环)

**Question:** Holistically, will daily work still run through this system in 12–24 months with owned exceptions?

**Evidence examples:**

- Sustained usage across turnover
- Near-miss and incident handling using the system
- Post-go-live improvements driven by frontline feedback

**Synthesis:** Integrates other dimensions; assessors must justify score against contradictions (e.g., high technical readiness + low adoption).

---

## Assessment protocol (recommended)

1. **Context profile** — office vs. industrial; regulatory intensity; FDE/vendor role.
2. **Evidence pack** — minimum two independent sources per dimension where possible.
3. **Dimension scores** — rule-based per `scoring_model.md`.
4. **Narrative** — case template in `cases/` for gaps and quotes.
5. **Review** — second assessor for scores affecting go/no-go or investment.

## Dimension weighting (guidance)

Default: equal weight in v1 for transparency. Optional profiles:

| Profile | Emphasize |
|---------|-----------|
| Industrial | Workflow fit, frontline adoption, responsibility chain, data trustworthiness, white-box constraints |
| Office knowledge | Technical readiness, workflow fit, incentive alignment |
| High labor tension | Replacement fear, incentive alignment, frontline adoption |

Weights, when used, must be **documented and visible** in any tool output—never hidden.
