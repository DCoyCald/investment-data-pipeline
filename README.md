
# Investment Portfolio Data Pipeline

**An End-to-End Investment Data Engineering Project using Python, SQL, and DuckDB**

---

## 1. Project Overview

This project implements an end-to-end Investment Portfolio Data Pipeline designed to ingest, validate, transform, and analyze synthetic investment position data.

The project simulates a data engineering workflow within an Asset Management environment, focusing on investment portfolio analytics and financial data quality.

The pipeline follows the Medallion Architecture (Bronze, Silver, and Gold layers) to transform raw investment data into structured financial information ready for analytical reporting.

All datasets are synthetic and generated exclusively for educational and portfolio purposes.

## 2. Business Objectives

The main objectives of this project are:

- Ingest investment position data from CSV files.
- Store raw financial data using DuckDB.
- Implement data cleaning and validation processes.
- Detect missing values, invalid records, and duplicate positions.
- Calculate market value at the investment position level.
- Generate portfolio-level valuation summaries.
- Analyze asset allocation across investment portfolios.
- Implement automated data quality tests.
- Monitor pipeline execution using Python logging.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data pipeline development |
| SQL | Data transformation and financial analytics |
| DuckDB | Analytical database |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Source code management |
| VS Code | Development environment |

## 4. Project Architecture

The project follows the Medallion Architecture, separating data processing into three layers.

```text
                  SOURCE DATA
                       |
                       v
              CSV Investment Data
                       |
                       v
              +----------------+
              |  BRONZE LAYER  |
              |                |
              | Raw Data       |
              | Data Ingestion |
              +----------------+
                       |
                       v
              +----------------+
              |  SILVER LAYER  |
              |                |
              | Data Cleaning  |
              | Data Quality   |
              | Validation     |
              +----------------+
                       |
                       v
              +----------------+
              |   GOLD LAYER   |
              |                |
              | Market Value   |
              | Portfolio Value|
              | Asset Allocation|
              +----------------+
                       |
                       v
              Investment Analytics
```

### Bronze Layer – Raw Data Ingestion

The Bronze layer stores the original investment position data.

Main functionalities:

- CSV file ingestion.
- Data loading into DuckDB.
- Raw data storage.
- Initial record count validation.

### Silver Layer – Data Quality and Transformation

The Silver layer cleans and standardizes investment data.

Implemented validation rules:

- Missing portfolio identifiers.
- Missing security identifiers.
- Missing security names.
- Invalid asset classes.
- Negative or zero quantities.
- Invalid prices.
- Missing or unsupported currencies.
- Duplicate investment positions.

Invalid records are separated into an exception table for further investigation.

### Gold Layer – Investment Portfolio Analytics

The Gold layer transforms validated investment data into financial metrics.

Main outputs:

- Position-level market value.
- Portfolio-level valuation.
- Asset allocation percentages.
- Portfolio summary reporting.

## 5. Project Structure

