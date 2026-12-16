
from datetime import date, timedelta

from config import WEEK_START, WEEK_END


def build_report(clean_rows, rejected_rows, rows_read):
    """Calculate weekly appointment statistics."""
    report = {
        "rows_read": rows_read,
        "valid_rows": len(clean_rows),
        "rejected_rows": len(rejected_rows),
        "rejection_reasons": {},
        "appointments_per_date": {},
        "appointments_per_doctor": {},
        "appointments_per_status": {},
        "revenue_per_department": {},
        "total_revenue_egp": 0.0,
        "unique_patients": 0,
        "busiest_date": None,
        "no_show_rate_per_doctor": {}
    }

    for rejected in rejected_rows:
        for reason in rejected["reason_codes"].split(";"):
            report["rejection_reasons"][reason] = (
                report["rejection_reasons"].get(reason, 0) + 1
            )

    start = date.fromisoformat(WEEK_START)
    end = date.fromisoformat(WEEK_END)

    current = start
    while current <= end:
        report["appointments_per_date"][current.isoformat()] = 0
        current += timedelta(days=1)

    doctor_counts = {}
    doctor_no_shows = {}
    doctor_completed = {}
    patients = set()

    for row in clean_rows:
        appointment_date = row["date"]
        doctor = row["doctor"]
        status = row["status"]
        department = row["department"]

        report["appointments_per_date"][appointment_date] += 1

        report["appointments_per_doctor"][doctor] = (
            report["appointments_per_doctor"].get(doctor, 0) + 1
        )

        report["appointments_per_status"][status] = (
            report["appointments_per_status"].get(status, 0) + 1
        )

        patients.add(row["patient_ref"])

        if status == "completed":
            fee = row["fee_egp"]

            report["revenue_per_department"][department] = (
                report["revenue_per_department"].get(department, 0.0) + fee
            )

            report["total_revenue_egp"] += fee

            doctor_completed[doctor] = doctor_completed.get(doctor, 0) + 1

        elif status == "no_show":
            doctor_no_shows[doctor] = doctor_no_shows.get(doctor, 0) + 1

        doctor_counts[doctor] = doctor_counts.get(doctor, 0) + 1

    report["unique_patients"] = len(patients)

    report["revenue_per_department"] = {
        department: round(amount, 2)
        for department, amount in report["revenue_per_department"].items()
    }

    report["total_revenue_egp"] = round(
        report["total_revenue_egp"], 2
    )

    if report["appointments_per_date"]:
        report["busiest_date"] = max(
            report["appointments_per_date"],
            key=report["appointments_per_date"].get
        )

    for doctor in doctor_counts:
        completed = doctor_completed.get(doctor, 0)
        no_shows = doctor_no_shows.get(doctor, 0)
        denominator = completed + no_shows

        if denominator == 0:
            rate = "n/a"
        else:
            rate = round((no_shows / denominator) * 100, 1)

        report["no_show_rate_per_doctor"][doctor] = rate

    if report["valid_rows"] + report["rejected_rows"] != rows_read:
        report["reconciliation_warning"] = (
            "Valid and rejected row counts do not equal rows read."
        )
    else:
        report["reconciliation_warning"] = None

    return report
