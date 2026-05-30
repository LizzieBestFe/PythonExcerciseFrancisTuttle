# Customer Orders Data Cleaning and Merging Pipeline

A Python-based data engineering script that inspects, cleans, and merges messy sales data across three source datasets. It fixes formatting issues, handles missing entries, converts data types, and generates calculated business metrics.

## Table of Contents
- [Project Overview](#project-overview)
- [Source Datasets](#source-datasets)
- [Data Cleaning Decisions](#data-cleaning-decisions)
- [Installation & Setup](#installation--setup)
- [How to Run](#how-to-run)
- [Calculated Fields](#calculated-fields)

## Project Overview
This script acts as a mini ETL (Extract, Transform, Load) pipeline. It reads raw customer, product, and transaction data, cleans structural anomalies, performs an inner-join operation, and calculates total gross sales.

## Source Datasets
The project processes three distinct data entities:


| File Name | Initial Size | Primary Key | Critical Issues Fixed |
| :--- | :--- | :--- | :--- |
| `customers.csv` | 10 rows × 6 cols | `CustomerID` | Whitespace in names, inconsistent status casing. |
| `products.csv` | 8 rows × 4 cols | `ProductID` | String-formatted prices containing `$` and `,`. |
| `orders.csv` | 25 rows × 8 cols | `OrderID` | Mixed date formats, missing quantities, currency strings. |

## Data Cleaning Decisions

### 1. Integrity Preservation
- Work is strictly performed on data frame copies (`customers_modified`, `products_modified`, `orders_modified`) to prevent permanent destruction of raw source files.

### 2. Applied Transformations
- **String Standardization**: Stripped spaces from customer names. Enforced proper capitalized casing (`Active`/`Inactive`) on account statuses.
- **Type Conversion**: Regex patterns removed `$` and `,` characters from `ListPrice` and `UnitPrice` before casting to float fields.
- **Percentage Parsing**: Converted string percentages (e.g., `5%`) into mathematical float decimals (`0.05`).
- **Date Standardization**: Standardized mixed-format dates using robust pandas parsing. Missing significant transaction dates were imputed manually.
- **Anomalous Data Imputation**: Dropped uncompleted canceled rows. Found a missing `Quantity` anomaly and imputed the correct historical value of `20.0`.
- **Relational Filtering**: Dropped orders containing orphaned `ProductID` records that do not exist in the master product catalog.

## Installation & Setup

### Prerequisites
Ensure Python 3.8+ is installed on your local system.

### Dependencies
Install the required data science packages using pip:
```bash
pip install pandas matplotlib numpy
```

## How to Run
1. Place `customers.csv`, `products.csv`, and `orders.csv` in the exact same root directory as your Python script.
2. Execute the script from your terminal terminal:
```bash
python student_starter.py
```

## Calculated Fields
After executing the multi-table merge, the script generates the following key business column:

*   **GrossSales**: Evaluated dynamically for every valid transaction using the formula:
    $$\text{GrossSales} = \text{Quantity} \times \text{UnitPrice}$$

Project Link: [https://github.com](https://github.com/LizzieBestFe/PythonExcerciseFrancisTuttle) 