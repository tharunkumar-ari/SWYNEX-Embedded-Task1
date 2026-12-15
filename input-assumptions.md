# Sensor Monitor — Input Assumptions

## Project
SWYNEX Technologies Embedded Systems Internship — Task 1: Define Interfaces.

## Input assumptions

1. The project uses fictional sensor records supplied for practice.
2. Each record contains six required fields: sample_id, timestamp, sensor, value, threshold and status.
3. Sample identifiers are preserved as text.
4. Timestamps follow the supplied ISO 8601 UTC format.
5. The supplied sensor categories are voltage, current and temperature.
6. Value and threshold are numeric fields.
7. Original status values are preserved without modification.
8. Physical measurement units and valid operating ranges are not specified in the supplied dataset guide.
9. Original input files are preserved, and validation uses a separate working copy.
10. An invalid timestamp is used as the documented constraint-violation test.

## Limitations

The interface validation checks the structure and format of input records. It does not establish physical sensor accuracy, hardware behaviour or safety limits.