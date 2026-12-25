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
├── dates.py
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
| Appointment ID is required | MISSING_ID | `""` |
| Appointment ID must be unique | DUPLICATE_ID | `A001` on a second row |
| Patient reference must start with P followed by digits | BAD_PATIENT_REF | `38` |
| Doctor name is required | MISSING_DOCTOR | `""` |
| Department must be allowed | UNKNOWN_DEPARTMENT | `dermatology` |
| Date must be valid | BAD_DATE | 2025-02-30 |
| Date must be within the configured week | DATE_OUTSIDE_WEEK | `2025-02-18` |
| Time must be valid | BAD_TIME | 25:90 |
| Time must be within clinic hours | OUTSIDE_HOURS | 07:00 |
| Duration must be allowed | BAD_DURATION | 20 minutes |
| Status must be allowed | UNKNOWN_STATUS | done |
| Fee must be valid | BAD_FEE | `free`, `-100`, or `0` when completed |
| Doctor cannot have conflicting bookings | DOUBLE_BOOKING | Ahmed Ali, `2025-02-10 08:00` twice |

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
- Rows read and revenue per department.
- Total revenue.
- Rejection reason counts.
- Ahmed Ali's no-show rate.

### Test Result

```text
PASS: Rows read
PASS: Revenue per department
PASS: Valid rows
PASS: Rejected rows
PASS: Total revenue
PASS: Rejection reason counts
PASS: Ahmed Ali no-show rate

SELF-CHECK SUMMARY
Passed: 7
Failed: 0
All checks passed.
```

## Sample Weekly Report

```text
CLINICCHECK WEEKLY REPORT
==============================

Rows read: 48
Valid rows: 35
Rejected rows: 13

REJECTION REASONS
BAD_DATE: 1
BAD_DURATION: 1
BAD_FEE: 1
BAD_PATIENT_REF: 1
BAD_TIME: 1
DATE_OUTSIDE_WEEK: 1
DOUBLE_BOOKING: 1
DUPLICATE_ID: 1
MISSING_DOCTOR: 1
MISSING_ID: 1
OUTSIDE_HOURS: 1
UNKNOWN_DEPARTMENT: 1
UNKNOWN_STATUS: 1

APPOINTMENTS PER DATE
2025-02-10: 5
2025-02-11: 5
2025-02-12: 5
2025-02-13: 5
2025-02-14: 5
2025-02-15: 5
2025-02-16: 5

APPOINTMENTS PER DOCTOR
Ahmed Ali: 10
Mona Hassan: 8
Omar Khaled: 8
Sara Mohamed: 9

APPOINTMENTS PER STATUS
cancelled: 1
completed: 26
no_show: 3
scheduled: 5

REVENUE PER DEPARTMENT
cardiology: 7150.00 EGP
dental: 3350.00 EGP
general: 2850.00 EGP
pediatrics: 1450.00 EGP

Total revenue: 14800.00 EGP
Unique patients: 35
Busiest date: 2025-02-10

NO-SHOW RATE PER DOCTOR
Ahmed Ali: 0.0%
Mona Hassan: 16.7%
Omar Khaled: 0.0%
Sara Mohamed: 25.0%

RECONCILIATION
Rows read 48 = valid 35 + rejected 13 (OK)
```

## Reconciliation

`Rows read N = valid V + rejected R (OK)`. A mismatch is marked in the report and printed as a warning.

## Data Privacy

All CSV records included in this project are synthetic examples created for educational and testing purposes. No real patient data is used.

## AI Assistance

After the first submission was returned, Claude (an AI assistant) was given the repository and the grading feedback. It restructured the validation rules, added `dates.py`, fixed leap-year handling, extended both CSV files and the self-check, and updated the output formats and this README. All data is synthetic.
