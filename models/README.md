# Models (MVP v1.0)

Discrete-time simulation of deployment vs. operational closure, pseudo-closure gap, and dynamic strategic anchor drift.

## Run

From project root:

```bash
python models/operational_closure_model.py
```

Requires: `numpy`, `pandas`, `matplotlib`.

## Outputs

- `figures/*.png` — eight public-facing plots
- `reports/simulation_summary.csv` — scenario end-state summary

## Documentation

See `docs/07_mathematical_model.md` for equations, variables, and figure guide.

## Module

All logic lives in `operational_closure_model.py`:

- `simulate_scenario(config)` — single scenario time series
- `run_all_scenarios()` — four named scenarios
- `update_weights(...)` — adaptive anchor (white-box correction)
- Plotting and CSV helpers invoked from `main()`
