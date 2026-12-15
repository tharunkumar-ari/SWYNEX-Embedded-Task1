
from datetime import datetime
import re
import csv

# 1. Required interface fields
REQUIRED_FIELDS = [
    "sample_id",
    "timestamp",
    "sensor",
    "value",
    "threshold",
    "status"
]

# 2. Sensor categories found in the supplied practice data
VALID_SENSORS = ["voltage", "current", "temperature"]


# 3. Check whether required fields are present
def check_required_fields(record):
    missing_fields = []

    for field in REQUIRED_FIELDS:
        if field not in record or record[field] is None or record[field] == "":
            missing_fields.append(field)

    return missing_fields


# 4. Check timestamp format
def check_timestamp(timestamp):
    if not isinstance(timestamp, str):
        return False

    pattern = r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z"

    if not re.fullmatch(pattern, timestamp):
        return False

    try:
        datetime.strptime(timestamp, "%Y-%m-%dT%H:%M:%SZ")
        return True
    except ValueError:
        return False


# 5. Validate the complete sensor record
def validate_record(record):

    # Check that the input is a dictionary
    if not isinstance(record, dict):
        return "REJECT", ["Input must be a record"]

    # Check required fields
    missing = check_required_fields(record)

    if missing:
        return "REJECT", ["Missing fields: " + ", ".join(missing)]

    # Check sample ID
    if not isinstance(record["sample_id"], str):
        return "REJECT", ["sample_id must be text"]

    # Check timestamp
    if not check_timestamp(record["timestamp"]):
        return "REJECT", ["Invalid timestamp format"]

    # Check sensor category
    if not isinstance(record["sensor"], str):
        return "REJECT", ["Sensor must be text"]

    if record["sensor"] not in VALID_SENSORS:
        return "REJECT", ["Unknown sensor category"]

    # Check numeric fields
    for field in ["value", "threshold"]:
        if isinstance(record[field], bool) or not isinstance(record[field], (int, float)):
            return "REJECT", [field + " must be numeric"]

    # Check status
    if not isinstance(record["status"], str):
        return "REJECT", ["Status must be text"]

    return "ACCEPT", ["All interface checks passed"]


# 6. SWYNEX validation test cases

test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "record": {
            "sample_id": "SAMPLE-0001",
            "timestamp": "2026-01-01T08:00:00Z",
            "sensor": "voltage",
            "value": 42,
            "threshold": 60,
            "status": "open"
        }
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "record": {
            "sample_id": "SAMPLE-0002",
            "timestamp": "2026-01-01T09:00:00Z",
            "value": 14,
            "threshold": 57,
            "status": "open"
        }
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "record": {
            "sample_id": "SAMPLE-0003",
            "timestamp": "01-01-2026 10:00",
            "sensor": "temperature",
            "value": 71,
            "threshold": 56,
            "status": "pending"
        }
    }
]


# 7. Run and display test results
for test in test_cases:
    result, reasons = validate_record(test["record"])

    print("--------------------------------")
    print("Test ID:", test["test_id"])
    print("Test Case:", test["test_case"])
    print("Expected:", "ACCEPT" if test["test_id"] == "T01" else "REJECT")
    print("Observed:", result)
    print("Result:", "PASS" if result == ("ACCEPT" if test["test_id"] == "T01" else "REJECT") else "FAIL")
    print("Details:", reasons[0])


# 8. Validate all records from the supplied practice CSV

def validate_practice_csv(filename):

    accepted = 0
    rejected = 0

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        for row in reader:

            # Convert numeric CSV fields into numbers
            for field in ["value", "threshold"]:
                try:
                    if row[field] != "":
                        row[field] = float(row[field])
                except (ValueError, TypeError):
                    pass

            result, reasons = validate_record(row)

            if result == "ACCEPT":
                accepted += 1
            else:
                rejected += 1
                print("Rejected:", row.get("sample_id"))
                print("Reason:", reasons[0])

    print("\n========== DATASET VALIDATION ==========")
    print("Total records:", accepted + rejected)
    print("Accepted:", accepted)
    print("Rejected:", rejected)
    print("========================================")


# Run validation on the original practice data
validate_practice_csv("practice-data.csv")

