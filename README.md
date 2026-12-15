# Manufacturing Quality Assurance Platform

A Python-based manufacturing quality and statistical process control (SPC) demonstrator using fictional production data.

## Features
- Batch and measurement records
- X-bar and R chart calculations for rational subgroups
- Cp and Cpk capability calculations (only where assumptions are appropriate)
- Configurable specification limits
- OOS measurement identification
- Trend and distribution visualisations
- CSV export
- SQLite persistence
- Automated tests and GitHub Actions

> **Important:** This is an educational portfolio demonstrator, not a validated quality system or release decision tool. All seeded records are synthetic. Capability indices are meaningful only when the process is stable, data are representative, measurement systems are suitable, and distributional assumptions are assessed. Control limits are estimated from the supplied subgroup data and are not specification limits. Do not use this software to release product or make safety-critical decisions.

## Windows 11 quick start
```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```
Python 3.11+ is supported.

## Tests
```powershell
pip install -e ".[dev]"
pytest
```

## Repository structure
```text
Manufacturing_Quality_Platform/
├── app.py
├── pyproject.toml
├── requirements.txt
├── src/qualityhub/
├── tests/
├── docs/
└── .github/workflows/tests.yml
```

## Statistical methods
For subgroups of constant size:
- X-bar centre line: grand mean of subgroup means.
- R centre line: mean subgroup range.
- X-bar limits: grand mean ± A2 × average range.
- R limits: D3 × average range and D4 × average range.
- Cp = (USL − LSL) / (6σ within).
- Cpk = min(USL − mean, mean − LSL) / (3σ within).

The application uses standard SPC constants for subgroup sizes 2–10. Other subgroup sizes are rejected rather than silently approximated. The within-process sigma estimate is R-bar / d2.

## Limitations
The application does not perform a measurement-system analysis, determine process stability automatically for every use case, test normality, account for autocorrelation, perform formal batch disposition, or provide electronic signatures. A competent quality professional must review the analysis and assumptions.

## Licence
MIT. See `LICENSE`.
