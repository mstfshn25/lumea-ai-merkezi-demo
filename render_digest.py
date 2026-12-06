"""Record or verify the SHA-256 digest of a local render artifact."""

import argparse
import hashlib
from pathlib import Path
import re
import sys


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        chunk = stream.read(1 << 20)
        if not chunk:
            raise ValueError("The input file is empty.")
        while chunk:
            digest.update(chunk)
            chunk = stream.read(1 << 20)
    return digest.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--expect", help="SHA-256 recorded for the accepted file")
    args = parser.parse_args()
    if args.expect is not None and not re.fullmatch(r"[0-9a-fA-F]{64}", args.expect):
        parser.error("--expect needs exactly 64 hexadecimal characters")
    try:
        actual = sha256_file(args.file)
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    print(actual)
    if args.expect is not None and actual != args.expect.lower():
        print("Digest mismatch.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
