# RetailBrain AI – L0 synthetic dataset

All data is fictional and invented for learning/project demonstration.

## Business
FreshLoaf Bakery has two stores: S001 College Corner and S002 Family Fresh.
Products: B001 White Bread (₹40), B002 Whole-Wheat Bread (₹50), B003 Multigrain Bread (₹60).
Channels: COUNTER and ONLINE. Period: 7–20 December 2026.

## Files
- stores.csv: store master
- products.csv: product master
- sales_raw.csv: 308 raw rows (300 base transaction rows plus 8 duplicate uploads)
- daily_reports.csv: received reports; one expected report is intentionally missing
- online_orders.csv: online order extract for cross-checking
- discounts.csv: discount campaign definitions
- data_quality_issue_register.csv: planted issue examples and investigation notes
- data_dictionary.csv: field definitions and rules
- RetailBrain_L0_FreshLoaf_Dataset.xlsx: workbook with all tables and assumptions

## Planted situations
8 duplicate uploads; two genuine similar purchases (ROW0071 and ROW0072); 100-loaf college event order;
discounts; confirmed zero sales (S001, 2026-12-10); missing report (S002, 2026-12-18);
missing values, invalid keys/dates/categories, negative values, zero quantity, malformed IDs and outliers.

## Reporting
There are 14 days × 2 stores = 28 expected daily reports. One report (S002, 2026-12-18) is missing.
Absence of a report means unknown sales, not zero sales.

## Cleaning
Keep sales_raw.csv unchanged. Create a separate cleaned copy, log decisions and quarantine rows that
cannot be corrected from evidence. Do not delete similar-looking purchases solely because product,
date and quantity match. Daily report figures are illustrative and must be reconciled, not forced to match.