```text
investment-portfolio-data-pipeline/
│
├── data/
│   ├── raw/
│   │   ├── positions.csv
│   │   └── positions_dirty.csv
│   │
│   └── processed/
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── logger.py
│   ├── generate_data.py
│   ├── generate_dirty_data.py
│   ├── load_bronze.py
│   ├── load_dirty_bronze.py
│   ├── prepare_production_silver.py
│   ├── transform_silver.py
│   ├── build_gold.py
│   ├── validate_bronze.py
│   ├── validate_silver.py
│   └── validate_gold.py
│
├── sql/
│   ├── 01_create_bronze.sql
│   ├── 02_validate_bronze.sql
│   ├── 03_create_silver.sql
│   ├── 04_transform_silver.sql
│   ├── 05_validate_silver.sql
│   ├── 06_transform_production_silver.sql
│   ├── 07_create_gold_positions.sql
│   ├── 08_portfolio_summary.sql
│   ├── 09_asset_allocation.sql
│   └── 10_gold_analysis.sql
│
├── tests/
│   ├── test_portfolio_calculations.py
│   └── test_gold_data.py
│
├── logs/
│
├── docs/
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 6. Financial Concepts

This project introduces fundamental concepts used in Asset Management and Investment Data Engineering.

### Investment Position

An investment position represents the quantity of a financial instrument held within a portfolio.

Example:

| Field | Value |
|---|---|
| Portfolio ID | PORT001 |
| Security ID | SEC001 |
| Security Name | Alpha Technology |
| Quantity | 10 |
| Price | $200 |
| Currency | USD |

### Market Value

Market Value represents the monetary value of an investment position.

Formula:

```text
Market Value = Quantity × Price
```

Example:

```text
10 × $200 = $2,000
```

### Portfolio Value

Portfolio Value represents the total market value of all investment positions within a portfolio.

Formula:

```text
Portfolio Value = SUM(Market Value)
```

### Asset Allocation

Asset Allocation measures the percentage of a portfolio invested in each asset category.

Formula:

```text
Asset Allocation (%) =
(Asset Class Market Value / Portfolio Value) × 100
```

## 7. Gold Layer – Financial Results

The pipeline generates the following analytical outputs using the synthetic investment dataset.

### Portfolio Summary

| Portfolio ID | Positions | Portfolio Value |
|---|---:|---:|
| PORT001 | 4 | $7,000 |
| PORT002 | 2 | $7,000 |
| **Total** | **6** | **$14,000** |

### Asset Allocation – PORT001

| Asset Class | Market Value | Allocation |
|---|---:|---:|
| Equity | $4,000 | 57.14% |
| ETF | $2,000 | 28.57% |
| Fixed Income | $1,000 | 14.29% |
| **Total** | **$7,000** | **100%** |

### Asset Allocation – PORT002

| Asset Class | Market Value | Allocation |
|---|---:|---:|
| Mutual Fund | $4,000 | 57.14% |
| Fixed Income | $3,000 | 42.86% |
| **Total** | **$7,000** | **100%** |

## 8. Data Quality Framework

The project includes a separate dataset containing intentionally invalid records to simulate real-world financial data quality challenges.

Examples include:

| Issue | Validation Result |
|---|---|
| Duplicate investment position | DUPLICATE_POSITION |
| Negative quantity | INVALID_QUANTITY |
| Zero price | INVALID_PRICE |
| Unsupported asset class | INVALID_ASSET_CLASS |
| Missing security ID | MISSING_SECURITY_ID |
| Missing currency | INVALID_CURRENCY |

Rejected records are stored separately to preserve traceability and support investigation.

## 9. Automated Testing

Automated testing is implemented using Pytest.

The test suite covers:

- Market value calculations.
- Decimal precision.
- Zero quantity calculations.
- Gold table record counts.
- Portfolio valuation accuracy.
- Total investment value.
- Asset allocation consistency.

Run the tests:

```bash
python -m pytest -v
```

Expected result:

```text
7 passed
```

The tests depend on the pipeline having been executed and the Gold tables being available in DuckDB.

## 10. Logging and Monitoring

The project implements Python logging to track pipeline execution.

The logging framework records:

- Pipeline initialization.
- SQL transformation execution.
- Successful operations.
- Execution errors.
- Pipeline completion status.

Logs are stored in:

```text
logs/pipeline.log
```

## 11. Installation and Setup

### Prerequisites

- Python 3.10 or higher.
- Visual Studio Code.
- Git.
- macOS or another Python-compatible operating system.

### Step 1 – Clone the Repository

```bash
git clone investment-data-pipeline
```

Navigate into the project:

```bash
cd investment-portfolio-data-pipeline
```

### Step 2 – Create a Virtual Environment

```bash
python3 -m venv .venv
```

Activate it:

```bash
source .venv/bin/activate
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 – Generate Synthetic Data

```bash
python -m src.generate_data
```

### Step 5 – Load Bronze Layer

```bash
python -m src.load_bronze
```

### Step 6 – Prepare Silver Layer

```bash
python -m src.prepare_production_silver
```

### Step 7 – Build Gold Layer

```bash
python -m src.build_gold
```

### Step 8 – Validate Results

```bash
python -m src.validate_gold
```

### Step 9 – Run Automated Tests

```bash
python -m pytest -v
```

## 12. Future Improvements

Potential future enhancements include:

- Historical investment position tracking.
- Portfolio performance calculations.
- Benchmark comparisons.
- Fixed Income analytics.
- Bond yield and duration calculations.
- Portfolio risk metrics.
- Volatility analysis.
- Derivatives exposure analysis.
- Multi-currency portfolio valuation.
- Automated pipeline scheduling.
- Advanced reconciliation between investment systems and custodians.

## 13. Skills Demonstrated

This project demonstrates foundational skills in:

- Investment Data Engineering.
- Financial Data Processing.
- Python Development.
- SQL Analytics.
- DuckDB.
- Medallion Architecture.
- Data Quality Management.
- Financial Data Validation.
- Portfolio Analytics.
- Automated Testing.
- Logging and Monitoring.
- Git and GitHub.

## 14. Disclaimer

This project is an independent educational portfolio project.

It uses entirely synthetic financial data and does not contain actual New York Life Investments data, proprietary information, client records, or investment recommendations.

The financial calculations are simplified for educational purposes and should not be interpreted as institutional valuation or investment accounting methodologies.

---

**Author:** Daniel Coy

**Project:** Investment Portfolio Data Pipeline

**Domain:** Asset Management | Investment Data Engineering | Portfolio Analytics
