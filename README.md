# SWYNEX --- Data Cleaning, Preparation & Exploratory Data Analysis

**Tasks 1 & 2 \| Dataset: UCI Automobile (imports-85) \| Tools: Python,
pandas, Excel, Google Colab**

------------------------------------------------------------------------

## Project overview

This repository documents two stages of a data analysis workflow using
the UCI Automobile dataset:

-   **Task 1 -- Data Cleaning & Preparation:** Clean the original
    dataset, check data quality, preserve the raw source, and generate
    analysis-ready CSV and Excel outputs.
-   **Task 2 -- Exploratory Data Analysis (EDA):** Use the cleaned
    dataset to calculate descriptive statistics, explore relationships
    between automobile features, create visualizations, and identify
    useful trends, patterns, and anomalies.

The workflow is designed to be reproducible. Task 1 uses `clean_data.py`
to regenerate the cleaned files and audit report. Task 2 is provided as
a Google Colab-compatible Jupyter notebook.

## Repository structure

``` text
SWYNEX-Data-Cleaning-Preparation/
├── README.md
├── clean_data.py
├── Automobile_EDA_Google_Colab.ipynb
├── cleaned_automobile.csv
├── cleaned_automobile.xlsx
├── audit_report.txt
└── raw/
    └── imports-85.data
```
-----------------------------------------------------------------------

# Task 1 --- Data Cleaning & Preparation

## Objective

To clean the original UCI Automobile dataset, handle missing values,
validate data quality, and prepare reliable data files for further
analysis.

## Before and after

  Check                                   Before                            After
  ---------------------- ----------------------- --------------------------------
  Records                                    205                              205
  Source attributes                           26   26 (+ `S.No.` reference field)
  Missing cells                               59                                0
  Exact duplicate rows                         0                                0
  Source file              `raw/imports-85.data`              Preserved unchanged

The original data uses `?` to represent missing values. Missing numeric
values are imputed using the median within the same vehicle
manufacturer, with the overall median as a fallback. Missing
`num_of_doors` values are filled using the mode for the corresponding
body style, with the overall mode as a fallback. Potential IQR outliers
are reported for review and are **not automatically removed or capped**.

## Cleaning workflow

1.  Load the headerless UCI file using its 26 documented attributes.
2.  Interpret `?` as a missing value.
3.  Trim whitespace and standardize categorical text to lowercase.
4.  Convert numeric attributes to numeric types.
5.  Detect and remove exact duplicate rows if any exist.
6.  Impute numeric missing values with manufacturer-level medians,
    falling back to the global median.
7.  Impute missing door counts with body-style mode, falling back to the
    overall mode.
8.  Cast whole-number measures to integer values and add a sequential
    `S.No.` field.
9.  Flag potential IQR outliers in the audit report without deleting
    them.
10. Validate the generated CSV for row-count preservation and remaining
    missing values.

## Task 1 deliverables

-   `clean_data.py` --- executable cleaning and validation pipeline.
-   `cleaned_automobile.csv` --- final cleaned dataset.
-   `cleaned_automobile.xlsx` --- formatted workbook with Cleaned Data,
    Data Dictionary, and QA Summary sheets.
-   `audit_report.txt` --- data-quality checks, imputation counts, and
    validation results.
-   `raw/imports-85.data` --- original raw dataset, retained unchanged.

## Run Task 1 locally

Python 3.9 or newer is recommended.

``` bash
pip install pandas openpyxl
python clean_data.py
```

The script expects `raw/imports-85.data` relative to the repository root
and writes the generated outputs into the repository root.

To use a different input or output directory:

``` bash
python clean_data.py --input path/to/imports-85.data --output-dir path/to/output
```

------------------------------------------------------------------------

# Task 2 --- Exploratory Data Analysis (EDA)

## Objective

To perform exploratory analysis on the cleaned automobile dataset using
Python in Google Colab, calculate important statistical measures,
visualize distributions and relationships, and identify meaningful
insights, trends, patterns, and potential anomalies.

## Tools and libraries

-   **Google Colab** --- cloud-based notebook environment.
-   **Python** --- programming language used for analysis.
-   **Pandas** --- loading, organizing, filtering, and summarizing data.
-   **NumPy** --- numerical operations.
-   **Matplotlib** --- data visualization.
-   **Seaborn** --- statistical charts and visual exploration.
-   **openpyxl** --- Excel workbook support.

## Dataset used

The EDA uses the cleaned UCI Automobile dataset produced in Task 1.

  Dataset property                                  Value
  --------------------------------------------- ---------
  Automobile records analyzed                         205
  Analytical columns                                   26
  Missing values reported in cleaned workbook           0
  Exact duplicate records reported                      0
  Target / outcome variable explored              `price`

The `S.No.` column is a reference field and is excluded from the 26
analytical columns.

## EDA workflow

1.  Import the required Python libraries.
2.  Upload and read the cleaned Excel workbook in Google Colab.
3.  Inspect the dataset dimensions, column names, and data types.
4.  Verify missing values and duplicate records.
5.  Separate numerical and categorical variables.
6.  Calculate descriptive statistics such as count, mean, median,
    standard deviation, minimum, maximum, and quartiles.
7.  Explore categorical variables such as manufacturer, fuel type, body
    style, drive wheels, and engine location.
8.  Visualize automobile price distributions using a histogram and box
    plot.
9.  Compare body-style frequencies using a bar chart.
10. Compare average automobile prices by fuel type.
11. Explore relationships between engine size, horsepower, and price
    using scatter plots.
