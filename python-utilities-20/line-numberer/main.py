"""Add right-aligned line numbers to a text listing."""
import sys

SAMPLE = "hello\nworld"


def solve(text):
    lines = text.splitlines()
    return '\n'.join(f'{i:4}  {s}' for i, s in enumerate(lines, 1))


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
