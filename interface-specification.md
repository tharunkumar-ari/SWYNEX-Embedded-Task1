# Sensor Monitor - Interface Specification

## 1. Project Overview

This project defines a virtual sensor interface for a simulated Sensor Monitor as part of the SWYNEX Technologies Embedded Systems Internship.

The interface describes the input fields, data types, formats, and validation requirements for incoming sensor records.

## 2. Input Interface

The sensor monitor accepts one sensor record containing six fields.

| Field | Data Type | Description |
|---|---|---|
| sample_id | String | Synthetic sample identifier; preserve as text |
| timestamp | ISO 8601 String | Date and time of the sample in UTC |
| sensor | String | Sensor category |
| value | Numeric | Measured sensor value |
| threshold | Numeric | Comparison threshold |
| status | String | Current sample status |

## 3. Sensor Categories

The supplied practice data contains these sensor categories:

- voltage
- current
- temperature

## 4. Field Formats and Units

- `sample_id` must be preserved as text.
- `timestamp` uses the format `YYYY-MM-DDTHH:MM:SSZ` (UTC).
- `sensor` identifies the sensor category.
- `value` and `threshold` are numeric fields.
- `status` contains the supplied sample status.

**Unit limitation:** The supplied dataset guide does not specify physical units or measurement ranges for the sensor values. Therefore, no physical units or operating limits are assumed in this specification.

## 5. Interface Validation Requirements

- All six fields are required.
- `sample_id` must be treated as text.
- `timestamp` must follow the documented date-time format.
- `sensor` must contain a recognised sensor category from the supplied practice data.
- `value` and `threshold` must be numeric.
- `status` must be preserved from the original input.

## 6. Assumptions and Limitations

- The project uses fictional practice data.
- The supplied input is used without silently changing missing values.
- Physical measurement units and valid operating ranges are unspecified.
- Any additional constraints must be documented before being used for validation.

## 7. Scope

This specification defines the virtual sensor input interface for Task 1. It does not represent a connection to real hardware or physical sensors.