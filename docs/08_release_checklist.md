# Release Checklist for MVP v1.0

## Core Files
- [ ] README.md has the FDE hook in the first screen.
- [ ] README.md includes Q(t)=D(t)-O(t).
- [ ] README.md includes Z(t)=w(t)·x(t).
- [ ] README.md embeds the main figure.
- [ ] README.md links to docs/07_mathematical_model.md.
- [ ] README.md includes Who Is This For?
- [ ] README.md includes Share an Anonymized Case.

## Model
- [ ] models/operational_closure_model.py runs from project root.
- [ ] No LLM API is required.
- [ ] No machine learning dependency is required.
- [ ] Only numpy, pandas, matplotlib are needed.

## Figures
- [ ] All figures exist in figures/.
- [ ] Figure 07 uses English-only axis labels.
- [ ] Figures are readable at GitHub README scale.
- [ ] Figures are saved at 300 dpi.

## Reports
- [ ] reports/simulation_summary.csv exists.
- [ ] Summary values are not overly extreme after calibration.
- [ ] Recommendations are generated.

## Documentation
- [ ] docs/07_mathematical_model.md explains the model as conceptual, not empirical prediction.
- [ ] 6S analogy is described as deployment logic, not AI technology equivalence.
- [ ] README does not overclaim.
- [ ] README does not sound anti-AI or anti-FDE.

## Feedback
- [ ] .github/ISSUE_TEMPLATE/anonymized_case.md exists.
- [ ] README invites anonymized real-world cases.
- [ ] Confidential data warning is included.

## Release
- [ ] Run: python3 models/operational_closure_model.py
- [ ] Run: git status --short
- [ ] Review README in GitHub preview.
- [ ] Commit with message: "Release MVP v1.0 dynamic closure model"
