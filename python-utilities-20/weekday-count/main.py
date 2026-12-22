"""Count Mondays through Fridays between two ISO dates, including both endpoints. Holidays count as weekdays."""
import sys
from datetime import date, datetime, timedelta

SAMPLE = "2026-12-01\n2026-12-07"


def solve(text):
    lines = text.splitlines()
    start, end = map(date.fromisoformat, lines)
    if end < start:
        raise ValueError("End precedes start")
    weeks, days = divmod((end-start).days + 1, 7)
    return weeks*5 + sum((start.weekday()+i) % 7 < 5 for i in range(days))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
