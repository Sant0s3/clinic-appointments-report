# ClinicCheck – Weekly Appointments Validator

## Project Overview

ClinicCheck is a pure-Python command-line application that validates weekly clinic appointment records stored in a CSV file.

The application cleans appointment data, checks business rules, separates valid and rejected records, and generates weekly summary reports.

All project data is synthetic and does not contain real patient information.

## Project Structure

```text
clinic-appointments-report/
│
├── data/
│   ├── appointments_raw.csv
│   └── test_fixture.csv
│
├── output/
│
├── sample_output/
│   ├── clean_appointments.csv
│   ├── rejected_appointments.csv
│   ├── weekly_report.txt
│   └── weekly_report.json
│
├── config.py
├── loader.py
├── validation.py
├── reporting.py
├── writer.py
├── main.py
├── check_report.py
├── README.md
└── .gitignore
```

## Validation Rules

| Rule | Reason Code | Example |
|---|---|---|
| Appointment ID is required | MISSING_ID | Empty appointment ID |
| Appointment ID must be unique | DUPLICATE_ID | Repeated ID |
| Patient reference must start with P followed by digits | BAD_PATIENT_REF | INVALID |
| Doctor name is required | MISSING_DOCTOR | Empty doctor |
| Department must be allowed | UNKNOWN_DEPARTMENT | Unknown department |
| Date must be valid | BAD_DATE | 2025-02-30 |
| Date must be within the configured week | DATE_OUTSIDE_WEEK | Date outside the week |
| Time must be valid | BAD_TIME | 25:90 |
| Time must be within clinic hours | OUTSIDE_HOURS | 07:00 |
| Duration must be allowed | BAD_DURATION | 20 minutes |
| Status must be allowed | UNKNOWN_STATUS | done |
| Fee must be valid | BAD_FEE | Negative fee |
| Doctor cannot have conflicting bookings | DOUBLE_BOOKING | Same doctor, date, and time |

## How to Run

### Requirements

- Python 3.10 or later
- Python standard library only

### Windows

```cmd
python main.py
```

Run the self-check:

```cmd
python check_report.py
```

### macOS / Linux

```bash
python3 main.py
```

Run the self-check:

```bash
python3 check_report.py
```

## Output Files

The application generates four files inside the `output/` directory:

- `clean_appointments.csv`: Validated appointment records.
- `rejected_appointments.csv`: Rejected records with their row numbers and reason codes.
- `weekly_report.txt`: Human-readable weekly summary.
- `weekly_report.json`: Structured report data.

The `sample_output/` directory contains example output files.

## Weekly Report Metrics

The report includes:

- Total rows read.
- Valid and rejected row counts.
- Rejection reason counts.
- Appointments per date.
- Appointments per doctor.
- Appointments per status.
- Revenue per department.
- Total completed-appointment revenue.
- Number of unique patients.
- Busiest date.
- No-show rate per doctor.
- Reconciliation check.

The no-show rate is calculated as:

`no_show / (completed + no_show) * 100`

## Self-Check

The project includes `check_report.py`, which uses a separate test fixture to verify expected results.

The self-check validates:

- Valid row count.
- Rejected row count.
- Total revenue.
- Rejection reason counts.
- Ahmed Ali's no-show rate.

### Test Result

```text
PASS: Valid rows
PASS: Rejected rows
PASS: Total revenue
PASS: Rejection reason counts
PASS: Ahmed Ali no-show rate

SELF-CHECK SUMMARY
Passed: 5
Failed: 0
All checks passed.
```

## Debugging and Reconciliation

During testing, the expected results initially did not match the actual results.

The investigation showed that a `no_show` appointment does not block a doctor's time slot. Therefore, another appointment at the same time could still be accepted if the existing appointment was a no-show.

A separate scheduled appointment was added to the fixture to test the double-booking rule against an accepted appointment.

The expected test values were then recalculated manually and compared with the program output.

The final self-check passed all five tests.

The reconciliation rule verifies that:

`valid rows + rejected rows = rows read`

## Data Privacy

All CSV records included in this project are synthetic examples created for educational and testing purposes. No real patient data is used.

## AI Assistance

AI assistance was used to help explain programming concepts, investigate errors, and review implementation decisions. The code and test results were reviewed and executed locally. All test data is synthetic.