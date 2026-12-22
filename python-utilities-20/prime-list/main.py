"""List primes up to an inclusive limit between 2 and 1000000."""
import sys
import math

SAMPLE = "20"


def solve(text):
    n = int(text)
    if not 2 <= n <= 1000000:
        raise ValueError("Limit outside range")
    prime = [False, False] + [True] * (n - 1)
    for i in range(2, math.isqrt(n) + 1):
        if prime[i]:
            for j in range(i*i, n+1, i):
                prime[j] = False
    return [i for i, flag in enumerate(prime) if flag]


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
