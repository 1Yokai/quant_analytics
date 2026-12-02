# Quantitative Analytics Platform

A Python-based quantitative research platform for analyzing financial markets, modeling risk, and studying portfolio performance using historical MOEX market data.

The project combines three main areas:

- **Quantitative Research** — statistical analysis of financial time series, return distributions, volatility, and dependencies between assets.
- **Risk Management** — volatility modeling, Value at Risk (VaR), Conditional Value at Risk (CVaR), and risk assessment.
- **Portfolio Analytics** — portfolio optimization, performance evaluation, and strategy backtesting.

## Research Scope

The initial research universe consists of 17 MOEX-listed instruments:

`SBER`, `GAZP`, `LKOH`, `ROSN`, `NVTK`, `GMKN`, `TATN`, `SNGS`, `PLZL`, `CHMF`, `NLMK`, `MAGN`, `MTSS`, `MGNT`, `ALRS`, `MOEX`, `VTBR`.

Historical daily data covers the period from January 2014 to November 2026.

The platform is designed around:
- Daily market data.
- Long and Wide data representations.
- Raw and adjusted price series.
- Simple and logarithmic returns.
- Parquet-based data storage.
- Reproducible quantitative experiments.

## Project Structure

```text
quant_analytics/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
│   ├── 01_data_exploration.ipynb
│   ├── 02_return_analysis.ipynb
│   └── 03_statistical_analysis.ipynb
├── reports/
├── src/
│   └── moexrisk/
├── tests/
├── config.yaml
├── pyproject.toml
├── requirements.txt
└── README.md
```

## Technology Stack

- Python
- NumPy
- pandas
- SciPy
- statsmodels
- Matplotlib
- Seaborn
- Plotly
- PyArrow
- pytest

Additional libraries will be introduced as the platform develops.

## Development Status

The project is under active development.

| Component | Status |
|---|---|
| Historical MOEX data collection | Initial implementation |
| Data exploration | Initial implementation |
| Data validation | Initial implementation |
| Return analysis | In progress |
| Statistical research | In progress |
| Volatility modeling | Planned |
| Risk management | Planned |
| Portfolio optimization | Planned |
| Strategy backtesting | Planned |

## Installation

Clone the repository:

```bash
git clone https://github.com/1Yokai/quant_analytics.git
cd quant_analytics
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate it on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Install the project in editable mode:

```bash
pip install -e .
```

## Research Workflow

The project follows a modular research workflow:

1. Market data collection and validation.
2. Exploratory data analysis.
3. Statistical analysis of returns.
4. Dependence and correlation analysis.
5. Volatility modeling.
6. Risk measurement.
7. Portfolio optimization.
8. Strategy backtesting.

Research notebooks are used for experiments and interpretation, while reusable analytical functionality is gradually moved into the `src/moexrisk` package.

## Author

Developed as an independent quantitative analytics and financial research project.