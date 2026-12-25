
from config import (
    ALLOWED_DEPARTMENTS,
    ALLOWED_STATUSES,
    ALLOWED_DURATIONS,
    OPENING_TIME,
    CLOSING_TIME,
    WEEK_START,
    WEEK_END,
    BLOCKING_STATUSES
)
from dates import is_valid_date


def normalize_row(row):
    """Return a cleaned copy of an appointment row."""
    cleaned = {}

    for key, value in row.items():
        if key is None:  # extra cells beyond the header are ignored
            continue
        cleaned[key] = str(value or "").strip()

    cleaned["doctor"] = " ".join(cleaned["doctor"].split()).title()
    cleaned["department"] = cleaned["department"].lower()
    cleaned["status"] = cleaned["status"].lower()

    return cleaned


def check_id(row, seen_ids):
    """The ID must exist and not repeat an accepted row's ID."""
    if not row["appointment_id"]:
        return "MISSING_ID"
    if row["appointment_id"] in seen_ids:
        return "DUPLICATE_ID"
    return None


def check_patient_ref(row):
    """The reference must be P followed by digits."""
    ref = row["patient_ref"]
    if ref.startswith("P") and ref[1:].isdecimal():
        return None
    return "BAD_PATIENT_REF"


def check_doctor(row):
    """A doctor name is required."""
    return None if row["doctor"] else "MISSING_DOCTOR"


def check_department(row):
    """The department must be one the clinic has."""
    if row["department"] in ALLOWED_DEPARTMENTS:
        return None
    return "UNKNOWN_DEPARTMENT"


def check_date(row):
    """The date must be real and inside the report week."""
    if not is_valid_date(row["date"]):
        return "BAD_DATE"
    if not WEEK_START <= row["date"] <= WEEK_END:
        return "DATE_OUTSIDE_WEEK"
    return None


def is_valid_time(text):
    """Check for a real 24-hour time written as HH:MM."""
    parts = text.split(":")
    if [len(part) for part in parts] != [2, 2]:
        return False
    if not all(part.isdecimal() for part in parts):
        return False
    return int(parts[0]) <= 23 and int(parts[1]) <= 59


def check_time(row):
    """The time must be real and within clinic hours."""
    if not is_valid_time(row["time"]):
        return "BAD_TIME"
    if not OPENING_TIME <= row["time"] <= CLOSING_TIME:
        return "OUTSIDE_HOURS"
    return None


def check_duration(row):
    """Convert the duration to an int and check it is allowed."""
    try:
        duration = int(row["duration_min"].lower().replace("min", "").strip())
    except ValueError:
        return "BAD_DURATION"
    if duration not in ALLOWED_DURATIONS:
        return "BAD_DURATION"
    row["duration_min"] = duration
    return None


def check_status(row):
    """The status must be a known one."""
    return None if row["status"] in ALLOWED_STATUSES else "UNKNOWN_STATUS"


def check_fee(row):
    """Convert the fee; completed visits must charge more than zero."""
    text = row["fee_egp"].upper().replace("EGP", "").replace(",", "").strip()
    try:
        fee = float(text)
    except ValueError:
        return "BAD_FEE"
    # This comparison is also False for "nan" and "inf".
    if not 0 <= fee < float("inf"):
        return "BAD_FEE"
    if row["status"] == "completed" and fee == 0:
        return "BAD_FEE"
    row["fee_egp"] = fee
    return None


def slot_of(row):
    """A slot is one doctor at one date and start time."""
    return (row["doctor"], row["date"], row["time"])


def check_slot(row, booked_slots):
    """A blocking appointment cannot reuse a booked slot."""
    if row["status"] in BLOCKING_STATUSES and slot_of(row) in booked_slots:
        return "DOUBLE_BOOKING"
    return None


def validate_row(row, seen_ids, booked_slots):
    """Run every rule and return all rejection reasons."""
    results = [
        check_id(row, seen_ids),
        check_patient_ref(row),
        check_doctor(row),
        check_department(row),
        check_date(row),
        check_time(row),
        check_duration(row),
        check_status(row),
        check_fee(row),
        check_slot(row, booked_slots),
    ]
    reasons = [code for code in results if code]

    # Only accepted rows reserve an ID or a time slot.
    if not reasons:
        seen_ids.add(row["appointment_id"])
        if row["status"] in BLOCKING_STATUSES:
            booked_slots.add(slot_of(row))

    return reasons
