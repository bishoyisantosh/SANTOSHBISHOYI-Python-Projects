"""Calculate the average of each complete three-integer window."""
import sys
import statistics

SAMPLE = "1 2 3 5"


def solve(text):
    nums = list(map(int, text.split()))
    return [statistics.mean(nums[i:i+3]) for i in range(len(nums)-2)]


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
