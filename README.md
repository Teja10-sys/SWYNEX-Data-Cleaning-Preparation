# SWYNEX --- Automobile Data Cleaning, EDA & Interactive Dashboard

**Tasks 1, 2 & 3 \| Dataset: UCI Automobile (imports-85) \| Tools: Python, pandas, Excel, Google Colab, interactive dashboard**

------------------------------------------------------------------------

## Project overview

This repository documents a three-stage data analysis workflow using
the UCI Automobile (imports-85) dataset. It progresses from preparing reliable data, to exploring patterns statistically, and finally presenting the results in an interactive automobile analytics dashboard:

-   **Task 1 -- Data Cleaning & Preparation:** Clean the original
    dataset, check data quality, preserve the raw source, and generate
    analysis-ready CSV and Excel outputs.
-   **Task 2 -- Exploratory Data Analysis (EDA):** Use the cleaned
    dataset to calculate descriptive statistics, explore relationships
    between automobile features, create visualizations, and identify
    useful trends, patterns, and anomalies.
-   **Task 3 -- Interactive Dashboard Development:** Present automobile
    inventory, pricing, performance, fuel-economy, drivetrain, and risk
    information through a multi-view interactive dashboard.

The workflow is designed to be reproducible. Task 1 uses `clean_data.py`
to regenerate the cleaned files and audit report. Task 2 is provided as
a Google Colab-compatible Jupyter notebook. Task 3 uses the cleaned
automobile data as the basis for an interactive dashboard with Overview,
Dynamics & Risk, and Vehicle Ledger views.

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

> File names in the repository should match the names used in the
> commands and notebook. The EDA notebook reads the `Cleaned Data`
> worksheet from the cleaned Excel workbook.

------------------------------------------------------------------------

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

