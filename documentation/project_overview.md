### Mission 01 – Q6: Dataset Import

Four banking datasets were successfully imported using Python and Pandas.

**Datasets imported:**
- Customers: 50 records, 7 columns
- Accounts: 65 records, 7 columns
- Transactions: 532 records, 10 columns
- Branches: 10 records, 5 columns

A total of 657 records were imported successfully from the four CSV files.

**Outcome:** All four datasets were loaded successfully for further processing and analysis.

### Mission 01 – Q7: Data Exploration

The structure and quality of all four banking datasets were explored using Python and Pandas.

The exploration included:
- Checking the number of rows and columns.
- Identifying column names and data types.
- Displaying the first five records.
- Checking missing values.
- Identifying duplicate records.

Missing values were identified in the Customers, Accounts, and Transactions datasets.

**Outcome:** Completed the initial data exploration and identified data-quality issues for further validation.

### Mission 01 – Q8: Duplicate Record Analysis

Duplicate records were identified across all four banking datasets using Pandas.

**Analysis results:**
- Customers: 0 duplicates
- Accounts: 0 duplicates
- Transactions: 20 duplicates
- Branches: 0 duplicates

A total of 20 duplicate transaction records were identified.

The original raw datasets were preserved without deleting the duplicate records.

**Outcome:** Successfully identified duplicate records for further data-quality processing.

### Mission 01 – Q9: Missing Reference Analysis

Reference validation was performed to identify missing or invalid relationships between banking datasets.

**Validation results:**
- Total transactions checked: 532
- Missing or invalid transaction account references: 16
- Total accounts checked: 65
- Missing or invalid account customer references: 2

Transaction account references were checked against the Account Master dataset, and account customer references were checked against the Customer Master dataset.

**Outcome:** Identified missing and invalid references to support reliable data processing and validation.


### Mission 01 – Q10: Transaction Date and Time Standardisation

The transaction dataset contained multiple date and time formats.

Python was used to standardise:
- Transaction dates into YYYY-MM-DD format.
- Transaction times into HH:MM:SS (24-hour) format.

Initial conversion checks identified 42 invalid date values and 12 invalid time values due to inconsistent formats. After applying format-specific conversion rules, all 532 records were successfully standardised.

Final result:
- Invalid dates: 0
- Invalid times: 0

The standardised dataset was saved as `transactions_standardised.csv` in the cleaned data folder. Ambiguous numeric dates were interpreted using a day-first convention.


### Mission 01 – Q11: Transaction Amount and Type Validation

Transaction amounts and transaction types were validated using Python and Pandas.

Findings:
- Total transactions checked: 532
- Missing or non-numeric amounts: 0
- Zero or negative amounts: 19
- Invalid transaction types: 0

One transaction contained a zero amount, while 18 contained negative amounts. All transaction types were valid (Credit or Debit).

The zero and negative amounts were flagged for further investigation. Original raw data was preserved.


### Mission 01 – Q12: Transaction Record Classification

The 532 transaction records were classified into three categories using Python and Pandas.

Classification results:
- Valid records: 478 (89.85%)
- Invalid records: 45 (8.46%)
- Incomplete records: 9 (1.69%)

Valid records passed the defined quality checks. Invalid records contained issues such as duplicate entries, non-positive transaction amounts, or invalid account references. Incomplete records contained missing required information.

The classified dataset was saved as `transactions_classified.csv` in the cleaned data folder.


### Mission 01 – Q13: Data Processing Summary

The Python transaction processing pipeline successfully processed 532 banking transaction records.

**Record classification:**
- Valid: 478 (89.85%)
- Invalid: 45 (8.46%)
- Incomplete: 9 (1.69%)

A data-quality report was generated to document duplicate records, missing references, invalid transaction amounts, transaction types, dates, and times.

The following reports were generated:
- `reports/processing_summary.csv`
- `reports/data_quality_report.csv`

**Outcome:** Mission 01 completed successfully using Python and Pandas.