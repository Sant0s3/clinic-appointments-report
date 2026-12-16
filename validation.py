
from config import (
    ALLOWED_DEPARTMENTS,
    ALLOWED_STATUSES,
    ALLOWED_DURATIONS,
    OPENING_TIME,
    CLOSING_TIME,
    WEEK_START,
    WEEK_END
)


def normalize_row(row):
    """Return a cleaned copy of an appointment row."""
    cleaned = {}

    for key, value in row.items():
        cleaned[key] = str(value or "").strip()

    cleaned["appointment_id"] = cleaned["appointment_id"].strip()
    cleaned["patient_ref"] = cleaned["patient_ref"].strip()
    cleaned["doctor"] = " ".join(cleaned["doctor"].split()).title()
    cleaned["department"] = cleaned["department"].lower()
    cleaned["status"] = cleaned["status"].lower()

    return cleaned


def is_valid_date(date_text):
    """Check whether a date is a valid YYYY-MM-DD calendar date."""
    parts = date_text.split("-")

    if len(parts) != 3:
        return False

    year, month, day = parts

    if not (len(year) == 4 and len(month) == 2 and len(day) == 2):
        return False

    if not (year.isdigit() and month.isdigit() and day.isdigit()):
        return False

    year = int(year)
    month = int(month)
    day = int(day)

    if month < 1 or month > 12:
        return False

    days_per_month = {
        1: 31, 2: 29, 3: 31, 4: 30,
        5: 31, 6: 30, 7: 31, 8: 31,
        9: 30, 10: 31, 11: 30, 12: 31
    }

    return 1 <= day <= days_per_month[month]


def validate_row(row, seen_ids, booked_slots):
    """Validate an appointment and return all its rejection reasons."""
    reasons = []

    appointment_id = row["appointment_id"]
    patient_ref = row["patient_ref"]
    doctor = row["doctor"]
    department = row["department"]
    date = row["date"]
    time = row["time"]
    status = row["status"]

    if not appointment_id:
        reasons.append("MISSING_ID")
    elif appointment_id in seen_ids:
        reasons.append("DUPLICATE_ID")

    if not (
        len(patient_ref) >= 2
        and patient_ref.startswith("P")
        and patient_ref[1:].isdigit()
    ):
        reasons.append("BAD_PATIENT_REF")

    if not doctor:
        reasons.append("MISSING_DOCTOR")

    if department not in ALLOWED_DEPARTMENTS:
        reasons.append("UNKNOWN_DEPARTMENT")

    date_is_valid = is_valid_date(date)

    if not date_is_valid:
        reasons.append("BAD_DATE")
    elif date < WEEK_START or date > WEEK_END:
        reasons.append("DATE_OUTSIDE_WEEK")

    time_is_valid = (
        len(time) == 5
        and time[2] == ":"
        and time[:2].isdigit()
        and time[3:].isdigit()
        and 0 <= int(time[:2]) <= 23
        and 0 <= int(time[3:]) <= 59
    )

    if not time_is_valid:
        reasons.append("BAD_TIME")
    elif time < OPENING_TIME or time > CLOSING_TIME:
        reasons.append("OUTSIDE_HOURS")

    try:
        duration = int(row["duration_min"].replace(" min", "").strip())

        if duration not in ALLOWED_DURATIONS:
            reasons.append("BAD_DURATION")
        else:
            row["duration_min"] = duration

    except ValueError:
        reasons.append("BAD_DURATION")

    if status not in ALLOWED_STATUSES:
        reasons.append("UNKNOWN_STATUS")

    try:
        fee_text = (
            row["fee_egp"]
            .upper()
            .replace("EGP", "")
            .replace(",", "")
            .strip()
        )
        fee = float(fee_text)

        if fee < 0 or (status == "completed" and fee <= 0):
            reasons.append("BAD_FEE")
        else:
            row["fee_egp"] = fee

    except ValueError:
        reasons.append("BAD_FEE")

    slot = (doctor, date, time)

    if (
        time_is_valid
        and status in {"scheduled", "completed"}
        and slot in booked_slots
    ):
        reasons.append("DOUBLE_BOOKING")

    if not reasons:
        seen_ids.add(appointment_id)

        if status in {"scheduled", "completed"}:
            booked_slots.add(slot)

    return reasons
