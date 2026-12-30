# RetailBrain AI — Task 6: Shop-owner questions and change testing

## Baseline result
For College Corner (S001):
- Week 1 known retained-ledger subtotal: ₹12,040.00 (286 units; 72 retained transactions).
- Week 2 known retained-ledger subtotal: ₹9,245.00 (217 units; 72 retained transactions).
- Difference: ₹-2,795.00 (-23.21%).
These are known subtotals, not complete verified business totals.

## Questions and wording
`owner_question_catalogue.csv` includes answerable, qualified, ambiguous and evidence-dependent questions.
`wording_robustness_tests.csv` records paraphrases, clarified scope and expected behaviour. Equivalent wording should return the same result; ambiguous or causal wording should trigger clarification or a qualified answer.

## Missing-information tests
Each scenario is a separate copy:
- One transaction removed: the subtotal decreases by that transaction's value.
- All 10 December S001 records removed: the subtotal decreases by ₹1,630; the report conflict remains unresolved.
- One channel value blanked: overall sales do not change, but the ONLINE subtotal becomes understated.
- One daily report removed: reporting coverage becomes incomplete; missing is not treated as zero.

## Restore and reproducibility
`baseline_restored.csv` is a pristine copy of the Task 4 cleaned dataset. Its SHA256 fingerprint is recorded in `restore_reproducibility_check.csv`. Weekly totals and units were recalculated from this restored copy and matched the baseline exactly.

## Limitations
POS receipts, payment settlements, refund confirmations and manager approval records were not supplied. Questions requiring those records are marked as needing evidence.
