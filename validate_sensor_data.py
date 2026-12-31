#!/usr/bin/env python3
"""Local validator for the synthetic sensor-monitor practice dataset."""
import csv, sys
from datetime import datetime

REQUIRED = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
SENSORS = {"voltage", "current", "temperature"}
STATUSES = {"open", "pending", "closed"}

def validate_rows(rows):
    errors = []
    seen = set()
    for line_no, row in enumerate(rows, start=2):
        missing = [k for k in REQUIRED if not row.get(k, "").strip()]
        if missing:
            errors.append(f"row {line_no}: missing {', '.join(missing)}")
            continue
        sid = row["sample_id"]
        if sid in seen:
            errors.append(f"row {line_no}: duplicate sample_id {sid}")
        seen.add(sid)
        try:
            # Require an ISO-8601 timestamp with timezone information.
            dt = datetime.fromisoformat(row["timestamp"].replace("Z", "+00:00"))
            if dt.tzinfo is None:
                raise ValueError("timezone missing")
        except ValueError:
            errors.append(f"row {line_no}: invalid timestamp")
        if row["sensor"] not in SENSORS:
            errors.append(f"row {line_no}: unsupported sensor {row['sensor']}")
        for field in ("value", "threshold"):
            try:
                number = float(row[field])
                if number < 0:
                    raise ValueError("negative")
            except ValueError:
                errors.append(f"row {line_no}: {field} must be a non-negative number")
        if row["status"] not in STATUSES:
            errors.append(f"row {line_no}: unsupported status {row['status']}")
    return errors

def main(path):
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != REQUIRED:
            print("FAIL: header does not match required interface")
            return 1
        rows = list(reader)
    errors = validate_rows(rows)
    if errors:
        print("FAIL")
        print("\\n".join(errors))
        return 1
    print(f"PASS: {len(rows)} rows; all interface checks passed")
    return 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "practice-data.csv"))
