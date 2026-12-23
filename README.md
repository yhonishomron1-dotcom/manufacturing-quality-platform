# Manufacturing Quality Assurance Platform

## Industrial Quality Assurance and Statistical Process Control Platform

A Python-based manufacturing quality assurance and statistical process control (SPC) demonstrator built using synthetic production data.

The platform showcases core quality engineering concepts, including process monitoring, control chart analysis, process capability assessment, out-of-specification (OOS) detection, data visualization, reporting, and quality-focused data management. It is intended as a software engineering and quality analytics portfolio project that demonstrates the application of Python to manufacturing and quality assurance workflows.

> **Important:** This is an educational and portfolio demonstration project, not a validated quality management system, manufacturing execution system (MES), or product release decision tool.
>
> All seeded records are synthetic. Capability indices are meaningful only when the process is stable, the data are representative, measurement systems are suitable, and distributional assumptions have been appropriately assessed. Control limits are estimated from subgroup data and are not specification limits.
>
> Do not use this software for product disposition, regulatory compliance decisions, or safety-critical manufacturing activities.

---

## Features

- Batch and measurement record management
- X-bar and R chart calculations for rational subgroups
- Cp and Cpk process capability analysis
- Configurable specification limits
- Out-of-specification (OOS) detection
- Trend and distribution visualization
- CSV data export
- SQLite database persistence
- Automated testing
- GitHub Actions continuous integration

---

## Technology Stack

- Python
- Streamlit
- SQLite
- Pandas
- NumPy
- SciPy
- Matplotlib
- Pytest
- GitHub Actions

---

## Applications

### Manufacturing Quality Control

- Statistical process monitoring
- Process performance trending
- Batch quality assessment
- Out-of-specification investigation

### Process Capability Assessment

- Cp analysis
- Cpk analysis
- Process centering evaluation
- Manufacturing process improvement

### Quality Analytics

- Process trend analysis
- Distribution visualization
- Data-driven decision support
- Quality reporting

### Engineering Demonstration

- Software engineering practices
- Quality system concepts
- Manufacturing analytics
- Scientific computing workflows

---

## Windows 11 Quick Start

### Create a Virtual Environment

```powershell
py -3.12 -m venv .venv
```

### Activate the Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### Install Dependencies

```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### Launch the Application

```powershell
streamlit run app.py
```

Python 3.11+ is supported.

---

## Running Tests

Install development dependencies:

```powershell
pip install -e ".[dev]"
```

Run the automated test suite:

```powershell
pytest
```

---

## Repository Structure

```text
Manufacturing_Quality_Platform/
│
├── app.py
├── pyproject.toml
├── requirements.txt
│
├── src/
│   └── qualityhub/
│
├── tests/
├── docs/
│
└── .github/
    └── workflows/
        └── tests.yml
```

---

## Statistical Methods

For rational subgroups of constant size:

- X-bar centre line = Grand mean of subgroup means
- R centre line = Mean subgroup range
- X-bar control limits = Grand mean ± A2 × average range
- R control limits = D3 × average range and D4 × average range
- Cp = (USL − LSL) / (6σwithin)
- Cpk = min(USL − mean, mean − LSL) / (3σwithin)

The platform uses standard SPC constants for subgroup sizes between 2 and 10.

Other subgroup sizes are rejected rather than approximated.

The within-process sigma estimate is calculated as:

```text
σwithin = R̄ / d2
```

---

## Example Outputs

The platform can generate:

- X-bar control charts
- R charts
- Process capability metrics
- OOS summaries
- Trend charts
- Distribution plots
- Quality reports
- CSV exports

---

## Limitations

The application does not:

- Perform measurement system analysis (MSA)
- Automatically assess process stability in every scenario
- Test normality assumptions
- Account for autocorrelation
- Perform formal batch disposition decisions
- Provide electronic signatures
- Function as a validated GMP quality system

A qualified quality professional should review all analyses, assumptions, and conclusions.

---

## Future Development

Planned enhancements include:

- Advanced SPC dashboards
- Process capability reporting
- CAPA management
- User authentication
- Audit trails
- PDF reporting
- Manufacturing KPI monitoring
- Batch genealogy tracking
- Quality event management

---

## Disclaimer

This repository demonstrates software engineering, statistical process control, manufacturing analytics, and quality assurance concepts using synthetic data.

The application is intended solely for educational, portfolio, and demonstration purposes and must not be used for manufacturing release decisions, regulatory submissions, or safety-critical operations.

---

## Licence
<br>
Copyright © 2026 Yhoni D. Shomron. All Rights Reserved.
<br>
This project is proprietary intellectual property. Unauthorised copying, modification, redistribution, or commercial use is prohibited without prior written permission.
<br>
See the `LICENSE` file for full terms.

---

## Author

**Yhoni D. Shomron**

Quality Assurance • Manufacturing Analytics • Statistical Process Control • Scientific Computing • Python Development
