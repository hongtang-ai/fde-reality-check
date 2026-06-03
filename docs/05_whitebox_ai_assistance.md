# White-box AI assistance

## White-box learning (白盒学习) principle

AI in enterprise and industrial settings should be **auxiliary**, not the primary decision authority. The useful mental model is **white-box learning**: humans remain accountable; the system exposes reasoning paths, evidence, and correction history sufficiently that operators can **learn, verify, and override**.

Black-box automation may be acceptable in low-stakes office drafting with human review before send. It is a poor default where physical risk, regulatory liability, or 班组 trust is on the line.

## What AI should do (auxiliary roles)

| Role | Description | Operational value |
|------|-------------|-------------------|
| **Error discovery** | Flag inconsistencies, missing fields, outliers vs. history | Catches drift humans miss under load |
| **Record organization** | Structure logs, tags, links to assets and work orders | Reduces search cost without hiding source |
| **Diagnostic assist** | Suggest hypotheses ranked with cited evidence | Speeds triage; human confirms |
| **Review support** | Checklists, second-read on procedures | Supports quality gates |
| **Candidate explanations** | Generate plausible causes with uncertainty stated | Aids training and post-incident review |
| **Correction traces** | Preserve who changed what, when, and why | Auditability and skill transfer |

These roles strengthen **operational closure** because they improve human capability and accountability rather than bypassing them.

## What AI should not do (by default in high-risk industrial settings)

- **Replace human judgment** on safety-critical or regulatory-significant decisions without explicit governance
- **Auto-execute** physical or financial actions without human confirmation and clear liability
- **Hide uncertainty** behind confident language
- **Remove raw signals** operators use to maintain situational awareness

“Human in the loop” is insufficient if the loop is nominal—operators rubber-stamping opaque outputs. White-box design requires **meaningful** review, not checkbox theater.

## FSD analogy: lessons without full automation

Full Self-Driving (FSD) marketing often implies end-to-end autonomy. The **durable lessons** for industrial AI are different:

- **Strong constraints** — geofenced capabilities, allowed actions, rate limits
- **Human supervision** — explicit override, attention expectations
- **Boundary detection** — know when the system is out of distribution
- **Error feedback** — incidents feed back into rules, training, and UX
- **Continuous repair** — systems improve through logged failures, not one-time go-live

Industrial AI should borrow this **engineering discipline**, not the consumer promise of hands-off operation.

## Low-risk starting use cases (industrial)

Start where wrong suggestions are **recoverable** and learning is visible:

| Use case | Why lower risk |
|----------|----------------|
| **Maintenance review assist** | Human approves work orders; AI suggests checks |
| **Abnormality records** | Structured logging; no direct machine control |
| **Shift reports** | Drafting from templates; supervisor edits |
| **Training cases** | Anonymized scenarios for 班组 learning |
| **Audit trails** | Search and link; does not change setpoints |

Graduate to higher-autonomy features only when **operational closure** exists: trust, data quality, responsibility chain, and incentive alignment scores are strong (`framework/scoring_model.md`).

## Connection to pseudo-closure

Programs that leap to “AI decides” for executive demos often achieve **demo closure** while destroying **frontline trust**. White-box auxiliary design is slower to market but aligns with **运行闭环** and reduces **伪闭环** from performative AI labels on unchanged risk ownership.

## Summary

**白盒学习**: AI teaches, surfaces, and records—it does not silently own the decision. FDE deployments should default to this stance in industrial contexts and document overrides and corrections as first-class data.