1.  Open [Google Colab](https://colab.research.google.com/).
2.  Select **File → Upload notebook**.
3.  Upload `Automobile_EDA_Google_Colab.ipynb`.
4.  Select **Runtime → Run all**.
5.  When prompted, upload `cleaned_automobile.xlsx` (or select the
    cleaned workbook with the corresponding filename used in your
    notebook).
6.  Run all cells to view the statistical summaries, charts,
    correlations, outlier checks, and conclusions.
7.  Save the notebook to Google Drive or download the executed notebook
    to preserve the results.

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

# Task 3 --- Interactive Automobile Dashboard Development

## Objective

To transform the cleaned UCI Automobile dataset and the analysis findings
from the earlier tasks into an interactive dashboard. The dashboard,
named **AutoLedger**, brings together vehicle inventory, manufacturer
comparisons, pricing, performance, fuel economy, drivetrain information,
and risk-related analysis in a navigable interface.

The dashboard is organized into three main views:

- **Overview** --- a high-level summary of the automobile inventory and
  manufacturer, body-style, price, and horsepower comparisons.
- **Dynamics & Risk** --- relationships between vehicle performance and
  price, drivetrain economics, fuel economy, and the displayed risk
  profile.
- **Vehicle Ledger** --- a searchable, filterable, and sortable vehicle
  record table for inspecting individual automobiles.

## Dashboard views and components

### 1. Overview

The Overview page provides a consolidated snapshot of the 205-vehicle
dataset.

**Headline KPI cards**

- **Total Vehicles:** 205
- **Average Price:** $13,285
- **Average Horsepower:** 104.2 hp
- **Average Highway MPG:** 30.8 mpg

The page also displays the number of makes and diesel vehicles, along
with the total recorded vehicle value.

**Visual analysis**

- **Average Price by Manufacturer:** compares average vehicle prices
  across manufacturers. A metric selector allows the chart to switch
  between Price, HP, and MPG.
- **Manufacturer Fleet Presence:** compares the number of vehicles
  represented by each manufacturer. The displayed control changes the
  number of manufacturers shown.
- **Body Style Distribution:** presents the proportion of Sedan,
  Hatchback, Wagon, Hardtop, and Convertible vehicles.
- **Top 5 Average Horsepower by Make:** ranks manufacturers by average
  horsepower, with a selector for HP, MSRP, and MPG.
- **Top 5 Highest Priced Vehicles:** highlights individual high-priced
  vehicles, with a selector for MSRP, Power, and Economy.

**Interactive controls**

The Overview page includes a horsepower range control, body-style and
manufacturer dropdown filters, a reset control, and chart metric
selectors. These controls support focused exploration of the inventory.

### 2. Dynamics & Risk

The Dynamics & Risk page focuses on the relationship between vehicle
performance, price, drivetrain economics, fuel economy, and the
dashboard's risk-related measure.

**Headline comparison cards**

- **Highest MSRP:** Mercedes-Benz Hardtop — $45,400.
- **Peak horsepower:** Porsche Hatchback — 288 hp.
- **Top fuel economy:** Honda Hatchback — 54 highway mpg.
- **Best HP per dollar:** Toyota Hardtop — 13.7 hp per $1,000.

**Performance & value correlation**

The main scatter plot compares horsepower with MSRP Price. Its displayed
statistics are **r = 0.81** and **R² = 0.66**, indicating a strong
positive relationship in the vehicles shown. Points are separated by
aspiration: Standard (168 vehicles) and Turbocharged (37 vehicles).
The page provides X-axis and Y-axis selectors, aspiration and fuel-type
controls, a linear trend line, and point inspection for vehicle details.

**Drivetrain economics**

This visual compares average MSRP and highway MPG across the displayed
drivetrain categories (FWD, RWD, and 4WD). A control switches the
comparison grouping between drivetrain and fuel type. The chart supports
a side-by-side view of price and highway fuel economy.

**Actuarial risk profile**

The risk visual compares the displayed symboling ratings, from -2
through +3, with vehicle count and average normalized losses. It uses
bars for vehicle count and a line for average normalized losses, allowing
the two measures to be examined together. This section describes the
dashboard's displayed risk analysis; it should not be interpreted as an
insurance or actuarial prediction beyond the measures represented in the
dataset and dashboard.

### 3. Vehicle Ledger

The Vehicle Ledger page provides a tabular view of the vehicle records.

**Search and filtering**

- Search by make, body style, engine, fuel, or vehicle ID.
- Filter records by fuel type.
- Filter records by aspiration.
- Filter records by drivetrain.

**Table exploration**

- Sort the displayed records by clicking column headers.
- Change the number of rows displayed.
- Select a row to inspect the vehicle's full specifications.

The table displays fields including vehicle ID, manufacturer, body
style, horsepower, engine size, city MPG, highway MPG, risk/symboling
rating, MSRP, and powertrain details.

## Dashboard workflow

1. Start with the cleaned automobile dataset generated in Task 1.
2. Use the dataset and findings explored in the Task 2 EDA as the
   analytical foundation for dashboard metrics and comparisons.
3. Organize the dashboard into Overview, Dynamics & Risk, and Vehicle
   Ledger views.
4. Present summary KPIs for vehicle count, average price, average
   horsepower, and average highway fuel economy.
5. Add manufacturer, body-style, horsepower, pricing, and performance
   comparisons to the Overview page.
6. Add the horsepower-versus-price scatter plot, drivetrain economics,
   and actuarial risk profile to the Dynamics & Risk page.
7. Add search, filters, sorting, row-count selection, and record
   inspection to the Vehicle Ledger page.
8. Use the dashboard controls to explore subsets of vehicles and compare
   the measures displayed in each visual.

## Key dashboard observations

The following observations are taken from the values visible in the
dashboard screenshots:

1. **Inventory size:** The dashboard summarizes 205 vehicles across
   22 makes.
2. **Average vehicle measures:** The displayed average price is
   approximately $13,285, average horsepower is 104.2 hp, and average
   highway fuel economy is 30.8 mpg.
3. **Body-style mix:** Sedans form the largest displayed body-style
   group (46.8%), followed by Hatchbacks (34.1%) and Wagons (12.2%).
   Hardtops (3.9%) and Convertibles (2.9%) make up smaller shares.
4. **Manufacturer presence:** Toyota has the highest displayed fleet
   count, with 32 vehicles.
5. **Price and horsepower relationship:** The Dynamics & Risk page
   displays a positive horsepower-to-MSRP correlation of 0.81, with
   R² = 0.66.
6. **Notable vehicle records:** The highest displayed MSRP is $45,400
   for a Mercedes-Benz Hardtop, while the highest displayed horsepower
   is 288 hp for a Porsche Hatchback.
7. **Fuel economy highlight:** The dashboard identifies a Honda
   Hatchback at 54 highway mpg as the top fuel-economy vehicle.

These are descriptive observations from the dashboard display. They do
not establish causal relationships or imply performance outside the
dataset.

## Interactive features

- Three-section navigation between Overview, Dynamics & Risk, and
  Vehicle Ledger.
- Range, dropdown, and metric-selector controls for focused analysis.
- Interactive chart comparisons and category switching.
- Scatter-plot point inspection for vehicle specifications.
- Searchable and filterable vehicle ledger.
- Column sorting and configurable row display.
- Row selection for detailed vehicle inspection.

## Dashboard implementation note

The screenshots document the dashboard's visible layout, visuals, labels,
and interactions. The specific dashboard framework, programming
language, and deployment method are not identified in this README, so
they are intentionally not attributed to a particular technology.
Update this section with the exact implementation stack if those details
are to be documented.

---

# Overall conclusion

The three tasks demonstrate an end-to-end automobile data workflow, from
preparing a raw dataset and exploring it statistically to presenting
useful information through an interactive dashboard.

Task 1 addresses data quality by handling missing values, checking
duplicates, preserving the original source, and generating cleaned
outputs with an audit report. Task 2 builds on the cleaned data by
calculating descriptive statistics, studying numerical and categorical
variables, creating visualizations, examining correlations, and
identifying potential anomalies. Task 3 presents the dataset through
AutoLedger, combining an inventory overview, performance and risk
analysis, and a searchable vehicle ledger.

The EDA reveals useful patterns in automobile prices, body styles,
engine size, horsepower, fuel type, and fuel efficiency. It also
identifies a constant curb-weight column that requires further
verification. The dashboard makes selected inventory and analytical
measures easier to explore through interactive visuals, filters, and
vehicle-level records. Overall, the project demonstrates how data
cleaning, exploratory analysis, and dashboard development can work
together to make data more reliable, understandable, and useful for
decision-making.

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
