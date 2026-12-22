"""Convert rectangular CSV into a Markdown table using the first row as headings."""
import sys
import csv
import io

SAMPLE = "Item,Qty\nPen,5"


def solve(text):
    rows = list(csv.reader(io.StringIO(text)))
    if not rows or not rows[0] or any(len(r) != len(rows[0]) for r in rows):
        raise ValueError("Expected rectangular CSV")
    rows.insert(1, ["---"] * len(rows[0]))
    bar = chr(124)
    def escape(s):
        return s.replace(bar, "\\" + bar).replace("\n", "<br>")
    return '\n'.join(bar + ' ' + (' ' + bar + ' ').join(map(escape, row)) + ' ' + bar for row in rows)


if __name__ == "__main__":
    try:
        data = SAMPLE if "--demo" in sys.argv else sys.stdin.read().rstrip("\r\n")
        print(solve(data))
    except (ValueError, IndexError, TypeError, ZeroDivisionError, OverflowError) as error:
        sys.exit(f"Check the input format in README.md ({error})")
