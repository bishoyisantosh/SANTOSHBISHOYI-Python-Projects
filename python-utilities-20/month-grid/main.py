"""Print a Monday-first calendar for a year and month."""
import sys
import calendar

SAMPLE = "2026 12"


def solve(text):
    nums = list(map(int, text.split()))
    year, month = nums
    return calendar.month(year, month).rstrip()


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
