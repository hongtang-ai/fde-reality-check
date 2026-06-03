# Tool roadmap

Phased delivery keeps the project aligned with its thesis: assess **operational closure probability** and **pseudo-closure risk**, not generic AI readiness alone. Each phase produces usable artifacts before adding automation.

---

## Phase 1: Documentation and framework (current)

**Goal:** Stable conceptual and assessment foundation.

**Deliverables:**

- `docs/` positioning and discussion series (00–06)
- `framework/audit_dimensions.md` — dimension definitions and evidence types
- `framework/scoring_model.md` — transparent v1 scoring rules
- `cases/` templates for 6S and AI/FDE risk narratives
- `README.md` project entry point

**Exit criteria:** A reviewer can run a manual assessment using only markdown artifacts.

---

## Phase 2: Rule-based audit checklist

**Goal:** Operationalize dimensions into a structured checklist (no ML scoring).

**Deliverables:**

- Machine-readable checklist (YAML or JSON) derived from framework docs
- Per-dimension questions with evidence prompts (documents, interviews, metrics)
- Explicit mapping from answers to dimension sub-scores
- Versioning and changelog for rule updates

**Exit criteria:** Two independent assessors reach similar dimension scores on a pilot case when following the checklist.

---

## Phase 3: Streamlit scoring demo

**Goal:** Interactive demonstration for workshops and pilots.

**Deliverables:**

- Streamlit app: walk through checklist, show dimension breakdown
- Transparent score computation visible in UI (formulas, not hidden weights)
- Export: PDF or markdown summary of responses and scores
- Optional anonymized mode for client demos

**Exit criteria:** End-to-end run from blank assessment to exported report without code changes.

---

## Phase 4: Case library and report generator

**Goal:** Accumulate structured cases and generate consistent reports.

**Deliverables:**

- Case library storage (filesystem or light DB) using templates in `cases/`
- Report generator merging assessment scores + narrative fields
- Tags: industry, office vs. industrial, closure outcome, pseudo-closure patterns
- Comparison view: multiple cases on same dimension radar (conceptual)

**Exit criteria:** At least three anonymized reference cases and one generated full report each.

---

## Phase 5: Optional LLM-assisted report writing

**Goal:** Draft narrative sections from structured inputs—**not** to score or decide risk.

**Constraints:**

- LLM may expand bullet notes into prose sections only
- Scores remain rule-based from Phase 2–3; LLM must not override numbers
- Human review required; prompts logged
- Clear labeling of AI-drafted vs. human-edited content

**Exit criteria:** Report draft time reduced with no change to scoring logic; reviewers can audit prompt inputs.

---

## Phase 6: White-box field assistant module

**Goal:** Lightweight auxiliary tools aligned with `docs/05_whitebox_ai_assistance.md`.

**Possible capabilities:**

- Guided abnormality logging with correction traces
- Maintenance review checklists with cited evidence fields
- Shift report drafting with mandatory human sign-off
- Export audit trails for assessment evidence

**Constraints:**

- No autonomous control of equipment or safety systems in v1
- All suggestions show sources and confidence/limits
- Offline or low-connectivity considerations for industrial floors

**Exit criteria:** Pilot with one 班组 or maintenance team; measurable use over multiple shifts without replacing accountability.

---

## Cross-cutting principles

| Principle | Application |
|-----------|-------------|
| Transparent v1 scoring | Phases 2–4; no black-box risk engine |
| Pseudo-closure explicit | Every phase tags 伪闭环 indicators |
| Industrial vs. office | Checklist weights or profiles per context |
| Capital–labor | Mandatory sections on incentives and 替代恐惧 |

## Dependencies

```
Phase 1 ──► Phase 2 ──► Phase 3
                │
                └──► Phase 4 ──► Phase 5 (optional)
                              └──► Phase 6 (optional, field)
```

## Out of scope (for now)

- Generic MLOps or model hosting
- Autonomous industrial control
- Black-box “AI readiness” single score
- Replacement of human assessors in v1

See `prompts/cursor_build_instructions.md` for implementation notes when building Phases 2–6.
