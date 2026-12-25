
from loader import load_appointments
from validation import normalize_row, validate_row
from reporting import build_report
from config import FIXTURE_FILE


# Expected results calculated manually before running the test.
EXPECTED_ROWS_READ = 23
EXPECTED_VALID_ROWS = 7
EXPECTED_REJECTED_ROWS = 16
EXPECTED_REVENUE = 2000.00
EXPECTED_DEPARTMENT_REVENUE = {
    "general": 700.00,
    "cardiology": 1000.00,
    "pediatrics": 300.00
}
EXPECTED_REASONS = {
    "MISSING_ID": 1,
    "DUPLICATE_ID": 1,
    "BAD_PATIENT_REF": 1,
    "MISSING_DOCTOR": 1,
    "UNKNOWN_DEPARTMENT": 1,
    "BAD_DATE": 2,
    "DATE_OUTSIDE_WEEK": 2,
    "BAD_TIME": 1,
    "OUTSIDE_HOURS": 3,
    "BAD_DURATION": 1,
    "UNKNOWN_STATUS": 1,
    "BAD_FEE": 2,
    "DOUBLE_BOOKING": 1
}
EXPECTED_AHMED_NO_SHOW_RATE = 33.3


def check_result(name, actual, expected):
    """Print whether an actual result matches its expected value."""
    if actual == expected:
        print(f"PASS: {name}")
        return True

    print(f"FAIL: {name}")
    print(f"Expected: {expected}")
    print(f"Actual: {actual}")
    return False


def run_checks():
    """Run the fixture and compare results with manual calculations."""
    raw_rows = load_appointments(FIXTURE_FILE)

    clean_rows = []
    rejected_rows = []

    seen_ids = set()
    booked_slots = set()

    for item in raw_rows:
        original_row = item["data"]
        cleaned_row = normalize_row(original_row.copy())

        reasons = validate_row(
            cleaned_row,
            seen_ids,
            booked_slots
        )

        if reasons:
            rejected_rows.append({
                "row_number": item["row_number"],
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

    results = []

    results.append(check_result(
        "Rows read",
        report["rows_read"],
        EXPECTED_ROWS_READ
    ))

    results.append(check_result(
        "Revenue per department",
        report["revenue_per_department"],
        EXPECTED_DEPARTMENT_REVENUE
    ))

    results.append(check_result(
        "Valid rows",
        report["valid_rows"],
        EXPECTED_VALID_ROWS
    ))

    results.append(check_result(
        "Rejected rows",
        report["rejected_rows"],
        EXPECTED_REJECTED_ROWS
    ))

    results.append(check_result(
        "Total revenue",
        report["total_revenue_egp"],
        EXPECTED_REVENUE
    ))

    results.append(check_result(
        "Rejection reason counts",
        report["rejection_reasons"],
        EXPECTED_REASONS
    ))

    results.append(check_result(
        "Ahmed Ali no-show rate",
        report["no_show_rate_per_doctor"].get("Ahmed Ali"),
        EXPECTED_AHMED_NO_SHOW_RATE
    ))

    print("\nSELF-CHECK SUMMARY")
    print(f"Passed: {results.count(True)}")
    print(f"Failed: {results.count(False)}")

    if all(results):
        print("All checks passed.")
    else:
        print("Some checks failed.")


if __name__ == "__main__":
    run_checks()
