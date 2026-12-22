"""Calculate signed day gaps between successive ISO dates in input order."""
import sys
from datetime import date, datetime, timedelta

SAMPLE = "2026-12-01\n2026-12-07"


def solve(text):
    lines = text.splitlines()
    dates = list(map(date.fromisoformat, lines))
    return [(b-a).days for a, b in zip(dates, dates[1:])]


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
