"""Reduce a ratio of positive integers to its simplest terms."""
import sys
import math

SAMPLE = "12 18"


def solve(text):
    nums = list(map(int, text.split()))
    if len(nums) < 2 or min(nums) < 1:
        raise ValueError("Supply at least two positive integers")
    factor = math.gcd(*nums)
    return ':'.join(str(v // factor) for v in nums)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
