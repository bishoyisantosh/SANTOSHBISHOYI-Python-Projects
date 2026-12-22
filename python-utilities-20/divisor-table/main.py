"""Find the positive divisors of a positive integer in ascending order."""
import sys
import math

SAMPLE = "36"


def solve(text):
    n = int(text)
    if n < 1:
        raise ValueError("Expected a positive integer")
    small = [d for d in range(1, math.isqrt(n)+1) if n % d == 0]
    return small + [n // d for d in reversed(small) if d*d != n]


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
