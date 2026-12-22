# Banking Transaction Intelligence

**A Data Engineering and Banking Transaction Monitoring Project**

## 1. Project Overview

Banking Transaction Intelligence is a data engineering project designed to process banking transaction data, maintain data quality, perform SQL-based investigations, identify potentially suspicious transactions, and present meaningful insights through a dashboard.

The project combines Python, Pandas, MySQL, and Power BI or Excel to demonstrate a complete data processing and analysis workflow.

## 2. Project Objectives

- Import and process multiple banking datasets.
- Explore datasets and identify data-quality issues.
- Detect duplicate records and missing references.
- Standardise transaction dates and times.
- Validate transaction amounts and transaction types.
- Classify transactions into valid, invalid, and incomplete records.
- Store structured banking data in a MySQL database.
- Perform SQL-based transaction analysis.
- Identify potentially suspicious transaction patterns.
- Classify detected activities based on risk levels.
- Build a dashboard to present banking transaction insights.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Transaction processing and validation |
| Pandas | Data manipulation and analysis |
| MySQL | Database management and SQL investigation |
| Power BI / Excel | Dashboard and data visualisation |
| Visual Studio Code | Development environment |
| Git and GitHub | Version control and project management |

## 4. Project Missions

### Mission 01 – Python Transaction Processing Pipeline

Processes the four banking datasets using Python and Pandas.

Key activities:
- Dataset import and exploration.
- Duplicate record identification.
- Missing and invalid reference analysis.
- Date and time standardisation.
- Transaction amount and type validation.
- Record classification.
- Data-quality and processing summary generation.

**Verified classification results:**

| Classification | Records | Percentage |
|---|---:|---:|
| Valid | 478 | 89.85% |
| Invalid | 45 | 8.46% |
| Incomplete | 9 | 1.69% |
| **Total** | **532** | **100%** |

Generated outputs:
- `transactions_standardised.csv`
- `transactions_classified.csv`
- `processing_summary.csv`
- `data_quality_report.csv`

### Mission 02 – MySQL Database Development

Creates a structured relational database for banking information.

Key activities:
- Database and table creation.
- Primary key and foreign key relationships.
- Loading processed datasets.
- Applying database constraints and indexes.
- Verifying records and relationships.

### Mission 03 – SQL-Based Transaction Investigation

Uses SQL queries to investigate banking transactions and identify useful business insights.

Analysis areas include:
- Transaction counts and trends.
- Total debit and credit amounts.
- Account and customer activity.
- Branch-wise transaction analysis.
- Failed transactions.
- High-value transactions.
- Daily and monthly transaction patterns.

### Mission 04 – Suspicious Activity Detection

Identifies potentially suspicious transaction patterns using predefined detection rules.

Detection areas include:
- High-value transactions.
- Multiple transactions within a short period.
- Excessive daily transaction activity.
- Transactions from distant locations within a short interval.
- Repeated failed transactions followed by successful transactions.
- Transactions involving inactive or blocked accounts.
- Unusually high debit activity compared with historical behaviour.

Detected transactions are assigned risk categories such as Low, Medium, and High.

**Note:** A suspicious activity alert indicates a transaction requiring further investigation; it does not establish that fraud has occurred.

### Mission 05 – Banking Transaction Dashboard

Presents important banking transaction information through Power BI or Excel.

Planned dashboard insights include:
- Total transactions.
- Debit and credit summaries.
- Daily and monthly transaction trends.
- Top 10 active accounts.
- Transaction mode analysis.
- Failed transaction monitoring.
- Suspicious transaction counts.
- Risk category distribution.
- Branch-wise activity.

## 5. Dataset Information

The project uses four input CSV datasets.

| Dataset | Records | Description |
|---|---:|---|
| Customer Master | 50 | Customer details |
| Account Master | 65 | Banking account information |
| Transaction Logs | 532 | Banking transaction records |
| Branch Master | 10 | Branch information |
| **Total** | **657** | **Four datasets** |

The original datasets are stored in the `data/raw/` directory. Processed datasets are stored in `data/cleaned/`.

## 6. Project Structure

```text
Banking-Transaction-Intelligence/
│
├── data/
│   ├── raw/
│   └── cleaned/
│
├── mission_01_python_etl/
│   ├── 01_data_import.py
│   ├── 02_data_exploration.py
│   ├── 03_data_cleaning.py
│   ├── 04_data_validation.py
│   ├── 05_data_classification.py
│   ├── 06_processing_summary.py
│   └── 07_transaction_validation.py
│
├── mission_02_mysql_database/
│
├── mission_03_sql_investigation/
│
├── mission_04_suspicious_detection/
│
├── mission_05_dashboard/
│
├── reports/
│   ├── data_quality_report.csv
│   ├── processing_summary.csv
│   └── suspicious_activity_report.csv
│
├── screenshots/
│   ├── mission_01/
│   ├── mission_02/
│   ├── mission_03/
│   ├── mission_04/
│   └── mission_05/
│
├── documentation/
│   ├── project_overview.md
│   ├── data_dictionary.md
│   └── execution_guide.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## 7. Installation and Setup

### Prerequisites

- Python 3
- Visual Studio Code
- MySQL Server and MySQL Workbench
- Power BI or Microsoft Excel

### Install Python Dependency

Open the terminal in the project directory and execute:

```bash
python -m pip install pandas
```

### Run Mission 01

Execute the Python scripts in the following order:

```bash
python mission_01_python_etl/01_data_import.py
python mission_01_python_etl/02_data_exploration.py
python mission_01_python_etl/03_data_cleaning.py
python mission_01_python_etl/04_data_validation.py
python mission_01_python_etl/07_transaction_validation.py
python mission_01_python_etl/05_data_classification.py
python mission_01_python_etl/06_processing_summary.py
```

Refer to `documentation/execution_guide.md` for execution instructions and the remaining mission workflows.

## 8. Project Outputs

The project is designed to produce:

- Standardised and classified transaction datasets.
- Data-quality and processing reports.
- A structured MySQL banking database.
- SQL investigation queries and results.
- Suspicious activity detection reports.
- Risk classification results.
- A banking transaction monitoring dashboard.
- Execution screenshots and project documentation.

## 9. Documentation

Additional project documentation is available in the `documentation/` directory:

- **project_overview.md** – Project background, objectives, and mission details.
- **data_dictionary.md** – Dataset descriptions, columns, and relationships.
- **execution_guide.md** – Project setup and execution instructions.

## 10. Conclusion

Banking Transaction Intelligence demonstrates how data engineering and analytical techniques can be applied to banking transaction data.

By combining Python-based processing, relational database management, SQL investigation, suspicious activity detection, and dashboard visualisation, the project provides an integrated workflow for banking data analysis and transaction monitoring.

---

**Project:** Banking Transaction Intelligence  
**Domain:** Banking and Data Engineering  
**Development Environment:** Visual Studio Code  
**Technologies:** Python, Pandas, MySQL, Power BI / Excel