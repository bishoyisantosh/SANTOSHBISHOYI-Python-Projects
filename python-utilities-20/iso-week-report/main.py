"""Show the ISO week year and week number for each date."""
import sys
from datetime import date, datetime, timedelta

SAMPLE = "2026-12-01"


def solve(text):
    lines = text.splitlines()
    return_rows = [date.fromisoformat(row).isocalendar() for row in lines]
    return '\n'.join(f"{d.year}-W{d.week:02}" for d in return_rows)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
