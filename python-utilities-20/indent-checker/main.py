"""Report nonblank line numbers with tabs in indentation or leading spaces not divisible by four."""
import sys

SAMPLE = "abc\n   def"


def solve(text):
    lines = text.splitlines()
    bad = []
    for i, line in enumerate(lines, 1):
        prefix = line[:len(line)-len(line.lstrip())]
        if line.strip() and ('\t' in prefix or len(prefix) % 4):
            bad.append(i)
    return bad


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
