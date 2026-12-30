# Task 5 — Final sales summary and verification (reconciled version)

## Store and period
College Corner (S001), 7–20 December 2026.

## Two-week comparison
- Week 1 known retained-ledger net-sales subtotal: ₹12,040.00
- Week 2 known retained-ledger net-sales subtotal: ₹9,245.00
- Change: ₹-2,795.00 (-23.21%)
- Two-week known subtotal: ₹21,285.00

The change is a decrease in the known retained-ledger subtotal. It is not a definitive change in actual store sales.

## Independent check
The weekly figures were independently recalculated from the original `sales_raw.csv`, restricted to source_row_id values whose Task 4 decision log says KEEP. Formula:
`quantity × (unit_price_inr − discount_inr_per_unit)`.
The recalculated amounts match the cleaned working dataset exactly.

## Daily report evidence
The daily reports state that they are illustrative manager summaries requiring reconciliation against the transaction ledger. All 14 selected daily reports for S001 differ from the retained transaction ledger in at least one measure (transaction count, units or revenue). Therefore, these reports are not treated as reconciled actuals.

### 10 December conflict
The daily report states the store was closed and reports zero transactions, zero units and ₹0 revenue. The retained transaction ledger has 13 transactions, 36 units and ₹1,630 net sales on that date. The raw source also contains a row with a missing transaction ID that was quarantined. This conflict cannot be resolved from the supplied files. Required evidence: POS close/Z report, timestamped receipts, payment settlement, and manager closure confirmation.

### 16 December revision
Two reports exist for 16 December. The revised report is selected for comparison; the original and revised reports are not added together. Approval history is still needed to confirm the revision.

## Preliminary vs final
The preliminary College Corner revenue was ₹26,385. The Task 5 two-week known retained subtotal is ₹21,285.00. The difference is ₹5,100.00. This difference reflects excluded duplicate retry uploads and records set aside during cleaning. It is not proof that the retained subtotal is complete.

## Final conclusion
The arithmetic of the retained transaction ledger is independently verified. However, the daily reports do not reconcile and some transactions remain unresolved. Report the week-over-week decrease only as a change in the known retained subtotal. Do not describe it as a confirmed decrease in actual store sales until supporting evidence resolves the exceptions.
