"""Show the cumulative balance after each signed integer."""
import sys
import itertools

SAMPLE = "1 2 -3"


def solve(text):
    nums = list(map(int, text.split()))
    return list(itertools.accumulate(nums))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
