# Execution Guide – Banking Transaction Intelligence

## 1. Project Overview

This guide explains how to set up and execute the Banking Transaction Intelligence project.

The project uses Python, Pandas, MySQL and Power BI or Excel to process banking transactions, investigate unusual activities and generate reports.

## 2. Prerequisites

Install or configure the following:

- Python 3
- Visual Studio Code
- MySQL Server
- MySQL Workbench
- Power BI or Microsoft Excel
- Required Python libraries

## 3. Project Setup

1. Open the project folder in Visual Studio Code.
2. Open the VS Code terminal.
3. Navigate to the project root directory.
4. Ensure that all four input CSV files are available inside `data/raw/`.

The raw datasets are:

- `customer_master.csv`
- `account_master.csv`
- `transaction_logs.csv`
- `branch_master.csv`

## 4. Python Environment Setup

Run the following command to install Pandas:

```powershell
python -m pip install pandas
```

## 5. Mission 01 – Python Transaction Processing Pipeline

Execute the following commands from the project root directory in the specified order.

### Step 1: Import datasets

```powershell
python mission_01_python_etl/01_data_import.py
```

### Step 2: Explore datasets

```powershell
python mission_01_python_etl/02_data_exploration.py
```

### Step 3: Identify duplicate records

```powershell
python mission_01_python_etl/03_data_cleaning.py
```

### Step 4: Validate missing references and standardise dates and times

```powershell
python mission_01_python_etl/04_data_validation.py
```

### Step 5: Validate transaction amounts and types

```powershell
python mission_01_python_etl/07_transaction_validation.py
```

### Step 6: Classify transaction records

```powershell
python mission_01_python_etl/05_data_classification.py
```

### Step 7: Generate processing summary

```powershell
python mission_01_python_etl/06_processing_summary.py
```

## 6. Mission 01 Output Files

After successful execution, verify the following files.

**Cleaned datasets:**

- `data/cleaned/transactions_standardised.csv`
- `data/cleaned/transactions_classified.csv`

**Generated reports:**

- `reports/processing_summary.csv`
- `reports/data_quality_report.csv`

## 7. Mission 01 Expected Results

The transaction classification produced the following results:

| Category | Records |
|---|---:|
| Valid | 478 |
| Invalid | 45 |
| Incomplete | 9 |
| Total | 532 |

The processing pipeline also generates data-quality information about duplicate records, missing references, transaction amounts, types, dates and times.

## 8. Remaining Missions

The following execution instructions will be added after the respective team members complete and verify their work:

- Mission 02 – MySQL database creation and data loading.
- Mission 03 – SQL transaction investigation.
- Mission 04 – Suspicious activity detection and risk classification.
- Mission 05 – Banking monitoring dashboard.

## 9. Final Verification

Before the project demonstration:

- Verify that all Python scripts execute successfully.
- Confirm that cleaned datasets and reports are generated.
- Verify MySQL table creation and data loading.
- Execute the SQL investigation queries.
- Verify suspicious activity detection results.
- Open and test the final dashboard.
- Keep screenshots of the important execution steps.

## 10. Conclusion

This guide provides the execution procedure for the Python transaction processing pipeline. The remaining mission instructions will be incorporated to document the complete Banking Transaction Intelligence workflow.