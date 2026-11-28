import argparse
import hashlib
import re
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Print or verify a file's SHA-256 digest.")
    parser.add_argument("file", type=Path)
    parser.add_argument("--expect", help="expected 64-digit hexadecimal digest")
    args = parser.parse_args()
    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect requires 64 hexadecimal digits")
    try:
        with args.file.open("rb") as source:
            digest = hashlib.file_digest(source, "sha256").hexdigest()
    except OSError as error:
        parser.exit(1, f"sha256file: {error}\n")
    if args.expect is not None and digest != args.expect.lower():
        parser.exit(1, f"sha256file: checksum mismatch (computed {digest})\n")
    print(digest)


if __name__ == "__main__":
    main()
