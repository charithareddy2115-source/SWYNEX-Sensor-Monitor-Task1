"""Virtual sensor interface for the simulated sensor monitor (synthetic data)."""
import csv
import sys
from datetime import datetime

FIELDS = ["sample_id", "timestamp", "sensor", "value", "threshold", "status"]
UNITS = {"voltage": "V", "current": "A", "temperature": "degC"}   # assumed units
STATUSES = {"open", "pending", "closed"}
LOW, HIGH = 0, 100                                                # assumed range


def check(row):
    """Return a list of problems. An empty list means the record is valid."""
    errors = [f"{f} is missing" for f in FIELDS if not str(row.get(f) or "").strip()]
    if errors:
        return errors
    if not (row["sample_id"].startswith("SAMPLE-") and row["sample_id"][7:].isdigit()):
        errors.append("sample_id must look like SAMPLE-0001")
    try:
        datetime.strptime(row["timestamp"], "%Y-%m-%dT%H:%M:%SZ")
    except ValueError:
        errors.append("timestamp must be YYYY-MM-DDTHH:MM:SSZ")
    if row["sensor"] not in UNITS:
        errors.append(f"unknown sensor '{row['sensor']}'")
    if row["status"] not in STATUSES:
        errors.append(f"unknown status '{row['status']}'")
    for f in ("value", "threshold"):
        try:
            number = int(row[f])
        except ValueError:
            errors.append(f"{f} must be a whole number")
            continue
        if not LOW <= number <= HIGH:
            errors.append(f"{f}={number} is outside {LOW} to {HIGH}")
    return errors


def read(path):
    """Read a CSV file and return (valid_records, rejected_records)."""
    with open(path, newline="") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames != FIELDS:
            raise ValueError("file is empty or header does not match the interface")
        good, bad, seen = [], [], set()
        for row in reader:
            errors = check(row)
            if row["sample_id"] in seen:
                errors.append("duplicate sample_id")
            seen.add(row["sample_id"])
            if errors:
                bad.append((row["sample_id"], errors))
            else:
                row["unit"] = UNITS[row["sensor"]]
                row["alarm"] = "YES" if int(row["value"]) > int(row["threshold"]) else "NO"
                good.append(row)
    if not good and not bad:
        raise ValueError("no records in file")
    return good, bad


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: python sensor_interface.py input.csv [output.csv]")
    try:
        good, bad = read(sys.argv[1])
    except (OSError, ValueError) as exc:
        sys.exit(f"ERROR: {exc}")
    print(f"valid={len(good)} rejected={len(bad)} alarms={sum(r['alarm'] == 'YES' for r in good)}")
    for sample_id, errors in bad:
        print(f"REJECTED {sample_id}: {'; '.join(errors)}")
    if len(sys.argv) > 2:
        with open(sys.argv[2], "w", newline="") as fh:
            writer = csv.DictWriter(fh, fieldnames=FIELDS + ["unit", "alarm"])
            writer.writeheader()
            writer.writerows(good)
