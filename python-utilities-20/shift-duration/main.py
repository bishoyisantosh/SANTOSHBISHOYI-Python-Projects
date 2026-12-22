"""Calculate elapsed minutes between two 24-hour times. Earlier end times mean overnight shifts. Equal times give zero."""
import sys
from datetime import date, datetime, timedelta

SAMPLE = "22:00\n06:00"


def solve(text):
    lines = text.splitlines()
    start, end = [datetime.strptime(s, "%H:%M") for s in lines]
    return (end-start).seconds // 60


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
