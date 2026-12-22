"""Generate the first 1 to 100 rows of Pascal's triangle."""
import sys
import math

SAMPLE = "5"


def solve(text):
    n = int(text)
    if not 1 <= n <= 100:
        raise ValueError("Choose 1 to 100 rows")
    return '\n'.join(' '.join(str(math.comb(i, j)) for j in range(i+1)) for i in range(n))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
