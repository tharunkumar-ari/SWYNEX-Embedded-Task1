# Sensor Monitor - Task 1: Define Interfaces

## 1. Project Overview

This project defines and validates a virtual sensor interface for the SWYNEX Technologies Embedded Systems Internship.

The project uses fictional sensor practice data and does not connect to physical hardware.

## 2. Interface

Each sensor record contains six fields:

- `sample_id` - Synthetic sample identifier, preserved as text.
- `timestamp` - UTC timestamp in ISO 8601 format (`YYYY-MM-DDTHH:MM:SSZ`).
- `sensor` - Sensor category: voltage, current, or temperature.
- `value` - Numeric sensor reading.
- `threshold` - Numeric comparison threshold.
- `status` - Original sample status.

### Units

The supplied data dictionary does not define physical measurement units or operating ranges. No units or limits have been assumed.

## 3. Input-to-Output Workflow

1. Preserve the original `practice-data.csv` and `mock-input.json`.
2. Copy the supplied practice data into the `data` directory.
3. Use `data/working-data.csv` as a separate working copy.
4. Validate records using `src/sensor_validation.py`.
5. Record test results in `validation/validation-results.csv`.
6. Store validation evidence in the `evidence` directory.

## 4. Validation

Three required test cases were executed:

| Test | Expected | Observed | Result |
|---|---|---|---|
| Normal input | ACCEPT | ACCEPT | PASS |
| Missing field | REJECT | REJECT | PASS |
| Invalid timestamp | REJECT | REJECT | PASS |

### Dataset results

- Total records: 24
- Accepted: 24
- Rejected: 0

## 5. How to Run

Requirements: Python 3.

From the project root, execute:

```powershell
python .\src\sensor_validation.py
```

The program prints the three test results and dataset validation summary.

## 6. Limitations

The validation checks input fields, data types, sensor categories, and timestamp formatting. It does not verify physical sensor accuracy, hardware behaviour, measurement units, or operating safety limits.

## 7. Project Files

- `interface-specification.md` - Virtual sensor interface specification.
- `input-assumptions.md` - Documented input assumptions.
- `src/sensor_validation.py` - Validation program.
- `data/` - Input and working dataset copies.
- `validation/` - Validation template and results.
- `evidence/` - Validation screenshot.
- `validation-summary.md` - Test summary.