
import csv
import json

from config import (
    OUTPUT_DIR,
    CLEAN_FILE,
    REJECTED_FILE,
    REPORT_TXT_FILE,
    REPORT_JSON_FILE
)


def write_csv(file_path, fieldnames, rows):
    """Write rows to a CSV file."""
    with open(file_path, "w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def write_clean_file(clean_rows):
    """Write accepted appointments to the clean CSV file."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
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

    formatted = [
        {**row, "fee_egp": f"{row['fee_egp']:.2f}"}
        for row in clean_rows
    ]

    write_csv(CLEAN_FILE, fieldnames, formatted)


def write_rejected_file(rejected_rows):
    """Write rejected appointments and their reason codes."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    fieldnames = [
        "row_number",
        "appointment_id",
        "reason_codes"
    ]

    write_csv(REJECTED_FILE, fieldnames, rejected_rows)


def reconciliation_line(report):
    """Build the line that shows every row was accounted for."""
    mismatch = report["reconciliation_warning"]
    state = "MISMATCH" if mismatch else "OK"
    return (
        f"Rows read {report['rows_read']} = valid {report['valid_rows']}"
        f" + rejected {report['rejected_rows']} ({state})"
    )


def write_text_report(report):
    """Write the weekly report as readable text."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORT_TXT_FILE, "w", encoding="utf-8") as file:
        file.write("CLINICCHECK WEEKLY REPORT\n")
        file.write("=" * 30 + "\n\n")

        file.write(f"Rows read: {report['rows_read']}\n")
        file.write(f"Valid rows: {report['valid_rows']}\n")
        file.write(f"Rejected rows: {report['rejected_rows']}\n\n")

        file.write("REJECTION REASONS\n")

        for reason, count in sorted(report["rejection_reasons"].items()):
            file.write(f"{reason}: {count}\n")

        file.write("\nAPPOINTMENTS PER DATE\n")

        for day, count in report["appointments_per_date"].items():
            file.write(f"{day}: {count}\n")

        file.write("\nAPPOINTMENTS PER DOCTOR\n")

        for doctor, count in sorted(report["appointments_per_doctor"].items()):
            file.write(f"{doctor}: {count}\n")

        file.write("\nAPPOINTMENTS PER STATUS\n")

        for status, count in sorted(report["appointments_per_status"].items()):
            file.write(f"{status}: {count}\n")

        file.write("\nREVENUE PER DEPARTMENT\n")

        for department, amount in sorted(report["revenue_per_department"].items()):
            file.write(f"{department}: {amount:.2f} EGP\n")

        file.write(f"\nTotal revenue: {report['total_revenue_egp']:.2f} EGP\n")
        file.write(f"Unique patients: {report['unique_patients']}\n")
        file.write(f"Busiest date: {report['busiest_date'] or 'n/a'}\n\n")

        file.write("NO-SHOW RATE PER DOCTOR\n")

        for doctor, rate in sorted(report["no_show_rate_per_doctor"].items()):
            if rate == "n/a":
                file.write(f"{doctor}: n/a\n")
            else:
                file.write(f"{doctor}: {rate:.1f}%\n")

        file.write("\nRECONCILIATION\n")

        file.write(reconciliation_line(report) + "\n")


def write_json_report(report):
    """Write the weekly report as JSON."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(REPORT_JSON_FILE, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=2, ensure_ascii=False)


def write_outputs(clean_rows, rejected_rows, report):
    """Write all four output files."""
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    write_clean_file(clean_rows)
    write_rejected_file(rejected_rows)
    write_text_report(report)
    write_json_report(report)
