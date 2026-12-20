import sys, json, csv, re, html, base64, hashlib, zlib, textwrap, fnmatch, statistics, calendar, itertools, heapq, bisect
from collections import Counter, deque, defaultdict
from pathlib import PurePosixPath
from urllib.parse import urlparse, parse_qs
from fractions import Fraction
from decimal import Decimal, ROUND_HALF_UP
from datetime import date, datetime, timedelta

def solve(a, b):
    return (date.fromisoformat(b)-date.fromisoformat(a)).days

if __name__ == "__main__":
    try:
        values=json.loads(sys.argv[1]);print(json.dumps(solve(*values),ensure_ascii=False))
    except (ValueError, TypeError, IndexError, KeyError, ArithmeticError) as exc:
        print("Invalid input:",exc,file=sys.stderr);sys.exit(1)
