import argparse
import json
import sys
from pathlib import Path


def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def main():
    parser = argparse.ArgumentParser(description="Validate and format UTF-8 JSON.")
    parser.add_argument("file", nargs="?", help="input file (defaults to stdin)")
    parser.add_argument("--sort-keys", action="store_true")
    args = parser.parse_args()
    try:
        source = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
        data = json.loads(source, parse_constant=reject_constant)
        result = json.dumps(data, indent=2, sort_keys=args.sort_keys, allow_nan=False)
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"jsonfmt: {error}\n")
    print(result)


if __name__ == "__main__":
    main()
