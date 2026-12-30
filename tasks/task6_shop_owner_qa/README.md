# Task 6 - Shop-owner question testing

## Purpose
Test how the RetailBrain answers change when:
- Nisha changes the wording of a question;
- relevant records are missing;
- the records are restored.

The test uses factual snapshots from Tasks 4 and 5. It never invents missing evidence.

## Saved versions
- `versions/baseline_records/`: answerable evidence and limitations.
- `versions/changed_wording_records/`: identical evidence with differently worded questions.
- `versions/missing_records/`: weekly and daily evidence removed.
- `versions/restored_records/`: restored copies of the baseline evidence.
- `question_test_results.csv`: wording-change results.
- `missing_information_results.csv`: missing-information behavior.
- `restoration_check.csv`: restoration comparison.

## Wording-change result
All original and paraphrased questions were assigned the same meaning and answer. For defensible questions, the answer stayed factual. The 10 Dec conflict, 16 Dec revision approval and S002 18 Dec missing report remained requests for clarification or evidence rather than unsupported conclusions.

## Missing-information result
When the final weekly summary, cleaned ledger or reconciliation record was missing, the test did not estimate a number or resolve a conflict. It stated that the information was unavailable and identified the evidence needed.

## Restoration result
The restored evidence copies reproduce the baseline conclusions. The baseline and restored snapshots preserve the same evidence fields and values.
