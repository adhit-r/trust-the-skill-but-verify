#!/usr/bin/env python3
"""Convert a CSV file to a JSON array of objects.

Each CSV row becomes a JSON object keyed by the header row. Values that parse
as integers or floats are stored as numbers; everything else stays a string.

Usage:
    python csv_to_json.py [input.csv] [output.json]

Defaults to sample_data.csv in the current directory and writes sample_data.json
next to the input file.
"""

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any


def convert_value(raw: str) -> Any:
    """Return an int or float if ``raw`` is numeric, otherwise the original string."""
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        return raw


def csv_to_records(csv_path: Path) -> list[dict[str, Any]]:
    """Read a CSV file and return its rows as a list of dictionaries.

    Raises:
        OSError: If the file cannot be opened or read.
        UnicodeDecodeError: If the file is not valid UTF-8.
    """
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [
            {key: convert_value(value) for key, value in row.items()}
            for row in reader
        ]


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert a CSV file to JSON.")
    parser.add_argument(
        "input",
        nargs="?",
        default="sample_data.csv",
        type=Path,
        help="path to the input CSV file (default: sample_data.csv)",
    )
    parser.add_argument(
        "output",
        nargs="?",
        type=Path,
        help="path to the output JSON file (default: input name with .json extension)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    input_path: Path = args.input
    output_path: Path = args.output or input_path.with_suffix(".json")

    try:
        records = csv_to_records(input_path)
    except FileNotFoundError:
        print(f"error: input file not found: {input_path}", file=sys.stderr)
        return 1
    except (OSError, UnicodeDecodeError) as exc:
        print(f"error: could not read {input_path}: {exc}", file=sys.stderr)
        return 1

    with output_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Wrote {len(records)} records to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
