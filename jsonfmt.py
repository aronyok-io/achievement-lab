import argparse
import json
import sys
from pathlib import Path


class JsonNumber(str):
    pass


def format_value(value, sort_keys, depth=0):
    if isinstance(value, JsonNumber):
        return value
    if isinstance(value, dict):
        keys = sorted(value) if sort_keys else value
        opening, closing = "{", "}"
        entries = (
            f"{json.dumps(key)}: {format_value(value[key], sort_keys, depth + 1)}"
            for key in keys
        )
    elif isinstance(value, list):
        opening, closing = "[", "]"
        entries = (format_value(item, sort_keys, depth + 1) for item in value)
    else:
        return json.dumps(value)

    indent = "  " * depth
    lines = [f"{indent}  {entry}" for entry in entries]
    if not lines:
        return opening + closing
    return opening + "\n" + ",\n".join(lines) + "\n" + indent + closing


def reject_constant(value):
    raise ValueError(f"invalid JSON constant: {value}")


def main():
    parser = argparse.ArgumentParser(description="Validate and format UTF-8 JSON.")
    parser.add_argument("file", nargs="?", help="input file (defaults to stdin)")
    parser.add_argument("--sort-keys", action="store_true")
    args = parser.parse_args()
    try:
        source = Path(args.file).read_text(encoding="utf-8") if args.file else sys.stdin.read()
        data = json.loads(
            source, parse_int=JsonNumber, parse_float=JsonNumber, parse_constant=reject_constant
        )
        result = format_value(data, args.sort_keys)
    except (OSError, ValueError, RecursionError) as error:
        parser.exit(1, f"jsonfmt: {error}\n")
    print(result)


if __name__ == "__main__":
    main()
