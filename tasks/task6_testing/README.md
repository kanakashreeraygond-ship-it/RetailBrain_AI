# Task 6 – Shop-owner question testing

## Purpose
Task 6 checks whether RetailBrain's recorded answers remain consistent when:
- Nisha changes the wording of a question;
- relevant evidence is unavailable; and
- baseline evidence is restored.

These are evidence-based QA checks over the saved Task 6 CSV records. They do **not** represent a live AI model evaluation.

## Files
- `question_test_results.csv` – 7 original/paraphrased question pairs and their recorded answers.
- `missing_information_results.csv` – 5 missing-information tests.
- `missing_evidence_scenarios.csv` – explicit inventory of the evidence removed/unavailable and the safe response rule.
- `restoration_check.csv` – recorded baseline/restoration comparisons.
- `run_task6_tests.py` – standard-library validation script.
- `task6_test_execution.log` – generated output from the latest local run.

## Run
From this folder:

```bash
python run_task6_tests.py
```

The script uses only Python's standard library. It validates that wording pairs have matching expected/actual answers, missing-information responses communicate uncertainty, restoration checks are marked PASS, and every missing-evidence scenario has a safe response rule. It writes `task6_test_execution.log`.

## Recorded outcomes
- Wording robustness: 7 cases.
- Missing information: 5 cases.
- Restoration comparisons: 3 cases.
- Missing-evidence scenario inventory: 5 cases.

## Interpretation and limitations
A PASS means the saved test records satisfy the validation rules in the script. It does not prove that an AI system independently generated the answers or that missing source records were physically deleted and restored by an application. The original raw sales data and Task 4/5 outputs must remain unchanged.

Important unresolved evidence remains:
- 10 December S001 daily report versus retained-ledger conflict.
- 16 December revised-report approval history.
- Missing S002 daily report for 18 December.
A missing report must not be interpreted as zero sales.
