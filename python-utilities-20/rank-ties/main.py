"""Rank integer scores in input order. Equal scores share a rank and leave a gap."""
import sys

SAMPLE = "90 80 90 75"


def solve(text):
    nums = list(map(int, text.split()))
    ordered = sorted(nums, reverse=True)
    ranks = {v: i for i, v in reversed(list(enumerate(ordered, 1)))}
    return [ranks[v] for v in nums]


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
