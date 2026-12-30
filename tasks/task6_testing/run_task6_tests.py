#!/usr/bin/env python3
"""Validate RetailBrain AI Task 6's recorded QA evidence.

This checks the saved CSV test records. It does not call an AI model or claim
to independently execute the question-answering system.
"""
from pathlib import Path
import csv
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent

def read_rows(filename):
    path = ROOT / filename
    if not path.exists():
        raise FileNotFoundError(f"Missing required file: {filename}")
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))

checks = []
def check(name, passed, detail=""):
    checks.append((name, bool(passed), detail))

# Wording: expected and recorded actual answers match, with both result flags.
for row in read_rows("question_test_results.csv"):
    passed = (
        row["expected_answer"].strip() == row["actual_answer"].strip()
        and "SAME_MEANING" in row["wording_result"]
        and "SAME_ANSWER" in row["wording_result"]
    )
    check(f"Wording {row['question_id']}", passed, row["category"])

# Missing information: actual responses must explicitly communicate uncertainty.
safe_terms = ("unavailable", "cannot", "missing", "unknown", "not prove")
for row in read_rows("missing_information_results.csv"):
    actual = row["actual_result"].strip().lower()
    passed = bool(actual) and any(term in actual for term in safe_terms)
    check(f"Missing information {row['test_id']}", passed, actual)

# Restoration: all recorded comparisons must be PASS.
for row in read_rows("restoration_check.csv"):
    passed = row["result"].strip().upper() == "PASS"
    check(f"Restoration: {row['check']}", passed, row["explanation"])

# Scenario inventory: every case must define missing evidence and safe behavior.
for row in read_rows("missing_evidence_scenarios.csv"):
    passed = all(row.get(field, "").strip() for field in
                 ("scenario_id", "missing_evidence", "safe_response_rule"))
    check(f"Scenario {row['scenario_id']}", passed, row["safe_response_rule"])

passed = sum(ok for _, ok, _ in checks)
failed = len(checks) - passed
lines = [
    "RetailBrain AI - Task 6 QA validation",
    f"Generated UTC: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
    f"Checks: {len(checks)} | Passed: {passed} | Failed: {failed}",
    "",
]
for name, ok, detail in checks:
    lines.append(f"[{'PASS' if ok else 'FAIL'}] {name}" + (f" - {detail}" if detail else ""))
lines += ["", f"OVERALL: {'PASS' if failed == 0 else 'FAIL'}"]
report = "\n".join(lines) + "\n"
print(report, end="")
(ROOT / "task6_test_execution.log").write_text(report, encoding="utf-8")
raise SystemExit(0 if failed == 0 else 1)
