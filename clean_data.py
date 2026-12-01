#!/usr/bin/env python3
"""
SWYNEX Task 1 - Data Cleaning & Preparation
Dataset: UCI Automobile (imports-85)

Run from the repository root:
    pip install -r requirements.txt
    python clean_data.py

The original file in raw/imports-85.data is never modified.
Outputs:
    cleaned_automobile.csv
    cleaned_automobile.xlsx
    audit_report.txt
"""
from __future__ import annotations

import argparse
from datetime import datetime
from pathlib import Path
import shutil
import sys

import pandas as pd
from openpyxl.styles import Font, PatternFill, Border, Side, Alignment
from openpyxl.worksheet.table import Table, TableStyleInfo
from openpyxl.utils import get_column_letter

COLUMNS = [
    "symboling", "normalized_losses", "make", "fuel_type", "aspiration",
    "num_of_doors", "body_style", "drive_wheels", "engine_location",
    "wheel_base", "length", "width", "height", "curb_weight", "engine_type",
    "num_of_cylinders", "engine_size", "fuel_system", "bore", "stroke",
    "compression_ratio", "horsepower", "peak_rpm", "city_mpg",
    "highway_mpg", "price",
]
NUMERIC_COLUMNS = [
    "symboling", "normalized_losses", "wheel_base", "length", "width",
    "height", "curb_weight", "engine_size", "bore", "stroke",
    "compression_ratio", "horsepower", "peak_rpm", "city_mpg",
    "highway_mpg", "price",
]
INTEGER_COLUMNS = [
    "symboling", "normalized_losses", "curb_weight", "engine_size",
    "horsepower", "peak_rpm", "city_mpg", "highway_mpg",
]
CATEGORICAL_COLUMNS = [
    "make", "fuel_type", "aspiration", "num_of_doors", "body_style",
    "drive_wheels", "engine_location", "engine_type", "num_of_cylinders",
    "fuel_system",
]
DATA_DICTIONARY = {
    "S.No.": "Sequential row number added for convenient reference.",
    "symboling": "Insurance risk rating assigned to the vehicle (-3 to +3).",
    "normalized_losses": "Relative average insurance loss payment per insured vehicle.",
    "make": "Vehicle manufacturer.",
    "fuel_type": "Fuel type (gas or diesel).",
    "aspiration": "Engine aspiration type (standard or turbocharged).",
    "num_of_doors": "Number of vehicle doors.",
    "body_style": "Vehicle body style.",
    "drive_wheels": "Drive-wheel configuration.",
    "engine_location": "Engine location (front or rear).",
    "wheel_base": "Distance between front and rear axles, in inches.",
    "length": "Vehicle length, in inches.",
    "width": "Vehicle width, in inches.",
    "height": "Vehicle height, in inches.",
    "curb_weight": "Vehicle curb weight, in pounds.",
    "engine_type": "Engine configuration/type.",
    "num_of_cylinders": "Number of engine cylinders.",
    "engine_size": "Engine displacement, in cubic centimetres.",
    "fuel_system": "Fuel delivery system.",
    "bore": "Cylinder bore diameter, in inches.",
    "stroke": "Piston stroke, in inches.",
    "compression_ratio": "Engine compression ratio.",
    "horsepower": "Engine horsepower.",
    "peak_rpm": "Engine peak revolutions per minute.",
    "city_mpg": "Fuel economy in city driving, miles per gallon.",
    "highway_mpg": "Fuel economy on highways, miles per gallon.",
    "price": "Vehicle price in the source dataset's currency units.",
}


def load_raw(path: Path) -> pd.DataFrame:
    if not path.exists():
        raise FileNotFoundError(
            f"Raw dataset not found: {path}. Keep imports-85.data in the raw/ folder."
        )
    df = pd.read_csv(
        path, header=None, names=COLUMNS, na_values=["?"], skipinitialspace=True
    )
    if len(df.columns) != 26:
        raise ValueError(f"Expected 26 source columns, found {len(df.columns)}.")
    return df


