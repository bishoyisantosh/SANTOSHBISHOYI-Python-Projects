"""Count the longest unbroken run of ones in a sequence of integers."""
import sys
import itertools

SAMPLE = "1 1 0 1"


def solve(text):
    nums = list(map(int, text.split()))
    runs = itertools.groupby(nums)
    return max((sum(1 for _ in g) for k, g in runs if k == 1), default=0)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
