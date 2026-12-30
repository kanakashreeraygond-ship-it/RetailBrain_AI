# RetailBrain AI — Level 0 Evidence Package

This package contains the full L0 working evidence for the fictional FreshLoaf Bakery scenario.

## Start here
1. Read `reproduction/HOW_TO_REPRODUCE.md`.
2. Run `python reproduction/reproduce_results.py`.
3. Review the task folders in order: Task 4 cleaning, Task 5 verification, Task 6 testing.
4. Use `presentation/FIVE_MINUTE_VIDEO_SCRIPT.md` to record the walkthrough.

## Scope
Two stores, three bread products, counter and online channels, and 14 consecutive days (7–20 December 2026). The data is synthetic.

## Important result
College Corner (S001) has known retained-ledger net-sales subtotals of ₹12,040 for Week 1 and ₹9,245 for Week 2. The retained subtotal decreased by ₹2,795 (23.21%). This is not a complete verified actual-sales comparison because daily reports do not reconcile and the 10 December zero-sales report conflicts with retained transaction records.

## Evidence map
- `data/`: original and early-stage records, preliminary summaries and inspection evidence.
- `tasks/task4_cleaning/`: cleaned dataset, quarantined records and complete decision log.
- `tasks/task5_verification/`: final comparison, independent recalculation, report reconciliation and limitations.
- `tasks/task6_testing/`: owner questions, wording tests, missing-information scenarios and restore proof.
- `reproduction/`: instructions, dependencies and reproducibility script.
- `presentation/`: video narration and recording checklist.

## Data integrity
The original `sales_raw.csv` is included unchanged from the working source. The SHA256 manifest at the package root records the files included in this submission. Do not edit source or evidence files after recording the video. If a change is necessary, rebuild the manifest and record a new video against the updated package.
