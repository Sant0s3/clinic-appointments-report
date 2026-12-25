"""Date helpers that use only strings and integers."""


def days_in_month(year, month):
    """Return the number of days in a month, allowing for leap years."""
    if month == 2:
        leap = year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
        return 29 if leap else 28
    return 30 if month in (4, 6, 9, 11) else 31


def is_valid_date(text):
    """Check for a real calendar date written as YYYY-MM-DD."""
    parts = text.split("-")
    if [len(part) for part in parts] != [4, 2, 2]:
        return False
    if not all(part.isdecimal() for part in parts):
        return False
    year, month, day = (int(part) for part in parts)
    return 1 <= month <= 12 and 1 <= day <= days_in_month(year, month)


def next_date(text):
    """Return the day after a valid YYYY-MM-DD date."""
    year, month, day = (int(part) for part in text.split("-"))
    day += 1
    if day > days_in_month(year, month):
        day = 1
        month += 1
    if month > 12:
        month = 1
        year += 1
    return f"{year:04d}-{month:02d}-{day:02d}"


def dates_between(start, end):
    """List every date from start to end, including both."""
    dates = []
    current = start
    while current <= end:
        dates.append(current)
        current = next_date(current)
    return dates
