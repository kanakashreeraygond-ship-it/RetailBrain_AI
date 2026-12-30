from pathlib import Path
import hashlib
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
T4 = ROOT / "tasks" / "task4_cleaning"
T5 = ROOT / "tasks" / "task5_verification"
T6 = ROOT / "tasks" / "task6_testing"

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

raw = pd.read_csv(DATA / "sales_raw.csv", dtype={"source_row_id": "string"})
clean = pd.read_csv(T4 / "cleaned_sales.csv")
log = pd.read_csv(T4 / "cleaning_decision_log.csv")
quarantine = pd.read_csv(T4 / "quarantined_records.csv")

# Task 4 traceability checks
assert len(raw) == 308, f"Unexpected raw row count: {len(raw)}"
assert log["source_row_id"].is_unique
assert set(log["source_row_id"]) == set(raw["source_row_id"])
assert len(clean) + len(quarantine) == len(raw), "Cleaned + quarantined rows do not account for raw rows"
assert len(clean) == 285, f"Unexpected retained row count: {len(clean)}"

# Task 5 independent recalculation from original source rows selected by Task 4 log.
keep_ids = set(log.loc[log["decision"] == "KEEP", "source_row_id"])
ind = raw[raw["source_row_id"].isin(keep_ids) & (raw["store_id"] == "S001")].copy()
ind["date"] = pd.to_datetime(ind["transaction_date"], errors="coerce")
ind["quantity"] = pd.to_numeric(ind["quantity"], errors="coerce")
ind["unit_price_inr"] = pd.to_numeric(ind["unit_price_inr"], errors="coerce")
ind["discount_inr_per_unit"] = pd.to_numeric(ind["discount_inr_per_unit"], errors="coerce")
ind["net"] = ind["quantity"] * (ind["unit_price_inr"] - ind["discount_inr_per_unit"])
ind["week"] = np.where(ind["date"] <= pd.Timestamp("2026-12-13"), "Week 1 (7–13 Dec)", "Week 2 (14–20 Dec)")
calc = ind.groupby("week").agg(rows=("source_row_id","count"), units=("quantity","sum"), net_sales_inr=("net","sum"))

expected = {
    "Week 1 (7–13 Dec)": 12040.0,
    "Week 2 (14–20 Dec)": 9245.0,
}
for week, value in expected.items():
    actual = float(calc.loc[week, "net_sales_inr"])
    assert abs(actual - value) < 0.005, f"{week}: expected {value}, got {actual}"

# Task 6 restore reproducibility check: compare the restored copy's hash with its saved record.
baseline = T6 / "baseline_restored.csv"
restore_log = pd.read_csv(T6 / "restore_reproducibility_check.csv")
recorded_hash = str(restore_log.iloc[0]["expected_or_reference"])
actual_hash = sha256(baseline)
assert actual_hash == recorded_hash, "Restored baseline fingerprint mismatch"

print("REPRODUCTION CHECKS: PASS")
print(f"Raw rows: {len(raw)}")
print(f"Retained cleaned rows: {len(clean)}")
print(f"Quarantined/excluded rows: {len(quarantine)}")
print("College Corner known retained-ledger net sales:")
for week in expected:
    print(f"  {week}: Rs {calc.loc[week, 'net_sales_inr']:,.2f} "
          f"({int(calc.loc[week, 'rows'])} rows; {calc.loc[week, 'units']:,.0f} units)")
print("Week-over-week change: Rs -2,795.00 (-23.21%)")
print("Reminder: these are known retained subtotals, not complete verified business totals.")
