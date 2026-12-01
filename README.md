# SWYNEX — Data Cleaning & Preparation

**Task 1 | Dataset: UCI Automobile (imports-85) | Tooling: Python, pandas, Excel**

## Project overview
This project cleans the original UCI Automobile dataset, checks data quality, preserves the raw source, and produces analysis-ready CSV and Excel outputs. The workflow is reproducible: run `clean_data.py` to regenerate the cleaned files and audit report.

## Before and after

| Check | Before | After |
|---|---:|---:|
| Records | 205 | 205 |
| Source attributes | 26 | 26 (+ `S.No.` reference field) |
| Missing cells | 59 | 0 |
| Exact duplicate rows | 0 | 0 |
| Source file | `raw/imports-85.data` | Preserved unchanged |

The original data uses `?` to represent missing values. Missing numeric values are imputed using the median within the same vehicle manufacturer, with the overall median as a fallback. Missing `num_of_doors` values are filled using the mode for the corresponding body style, with the overall mode as a fallback. Potential IQR outliers are reported for review and are **not automatically removed or capped**.

## Repository structure

```text
SWYNEX-Data-Cleaning-Preparation/
├── README.md
├── clean_data.py
├── cleaned_automobile.csv
├── cleaned_automobile.xlsx
├── audit_report.txt
├── requirements.txt
└── raw/
    └── imports-85.data
```

## Deliverables
- `README.md` — project overview, methodology, and run instructions.
- `clean_data.py` — complete executable cleaning and validation pipeline.
- `cleaned_automobile.csv` — final cleaned dataset.
- `cleaned_automobile.xlsx` — formatted workbook with Cleaned Data, Data Dictionary, and QA Summary sheets.
- `audit_report.txt` — measured data-quality checks, imputation counts, and validation results.
- `requirements.txt` — Python package dependencies (`pandas`, `openpyxl`).
- `raw/imports-85.data` — original raw dataset, retained unchanged.

## Cleaning workflow
1. Load the headerless UCI file using its 26 documented attributes.
2. Interpret `?` as a missing value.
3. Trim whitespace and standardize categorical text to lowercase.
4. Convert numeric attributes to numeric types.
5. Detect and remove exact duplicate rows if any exist.
6. Impute numeric missing values with manufacturer-level medians, falling back to the global median.
7. Impute missing door counts with body-style mode, falling back to the overall mode.
8. Cast whole-number measures to integer values and add a sequential `S.No.` field.
9. Flag potential IQR outliers in the audit report without deleting them.
10. Validate the generated CSV for row-count preservation and remaining missing values.

## Run locally

Python 3.9 or newer is recommended.

```bash
pip install -r requirements.txt
python clean_data.py
```

The script expects `raw/imports-85.data` relative to the repository root and writes the three generated outputs into the repository root.

To use a different input or output directory:

```bash
python clean_data.py --input path/to/imports-85.data --output-dir path/to/output
```

## Data source
D. Dua and C. Graff, UCI Machine Learning Repository, **Automobile** dataset (imports-85).

- Dataset page: https://archive.ics.uci.edu/dataset/10/automobile
- Original dataset file: `raw/imports-85.data`

## Important methodology notes
- Imputation is a documented statistical choice; imputed values are estimates, not recovered original values.
- No rows are removed for missing values.
- IQR outlier flags are diagnostic only.
- The original raw file is retained unchanged so the cleaning process can be audited and repeated.

## GitHub repository
https://github.com/Teja10-sys/SWYNEX-Data-Cleaning-Preparation
