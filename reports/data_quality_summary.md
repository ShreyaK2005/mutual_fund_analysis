# Data Quality Summary

## Day 1 – Data Ingestion and Validation

### Datasets Loaded
- Successfully loaded all 10 provided CSV datasets using Pandas.
- Dataset structure, data types, and sample records were inspected using `.shape`, `.dtypes`, and `.head()`.

---

## Fund Master Exploration

### Unique Fund Houses
- SBI Mutual Fund
- HDFC Mutual Fund
- ICICI Prudential MF
- Nippon India MF
- Kotak Mahindra MF
- Axis Mutual Fund
- Aditya Birla Sun Life MF
- UTI Mutual Fund
- Mirae Asset MF
- DSP Mutual Fund

### Categories
- Equity
- Debt

### Sub-Categories
- Large Cap
- Small Cap
- Gilt
- Mid Cap
- Short Duration
- Value
- Liquid
- Index/ETF
- Flexi Cap
- Index
- Large & Mid Cap
- ELSS

### Risk Categories
- Low
- Moderate
- Moderately High
- High
- Very High

---

## AMFI Scheme Code Validation

The fund master dataset uses the column **`amfi_code`** as the unique identifier for each mutual fund scheme.

The following metadata fields are available:

- amfi_code
- fund_house
- scheme_name
- category
- sub_category
- plan
- launch_date
- benchmark
- expense_ratio_pct
- exit_load_pct
- min_sip_amount
- min_lumpsum_amount
- fund_manager
- risk_category
- sebi_category_code

---

## Live NAV Data

Successfully fetched live NAV data from the MFAPI endpoint.

Additional NAV history was downloaded and stored for the following schemes:

- HDFC Top 100 Direct
- SBI Bluechip
- ICICI Prudential Bluechip
- Nippon India Large Cap
- Axis Bluechip
- Kotak Bluechip

All API responses were successfully parsed and saved as CSV files.

---

## Observations

- All API requests completed successfully.
- The expected JSON structure (`meta`, `data`, and `status`) was received.
- The fund master dataset contains standardized categorical values for fund houses, categories, sub-categories, and risk categories.
- No parsing errors or API failures were encountered during data ingestion.

---

## Pending Validation

The validation step comparing **`amfi_code`** values between `fund_master.csv` and `nav_history.csv` has not yet been completed. This check will confirm whether every scheme listed in the fund master dataset has corresponding NAV history records.