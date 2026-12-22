"""Trace a positive integer to 1 using the Collatz rule, stopping after 10000 steps."""
import sys

SAMPLE = "6"


def solve(text):
    n = int(text)
    if n <= 0:
        raise ValueError("Expected a positive integer")
    trace = [n]
    while n != 1 and len(trace) <= 10000:
        n = n // 2 if n % 2 == 0 else 3*n + 1
        trace.append(n)
    if n != 1:
        raise ValueError("Step limit reached")
    return trace


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
