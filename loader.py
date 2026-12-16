
import csv

from config import RAW_FILE, REQUIRED_COLUMNS


def load_appointments(file_path=RAW_FILE):
    """Load appointment rows and preserve their original row numbers."""
    try:
        with open(file_path, "r", encoding="utf-8", newline="") as file:
            reader = csv.DictReader(file)

            if reader.fieldnames is None:
                raise ValueError("The CSV file is empty or has no header.")

            missing_columns = [
                column for column in REQUIRED_COLUMNS
                if column not in reader.fieldnames
            ]

            if missing_columns:
                raise ValueError(
                    f"Required column missing: {', '.join(missing_columns)}"
                )

            rows = []

            for row_number, row in enumerate(reader, start=2):
                rows.append({
                    "row_number": row_number,
                    "data": row
                })

            return rows

    except FileNotFoundError:
        raise FileNotFoundError(
            f"Appointments file not found: {file_path}"
        ) from None
