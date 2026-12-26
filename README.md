# Sensor Monitor (Simulated) - Task 1: Define Interfaces

All data here is synthetic. No real sensors or systems are used.

## Files
- `Task1_Interface_Spec.pdf` - interface spec and report
- `src/sensor_interface.py` - virtual sensor interface
- `input/` - supplied files, unchanged
- `tests/` - synthetic test inputs I made for T02 and T03
- `output/` - processed data, test log, validation results

## Run (Python 3, no extra packages)
    python src/sensor_interface.py input/practice-data.csv output/processed-data.csv
    python src/sensor_interface.py tests/synthetic_missing_value.csv
    python src/sensor_interface.py tests/synthetic_empty.csv
    python src/sensor_interface.py tests/synthetic_out_of_range.csv

## Workflow
input/practice-data.csv -> validate -> add `unit` and `alarm` -> output/processed-data.csv

## Changes to the data
The input is not edited. The output has two extra columns: `unit` and `alarm`.

## Assumptions
- Units are V, A and degC. The data dictionary gives none.
- value and threshold are whole numbers from 0 to 100 in the same unit.
- Alarm is YES only when value is greater than threshold.
- status is a record label and does not affect the alarm.

## Limitations
- Simulation only; no hardware, sampling rate, noise or calibration.
- The range is one simple limit for all three sensors.
- CSV input only. mock-input.json was compared with the CSV (same records) but the script does not read it.
