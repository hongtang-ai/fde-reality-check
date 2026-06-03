# Cursor build instructions (FDE / OpsClosure tooling)

Store this file for future Cursor sessions when implementing Phases 2–6 (`docs/06_tool_roadmap.md`). **Do not treat marketing copy as requirements—follow framework docs and scoring rules.**

---

## Project identity

- **Name:** FDE / OpsClosure
- **Thesis:** Enterprise AI/FDE fails often due to organizational absorption, not model weakness. Assess **operational closure (运行闭环)** vs. **pseudo-closure (伪闭环)**.
- **Not in scope:** Generic MLOps, model hosting, autonomous industrial control, black-box risk engines in v1.

---

## Source of truth (read before coding)

| Priority | Path |
|----------|------|
| 1 | `framework/audit_dimensions.md` |
| 2 | `framework/scoring_model.md` |
| 3 | `docs/06_tool_roadmap.md` |
| 4 | `docs/05_whitebox_ai_assistance.md` (Phase 6) |
| 5 | Case templates in `cases/` |

Concept docs: `docs/00` through `docs/04` for UI copy and report language only.

---

## Tech stack preferences

- **Language:** Python 3.11+
- **Phase 3 UI:** Streamlit
- **Phase 2 data:** YAML or JSON checklist + version field
- **Reports:** Markdown export first; PDF optional later
- **Dependencies:** Minimal; pin versions in `requirements.txt` when created
- **No v1 ML scoring** — scores from deterministic rules only

---

## Phase 2: Rule-based checklist

**Build:**

1. `checklist/v1.yaml` (or `.json`) — items mapped to dimensions D1–D10
2. Each item: `id`, `dimension`, `prompt`, `evidence_hint`, `points_map` (strong/partial/not met)
3. `src/scoring.py` — implements `scoring_model.md` exactly including D9 inversion and penalties
4. Unit tests with fixtures from illustrative example in scoring doc
5. CLI: `python -m opsclosure assess --input responses.yaml --output report.md`

**Rules:**

- Print full score breakdown in output
- `scoring_model_version` and `checklist_version` in every output header
- Penalties require `justification` field in input

---

## Phase 3: Streamlit demo

**Build:**

1. `app/streamlit_app.py` — multi-step form per dimension
2. Sidebar: context profile (office / industrial / labor-tension weights if implemented—must show table)
3. Main: live composite + dimension bars; color by risk band (70/50/30)
4. Show D9 as **risk (raw)** and **contribution** separately
5. Download button: markdown report + machine-readable JSON scores
6. `README` section: `streamlit run app/streamlit_app.py`

**UX:**

- Professional tone, no promotional language
- Key Chinese terms in labels where helpful: 伪闭环, 运行闭环, 替代恐惧, 班组, 白盒学习
- English primary copy

**Do not:**

- Hide formulas
- Call external LLM for scores

---

## Phase 4: Case library + report generator

**Build:**

1. `cases/stored/` gitignored or `cases/examples/` committed anonymized samples
2. Parser for `6s_failure_case_template.md` and `ai_fde_risk_case_template.md` (frontmatter or structured headings)
3. `src/report_generator.py` — merge checklist scores + case narrative sections
4. Tag index: `industry`, `context`, `outcome`, `pseudo_closure`

---

## Phase 5: LLM-assisted writing (optional)

**Build only if Phase 4 stable:**

- Separate module `src/llm_draft.py`
- Input: structured bullets only; output: prose sections marked `<!-- ai-draft -->`
- **Hard block:** any attempt to modify numeric scores raises error
- Log prompts to `logs/` (gitignored)
- Env: `OPENAI_API_KEY` or equivalent via `.env.example` — never commit secrets

---

## Phase 6: White-box field assistant (optional)

**Align with `docs/05_whitebox_ai_assistance.md`:**

- Low-risk modules: abnormality log, maintenance review checklist, shift report draft
- Mandatory human sign-off field before submit
- Show sources, timestamps, correction trace
- No PLC/setpoint control APIs in v1

---

## Repository conventions

```
fde/
  checklist/
  src/
  app/
  tests/
  cases/examples/
  framework/
  docs/
  prompts/
```

- Type hints in Python
- Tests for scoring edge cases (D10 cap rule, D9 inversion, penalties cap)
- No commits of client confidential data

---

## Copy and i18n

- Primary language: **English**
- Include Chinese terms in parentheses on first use in UI: e.g. "Pseudo-closure (伪闭环)"
- Avoid hype words: "revolutionary," "guaranteed ROI"

---

## Verification checklist (before PR)

- [ ] Scores match hand calculation on fixture case
- [ ] Report shows item-level points and penalties
- [ ] D9 displayed as risk + contribution
- [ ] No network calls required for Phases 2–4
- [ ] README updated with run instructions only for implemented phases

---

## Session starter prompt (paste into Cursor)

```
Implement [Phase N] for FDE/OpsClosure per prompts/cursor_build_instructions.md.
Read framework/audit_dimensions.md and framework/scoring_model.md first.
v1 scoring must remain transparent and rule-based. No black-box risk scores.
Match docs/06_tool_roadmap.md scope for this phase only.
```

---

## Current status flag

When starting a session, set in issue or commit message:

`PHASE=1` — documentation only; no application code required unless explicitly moving to Phase 2+.

Update this line when phases complete:

- Phase 1: **complete** (markdown system)
- Phase 2–6: **not started**
