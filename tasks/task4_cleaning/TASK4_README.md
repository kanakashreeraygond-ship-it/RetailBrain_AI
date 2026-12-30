# RetailBrain AI — Task 4: Evidence-based cleaning

## Files
- `cleaned_sales.csv`: validated working transactions, with source row IDs preserved.
- `quarantined_records.csv`: rows excluded from working sales pending evidence, plus duplicate retry rows.
- `cleaning_decision_log.csv`: one decision for every original source row.
- `task4_cleaning_summary.csv`: row counts and retained working totals.

## Rules applied
1. The original `sales_raw.csv` was not edited.
2. Exact matching retry-batch copies were excluded while their original-batch row was retained.
3. TX0009 was not automatically deduplicated: ROW0009 and DUPROW001 share a transaction ID but have conflicting quantities (250 vs 2), so both were quarantined.
4. Missing/invalid transaction IDs, dates, store/product references, nonpositive quantities/prices, extreme price/quantity values, and invalid discounts were quarantined rather than guessed.
5. Missing or malformed customer IDs and missing/unmapped channels did not cause an otherwise valid sale to be discarded. The cleaned attribution fields are blank and the reason is logged.
6. A parseable date in a different format was normalised to ISO format.
7. Genuine similar purchases were retained as separate transactions when their transaction IDs and customer IDs differ.
8. The labelled college event bulk order was retained as a genuine sale; it should be analysed separately from routine demand.
9. Online orders marked CANCELLED or REFUNDED were not counted as completed sales; they were set aside pending payment/refund/fulfilment evidence.

## Important limitation
The files supplied do not include POS receipts, payment settlement logs, refund confirmations, or manager approvals. Therefore, uncertain records remain quarantined. No missing value was fabricated and no uncertain transaction was silently corrected.

## Reproducibility
The decision log contains exactly one outcome for each source row in `sales_raw.csv`. The source row IDs allow each cleaned or quarantined record to be traced back to the original file.
