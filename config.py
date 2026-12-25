
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

RAW_FILE = DATA_DIR / "appointments_raw.csv"
FIXTURE_FILE = DATA_DIR / "test_fixture.csv"

CLEAN_FILE = OUTPUT_DIR / "clean_appointments.csv"
REJECTED_FILE = OUTPUT_DIR / "rejected_appointments.csv"
REPORT_TXT_FILE = OUTPUT_DIR / "weekly_report.txt"
REPORT_JSON_FILE = OUTPUT_DIR / "weekly_report.json"

REQUIRED_COLUMNS = [
    "appointment_id",
    "patient_ref",
    "doctor",
    "department",
    "date",
    "time",
    "duration_min",
    "status",
    "fee_egp"
]

ALLOWED_DEPARTMENTS = {
    "general",
    "dental",
    "pediatrics",
    "cardiology"
}

ALLOWED_STATUSES = {
    "scheduled",
    "completed",
    "cancelled",
    "no_show"
}

ALLOWED_DURATIONS = {15, 30, 45, 60}

# Only these statuses occupy a doctor's time slot.
BLOCKING_STATUSES = {"scheduled", "completed"}

OPENING_TIME = "08:00"
CLOSING_TIME = "20:00"

WEEK_START = "2025-02-10"
WEEK_END = "2025-02-16"
