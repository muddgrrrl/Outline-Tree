import argparse
import sys
from pathlib import Path
import json

parser = argparse.ArgumentParser(description='Render nested JSON keys as indented text, including array indexes.')
parser.add_argument("file", nargs="?", help="Input file (default: standard input)")
args = parser.parse_args()
try:
    data = Path(args.file).read_text(encoding='utf-8-sig') if args.file else sys.stdin.read()
    def walk(value, depth):
        entries = value.items() if isinstance(value, dict) else enumerate(value) if isinstance(value, list) else []
        for key, child in entries:
            print('  ' * depth + str(key))
            walk(child, depth + 1)
    walk(json.loads(data), 0)
except (ValueError, OSError, ArithmeticError) as error:
    parser.exit(2, f"{error}\n")