def clean_dataset(raw: pd.DataFrame):
    df = raw.copy()
    initial_missing = df.isna().sum()
    initial_duplicates = int(df.duplicated().sum())

    # Normalize whitespace and casing for categorical text fields.
    for col in CATEGORICAL_COLUMNS:
        df[col] = df[col].map(
            lambda value: value.strip().lower() if isinstance(value, str) else value
        )

    # Parse numeric fields explicitly; non-numeric tokens become missing and are audited.
    for col in NUMERIC_COLUMNS:
        df[col] = pd.to_numeric(df[col], errors="coerce")

    # Remove only fully identical records. No duplicates exist in the supplied source.
    if initial_duplicates:
        df = df.drop_duplicates().copy()

    # Impute numeric missing values with manufacturer-level median, then global median.
    # This keeps every source record and uses comparable vehicles where possible.
    imputation_log = {}
    for col in NUMERIC_COLUMNS:
        missing_before = int(df[col].isna().sum())
        if missing_before:
            group_medians = df.groupby("make", dropna=False)[col].transform("median")
            df[col] = df[col].fillna(group_medians)
            global_median = df[col].median()
            df[col] = df[col].fillna(global_median)
            imputation_log[col] = {
                "missing_before": missing_before,
                "filled": int(missing_before - df[col].isna().sum()),
                "method": "manufacturer median; global median fallback",
            }

    # Door count is categorical: use the most common door count for that body style,
    # then the overall mode as a fallback.
    door_missing = int(df["num_of_doors"].isna().sum())
    if door_missing:
        body_modes = df.groupby("body_style")["num_of_doors"].agg(
            lambda s: s.mode().iloc[0] if not s.mode().empty else pd.NA
        )
        mask = df["num_of_doors"].isna()
        df.loc[mask, "num_of_doors"] = df.loc[mask, "body_style"].map(body_modes)
        overall_mode = df["num_of_doors"].mode()
        if not overall_mode.empty:
            df["num_of_doors"] = df["num_of_doors"].fillna(overall_mode.iloc[0])
        imputation_log["num_of_doors"] = {
            "missing_before": door_missing,
            "filled": int(door_missing - df["num_of_doors"].isna().sum()),
            "method": "body-style mode; overall mode fallback",
        }

    # Cast whole-number measures to nullable integer type.
    for col in INTEGER_COLUMNS:
        df[col] = df[col].round().astype("Int64")

    # Serial number is a derived row identifier, not an original UCI attribute.
    df.insert(0, "S.No.", range(1, len(df) + 1))
    return df, initial_missing, initial_duplicates, imputation_log


def build_audit(raw, cleaned, initial_missing, initial_duplicates, imputation_log):
    missing_before_total = int(initial_missing.sum())
    missing_after = int(cleaned.isna().sum().sum())
    duplicate_after = int(cleaned.duplicated(subset=COLUMNS).sum())
    outlier_lines = []
    for col in NUMERIC_COLUMNS:
        series = pd.to_numeric(cleaned[col], errors="coerce").dropna()
        q1, q3 = series.quantile([0.25, 0.75])
        iqr = q3 - q1
        low, high = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        count = int(((series < low) | (series > high)).sum())
        if count:
            outlier_lines.append(f"  - {col}: {count} potential IQR outlier(s)")
    lines = [
        "SWYNEX TASK 1 - DATA CLEANING & PREPARATION",
        "UCI Automobile (imports-85) dataset",
        "=" * 58,
        f"Report generated: {datetime.now().astimezone().isoformat(timespec='seconds')}",
        "",
        "SOURCE / INPUT",
        f"  Original rows: {len(raw)}",
        f"  Original columns: {len(raw.columns)}",
        f"  Missing-value markers interpreted as null: '?'",
        f"  Exact duplicate rows detected before cleaning: {initial_duplicates}",
        "",
        "MISSING VALUES BEFORE CLEANING",
        f"  Total missing cells: {missing_before_total}",
    ]
    for col, count in initial_missing[initial_missing > 0].items():
        lines.append(f"  - {col}: {int(count)}")
    lines += [
        "",
        "CLEANING ACTIONS",
        "  1. Read the headerless source using the documented 26-column UCI schema.",
        "  2. Interpreted '?' as missing data.",
        "  3. Trimmed whitespace and standardized categorical text to lowercase.",
        "  4. Converted numeric fields to numeric data types; invalid tokens become null.",
        "  5. Removed exact duplicate rows only (if present).",
        "  6. Imputed numeric nulls using manufacturer median, then global median fallback.",
        "  7. Imputed missing door counts using body-style mode, then overall mode fallback.",
        "  8. Cast whole-number measures to nullable integer values.",
        "  9. Added S.No. as a sequential reference field.",
        " 10. Flagged IQR outliers for review; did not delete or cap them.",
        "",
        "IMPUTATION DETAILS",
    ]
    for col, info in imputation_log.items():
        lines.append(
            f"  - {col}: {info['missing_before']} missing; {info['filled']} filled; "
            f"method: {info['method']}"
        )
    lines += [
        "",
        "FINAL VALIDATION",
        f"  Final rows: {len(cleaned)}",
        f"  Final columns (including S.No.): {len(cleaned.columns)}",
        f"  Missing cells remaining: {missing_after}",
        f"  Exact duplicate data rows remaining: {duplicate_after}",
        f"  Rows retained: {len(cleaned)} of {len(raw)}",
        "",
        "POTENTIAL OUTLIERS (IQR RULE; REVIEW ONLY)",
    ]
    lines.extend(outlier_lines or ["  None detected."])
    lines += [
        "",
        "INTERPRETATION / LIMITATIONS",
        "  - Median/mode imputation preserves records but introduces estimated values.",
        "  - Manufacturer-level medians are used where available; global medians are fallback.",
        "  - IQR flags are statistical review signals, not proof of incorrect data.",
        "  - The source dataset is preserved unchanged in raw/imports-85.data.",
        "  - S.No. is added by this project and is not an original UCI attribute.",
        "",
        "OUTPUT FILES",
        "  cleaned_automobile.csv",
        "  cleaned_automobile.xlsx",
        "  audit_report.txt",
    ]
    return "\n".join(lines) + "\n"


