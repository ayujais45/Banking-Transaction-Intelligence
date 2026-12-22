# Data Dictionary – Banking Transaction Intelligence

## 1. Introduction

This document describes the four datasets used in the Banking Transaction Intelligence project. These datasets contain customer, account, transaction and branch information.

The data dictionary explains the columns, their descriptions and their expected data types.

## 2. Customer Master Dataset

**File:** `customer_master.csv`

**Description:** Contains customer information and registration details.

| Column Name | Description | Data Type |
|---|---|---|
| customer_id | Unique customer ID | String |
| customer_name | Customer name | String |
| email | Customer email address | String |
| phone_number | Customer contact number | String |
| city | Customer city | String |
| state | Customer state | String |
| registration_date | Customer registration date | Date |

**Total Records:** 50

## 3. Account Master Dataset

**File:** `account_master.csv`

**Description:** Contains bank account details associated with customers.

| Column Name | Description | Data Type |
|---|---|---|
| account_id | Unique account ID | String |
| customer_id | Reference to the customer | String |
| account_type | Type of account (Savings / Current) | String |
| branch_name | Name of the bank branch | String |
| account_open_date | Account opening date | Date |
| account_status | Account status (Active / Inactive / Blocked) | String |
| available_balance | Available account balance | Decimal |

**Total Records:** 65

## 4. Transaction Logs Dataset

**File:** `transaction_logs.csv`

**Description:** Contains banking transaction details used for transaction processing and suspicious activity analysis.

| Column Name | Description | Data Type |
|---|---|---|
| transaction_id | Unique transaction ID | String |
| account_id | Reference to the bank account | String |
| transaction_date | Date of the transaction | Date |
| transaction_time | Time of the transaction | Time |
| transaction_type | Transaction type (Credit / Debit) | String |
| transaction_amount | Amount involved in the transaction | Decimal |
| transaction_mode | Payment mode (UPI / ATM / NEFT / IMPS / Card) | String |
| merchant_name | Name of the merchant | String |
| transaction_location | Location where the transaction occurred | String |
| transaction_status | Transaction status (Success / Failed / Pending) | String |

**Total Records:** 532

## 5. Branch Master Dataset

**File:** `branch_master.csv`

**Description:** Contains bank branch information and branch manager details.

| Column Name | Description | Data Type |
|---|---|---|
| branch_id | Unique branch ID | String |
| branch_name | Bank branch name | String |
| city | Branch city | String |
| state | Branch state | String |
| branch_manager | Name of the branch manager | String |

**Total Records:** 10

## 6. Dataset Relationships

The datasets are connected through the following references:

- `customer_id` connects Customer Master with Account Master.
- `account_id` connects Account Master with Transaction Logs.
- `branch_name` associates Account Master with Branch Master.

## 7. Data Quality Considerations

During initial data exploration, the following issues were identified:

- Missing customer email information.
- Missing customer references in account records.
- Missing or invalid account references in transaction records.
- Duplicate transaction records.
- Inconsistent transaction date and time formats.
- Zero or negative transaction amounts.

These issues were examined during Mission 01 using Python and Pandas.

## 8. Conclusion

The four datasets provide the foundation for the Banking Transaction Intelligence system. The data dictionary helps maintain a common understanding of the dataset structure across the project team and supports data processing, database design, transaction investigation and reporting.