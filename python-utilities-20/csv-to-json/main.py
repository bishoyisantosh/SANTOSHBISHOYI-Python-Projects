"""Convert CSV with unique headers to a JSON array. Values remain strings."""
import sys
import csv
import json
import io

SAMPLE = "item,qty\nPen,5"


def solve(text):
    reader = csv.DictReader(io.StringIO(text))
    headers = reader.fieldnames or []
    if not headers or len(set(headers)) != len(headers):
        raise ValueError("Expected unique column names")
    rows = list(reader)
    if any(None in row or None in row.values() for row in rows):
        raise ValueError("Inconsistent row width")
    return json.dumps(rows, indent=2)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
