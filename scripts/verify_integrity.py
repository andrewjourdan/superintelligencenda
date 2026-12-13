"""Check a Worker TXT bundle locally without printing document or receipt data."""
import argparse
import hashlib
import hmac
import json
from pathlib import Path
import re
import sys

MARKER = b"\n\nPAYMENT RECEIPT\n"


def matches(data, expected):
    if not isinstance(expected, str) or not re.fullmatch(r"[0-9a-fA-F]{64}", expected):
        raise ValueError("Invalid SHA-256")
    return hmac.compare_digest(hashlib.sha256(data).hexdigest(), expected.lower())


def verify_bundle(data):
    payload, marker, receipt = data.rpartition(MARKER)
    if not marker or not payload:
        raise ValueError("Missing receipt or payload")
    metadata = json.loads(receipt.decode("utf-8"))
    if not isinstance(metadata, dict):
        raise ValueError("Invalid receipt")
    return matches(payload, metadata.get("document_sha256"))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path)
    parser.add_argument("--sha256", help="Trusted SHA-256 of the entire file instead of the receipt")
    args = parser.parse_args()
    try:
        data = args.file.read_bytes()
        ok = verify_bundle(data) if args.sha256 is None else matches(data, args.sha256)
    except (OSError, ValueError, RecursionError):
        print("Cannot read file or validate digest format.", file=sys.stderr)
        return 2
    print("SHA-256 matches." if ok else "SHA-256 mismatch.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
