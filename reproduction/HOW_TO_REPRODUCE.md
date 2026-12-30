# Reproduce the RetailBrain AI L0 results

## Requirements
- Python 3.10 or later
- pandas
- numpy

## Run
From the extracted `RetailBrain_L0_Task7_Submission` folder:

```bash
python -m pip install -r reproduction/requirements.txt
python reproduction/reproduce_results.py
```

The script checks:
1. The original sales file has 308 rows.
2. Every original `source_row_id` appears exactly once in the Task 4 decision log.
3. Retained and quarantined/excluded records account for all 308 source rows.
4. The retained cleaned dataset contains 285 rows.
5. Week 1 and Week 2 College Corner net-sales subtotals independently recalculate from the original records to ₹12,040 and ₹9,245.
6. The Task 6 restored baseline file has the same SHA256 fingerprint recorded in the restore check.

Expected final message: `REPRODUCTION CHECKS: PASS`.

## Calculation
Net sales per row = quantity × (unit price − discount per unit).

The weekly comparison is for College Corner (S001):
- Week 1: 7–13 December 2026
- Week 2: 14–20 December 2026

## Interpretation warning
The two figures are known retained-ledger subtotals. They are not complete verified business totals. Daily reports do not reconcile with the transaction ledger, including a material conflict on 10 December. Do not remove this warning from any presentation or summary.

## Folder guide
- `data/`: original datasets, Task 2 combined/preliminary outputs and Task 3 inspection evidence.
- `tasks/task4_cleaning/`: cleaned records, quarantined rows and row-by-row decision log.
- `tasks/task5_verification/`: weekly summary, independent check, daily reconciliation and limitations.
- `tasks/task6_testing/`: owner questions, wording tests, missing-data scenarios and restoration proof.
- `presentation/`: five-minute video narration and recording checklist.
- `reproduction/`: script and Python requirements.
