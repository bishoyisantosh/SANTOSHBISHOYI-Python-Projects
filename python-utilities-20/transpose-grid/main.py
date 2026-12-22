"""Swap rows and columns of a rectangular whitespace-separated grid."""
import sys

SAMPLE = "a b\nc d"


def solve(text):
    lines = text.splitlines()
    rows = [row.split() for row in lines]
    return '\n'.join(' '.join(col) for col in zip(*rows, strict=True))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
