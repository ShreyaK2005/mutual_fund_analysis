# Day 1 Notes - Dataset Exploration

## Summary

- Successfully loaded all 10 CSV datasets.
- All datasets loaded without errors.
- No corrupted or unreadable CSV files found.
- Most categorical columns are currently stored as strings.
- Date columns are stored as strings and should be converted to datetime during preprocessing.

---

## 01_fund_master

- Shape: (40, 15)
- No missing columns observed from initial inspection.
- `launch_date` is stored as string.
- Contains AMFI scheme codes and master information for each mutual fund.

---

## 02_nav_history

- Shape: (46,000, 3)
- Largest dataset.
- `date` is stored as string.
- `nav` is correctly stored as float.
- Contains historical NAV values for each AMFI scheme.

---

## 03_aum_by_fund_house

- Shape: (90, 5)
- `date` is stored as string.
- AUM values appear numeric and properly formatted.

---

## 04_monthly_sip_inflows

- Shape: (48, 6)
- `month` is stored as string.
- `yoy_growth_pct` contains missing (NaN) values in the earliest records, which is expected because Year-over-Year growth cannot be calculated without data from the previous year.

---

## 05_category_inflows

- Shape: (144, 3)
- `month` is stored as string.
- Category names appear consistent.
- Net inflows are stored as float values.

---

## 06_industry_folio_count

- Shape: (21, 6)
- `month` is stored as string.
- Folio counts are numeric and appear consistent.

---

## 07_scheme_performance

- Shape: (40, 19)
- Performance metrics are stored as numeric values.
- Risk grades are available for each scheme.
- No obvious datatype issues observed.

---

## 08_investor_transactions

- Shape: (32,778, 13)
- `transaction_date` is stored as string.
- Transaction amounts are numeric.
- Investor demographic information is available.

---

## 09_portfolio_holdings

- Shape: (322, 8)
- `portfolio_date` is stored as string.
- Portfolio weights and prices are numeric.
- Contains stock-level holdings for each mutual fund.

---

## 10_benchmark_indices

- Shape: (8,050, 3)
- `date` is stored as string.
- Benchmark closing values are numeric.
- Suitable for comparison against mutual fund performance.

---

# Initial Data Quality Observations

- All datasets loaded successfully.
- No file reading errors encountered.
- Several date columns should be converted from string to datetime.
- Numeric columns appear to have appropriate data types.
- Initial inspection did not reveal corrupted records.
- Missing values observed only in `yoy_growth_pct`, which appear to be expected.
- Duplicate records and missing values will be checked in later preprocessing stages.