12. Calculate correlations and visualize them using a heatmap.
13. Examine the relationship between city and highway fuel efficiency.
14. Compare price distributions across body styles.
15. Detect potential price outliers using the Interquartile Range (IQR)
    method.
16. Inspect variables with no variation and document data-quality
    anomalies.
17. Summarize the findings and prepare the final conclusion.

## Visualizations included

The notebook generates the following charts from the cleaned dataset:

-   Histogram and box plot of automobile prices.
-   Bar chart showing the number of automobiles by body style.
-   Bar chart comparing average price by fuel type.
-   Scatter plot of engine size versus price with a trend line.
-   Scatter plot of horsepower versus price with a trend line.
-   Correlation heatmap of numerical variables.
-   Scatter plot comparing city MPG and highway MPG.
-   Box plot comparing automobile prices across body styles.

## Key statistical findings

The following results were calculated from the 205 cleaned automobile
records. Price values are reported in the dataset's original units.

  Measure                                               Result
  ----------------------------------- ------------------------
  Mean automobile price                              13,284.51
  Median automobile price                               10,295
  Minimum automobile price                               5,118
  Maximum automobile price                              45,400
  Most common body style                    Sedan (96 records)
  Second most common body style         Hatchback (70 records)
  Most represented manufacturer            Toyota (32 records)
  Average diesel automobile price                    15,838.15
  Average gas automobile price                       13,008.44
  Engine size--price correlation                         0.874
  Horsepower--price correlation                          0.811
  City MPG--highway MPG correlation                      0.971
  City MPG--price correlation                           -0.685
  Highway MPG--price correlation                        -0.696

## Five major insights

### 1. Automobile price distribution

The mean automobile price is 13,284.51, while the median is 10,295. The
mean being higher than the median indicates that higher-priced vehicles
pull the average upward. The histogram and box plot help show the spread
and skew of automobile prices.

### 2. Sedan and hatchback body styles dominate

Sedans account for 96 records and hatchbacks account for 70 records.
Together, they represent the largest share of the automobiles in this
dataset. This indicates that these two body styles are strongly
represented in the sample.

### 3. Engine size has a strong positive relationship with price

The correlation between engine size and price is approximately
**0.874**, indicating a strong positive linear association. In this
dataset, automobiles with larger engines generally tend to have higher
prices.

### 4. Diesel automobiles have a higher average recorded price

The average price of diesel automobiles is 15,838.15, compared with
13,008.44 for gas automobiles. This is a descriptive comparison; it does
not establish that fuel type causes the price difference.

### 5. Horsepower is positively associated with price

The correlation between horsepower and price is approximately **0.811**.
This indicates that automobiles with higher horsepower generally tend to
have higher recorded prices in the dataset.

### Additional observations

-   Toyota is the most represented manufacturer, with 32 records.
-   City MPG and highway MPG have a strong positive correlation of
    approximately 0.971.
-   City MPG and highway MPG have negative correlations with price
    (approximately -0.685 and -0.696 respectively). This describes the
    dataset's observed relationship and does not prove causation.

## Anomaly and data-quality observation

The cleaned workbook records the same `curb_weight` value (**2548**) for
all 205 automobiles. Since this column has only one unique value, it has
no variation and cannot be used to compare vehicle weights or analyze
how weight relates to price.

This is a potential data-quality issue that should be checked against
the original source data. The EDA notebook reports the issue rather than
silently changing the values.

The IQR method is also used to flag potential price outliers. These
observations are diagnostic flags only; they are not automatically
deleted or capped.

## Run Task 2 in Google Colab

> The notebook expects an Excel workbook with a worksheet named
> `Cleaned Data` and the table headers on the third row, matching the
> cleaned workbook generated for this project.

## EDA output

The notebook can also export:

-   `automobile_eda_cleaned.csv` --- analysis-ready data used in the
    EDA.
-   `automobile_descriptive_statistics.csv` --- descriptive statistics
    for numerical variables.

------------------------------------------------------------------------

## Overall conclusion

The two tasks demonstrate a complete introductory data workflow, from
preparing a raw dataset to extracting useful information through
exploratory analysis.

Task 1 addresses data quality by handling missing values, checking
duplicates, preserving the original source, and generating cleaned
outputs with an audit report. Task 2 builds on the cleaned data by
calculating descriptive statistics, studying numerical and categorical
variables, creating visualizations, examining correlations, and
identifying potential anomalies.

The EDA reveals useful patterns in automobile prices, body styles,
engine size, horsepower, fuel type, and fuel efficiency. It also
identifies a constant curb-weight column that requires further
verification. Overall, the project demonstrates how data cleaning and
exploratory data analysis work together to make data more reliable,
understandable, and useful for decision-making.

## Data source

D. Dua and C. Graff, UCI Machine Learning Repository, **Automobile**
dataset (imports-85).

-   Dataset page: https://archive.ics.uci.edu/dataset/10/automobile
-   Original dataset file: `raw/imports-85.data`

## Important methodology notes

-   Imputed values in Task 1 are statistical estimates, not recovered
    original values.
-   No rows are removed for missing values.
-   IQR outlier flags are diagnostic only; potential outliers are not
    automatically deleted or capped.
-   Correlation indicates association, not causation.
-   The constant `curb_weight` column is reported as a data-quality
    concern and is not treated as meaningful evidence about vehicle
    weight.
-   The original raw file is retained unchanged so the cleaning process
    can be audited and repeated.

## GitHub repository

https://github.com/Teja10-sys/SWYNEX-Data-Cleaning-Preparation