def write_excel(df: pd.DataFrame, output_path: Path, audit_text: str):
    dictionary = pd.DataFrame(
        [{"Column": col, "Description": DATA_DICTIONARY.get(col, "")} for col in df.columns]
    )
    summary = pd.DataFrame(
        [
            ["Dataset", "UCI Automobile (imports-85)"],
            ["Rows", len(df)],
            ["Columns including S.No.", len(df.columns)],
            ["Missing values after cleaning", int(df.isna().sum().sum())],
            ["Exact duplicate data rows after cleaning", int(df.duplicated(subset=COLUMNS).sum())],
            ["Cleaning policy", "Median/mode imputation; no outlier deletion"],
        ],
        columns=["Metric", "Result"],
    )
    with pd.ExcelWriter(output_path, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Cleaned Data", index=False)
        dictionary.to_excel(writer, sheet_name="Data Dictionary", index=False)
        summary.to_excel(writer, sheet_name="QA Summary", index=False)
        wb = writer.book
        navy = "17365D"
        blue = "D9EAF7"
        white = "FFFFFF"
        thin_blue = Side(style="thin", color="B4C7E7")

        for ws in wb.worksheets:
            ws.freeze_panes = "A2"
            ws.sheet_view.showGridLines = False
            ws.auto_filter.ref = ws.dimensions
            for cell in ws[1]:
                cell.font = Font(bold=True, color=white)
                cell.fill = PatternFill("solid", fgColor=navy)
                cell.alignment = Alignment(horizontal="center", vertical="center")
                cell.border = Border(bottom=thin_blue)
            ws.row_dimensions[1].height = 24
            for col_cells in ws.columns:
                letter = get_column_letter(col_cells[0].column)
                max_len = max(
                    (len(str(c.value)) if c.value is not None else 0)
                    for c in col_cells[: min(ws.max_row, 250)]
                )
                ws.column_dimensions[letter].width = min(max(max_len + 2, 12), 34)

        data_ws = wb["Cleaned Data"]
        data_ws.freeze_panes = "D2"
        data_ws.auto_filter.ref = data_ws.dimensions
        if data_ws.max_row > 1:
            table = Table(displayName="AutomobileData", ref=data_ws.dimensions)
            table.tableStyleInfo = TableStyleInfo(
                name="TableStyleMedium2", showFirstColumn=False,
                showLastColumn=False, showRowStripes=True, showColumnStripes=False
            )
            data_ws.add_table(table)
        for cell in data_ws["A"][1:]:
            cell.font = Font(bold=True, color=navy)
        for row in data_ws.iter_rows(min_row=2):
            for cell in row:
                if cell.column > 1 and isinstance(cell.value, (int, float)):
                    cell.number_format = "#,##0.00" if isinstance(cell.value, float) and not cell.value.is_integer() else "#,##0"
        dict_ws = wb["Data Dictionary"]
        dict_ws.column_dimensions["A"].width = 26
        dict_ws.column_dimensions["B"].width = 88
        for row in dict_ws.iter_rows(min_row=2):
            row[1].alignment = Alignment(wrap_text=True, vertical="top")
        summary_ws = wb["QA Summary"]
        summary_ws.column_dimensions["A"].width = 42
        summary_ws.column_dimensions["B"].width = 64
        for row in summary_ws.iter_rows(min_row=2):
            for cell in row:
                cell.alignment = Alignment(wrap_text=True, vertical="top")


def main():
    parser = argparse.ArgumentParser(description="Clean the UCI Automobile imports-85 dataset.")
    parser.add_argument("--input", default="raw/imports-85.data", help="Path to unchanged raw .data file")
    parser.add_argument("--output-dir", default=".", help="Directory for generated output files")
    args = parser.parse_args()
    input_path = Path(args.input)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    raw = load_raw(input_path)
    cleaned, initial_missing, initial_duplicates, imputation_log = clean_dataset(raw)
    audit = build_audit(raw, cleaned, initial_missing, initial_duplicates, imputation_log)

    csv_path = output_dir / "cleaned_automobile.csv"
    xlsx_path = output_dir / "cleaned_automobile.xlsx"
    audit_path = output_dir / "audit_report.txt"
    cleaned.to_csv(csv_path, index=False)
    write_excel(cleaned, xlsx_path, audit)
    audit_path.write_text(audit, encoding="utf-8")

    # Fail fast if generated deliverables do not meet the intended quality checks.
    check = pd.read_csv(csv_path)
    if len(check) != len(raw) or check.isna().sum().sum() != 0:
        raise RuntimeError("Output validation failed: row count changed or nulls remain.")
    print(f"Completed successfully. Rows: {len(check)}; columns: {len(check.columns)}")
    print(f"Created: {csv_path}, {xlsx_path}, {audit_path}")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
