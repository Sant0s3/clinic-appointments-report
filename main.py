
from loader import load_appointments
from validation import normalize_row, validate_row
from reporting import build_report
from writer import write_outputs


def run():
    """Run the complete ClinicCheck validation workflow."""
    try:
        raw_rows = load_appointments()

        clean_rows = []
        rejected_rows = []

        seen_ids = set()
        booked_slots = set()

        for item in raw_rows:
            original_row = item["data"]
            row_number = item["row_number"]

            cleaned_row = normalize_row(original_row.copy())

            reasons = validate_row(
                cleaned_row,
                seen_ids,
                booked_slots
            )

            if reasons:
                rejected_rows.append({
                    "row_number": row_number,
                    "appointment_id": original_row.get("appointment_id", ""),
                    "reason_codes": ";".join(reasons)
                })
            else:
                clean_rows.append(cleaned_row)

        report = build_report(
            clean_rows,
            rejected_rows,
            len(raw_rows)
        )

        write_outputs(clean_rows, rejected_rows, report)

        print("ClinicCheck completed successfully.")
        print(f"Rows read: {report['rows_read']}")
        print(f"Valid rows: {report['valid_rows']}")
        print(f"Rejected rows: {report['rejected_rows']}")
        if report["reconciliation_warning"]:
            print(f"WARNING: {report['reconciliation_warning']}")
        print("Output files saved in the output folder.")

    except (FileNotFoundError, ValueError) as error:
        print(f"Error: {error}")


if __name__ == "__main__":
    run()

