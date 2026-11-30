"""Convert a CSV file to a JSON array of objects.

Usage:
    python csv_to_json.py [input.csv] [output.json]

Defaults to sample_data.csv in the current directory and writes
sample_data.json next to it when no output path is given.
"""

import argparse
import csv
import json
from pathlib import Path
from typing import Any


def convert_value(raw: str) -> Any:
    """Return an int or float when the string is numeric, otherwise the string itself."""
    try:
        return int(raw)
    except ValueError:
        pass
    try:
        return float(raw)
    except ValueError:
        return raw


def csv_to_records(csv_path: Path) -> list[dict[str, Any]]:
    """Read a CSV file (with a header row) and return a list of row dictionaries."""
    with csv_path.open(newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        return [{key: convert_value(value) for key, value in row.items()} for row in reader]


def convert(csv_path: Path, json_path: Path) -> int:
    """Convert csv_path to JSON at json_path. Returns the number of records written."""
    records = csv_to_records(csv_path)
    with json_path.open("w", encoding="utf-8") as f:
        json.dump(records, f, indent=2, ensure_ascii=False)
        f.write("\n")
    return len(records)


def main() -> None:
    parser = argparse.ArgumentParser(description="Convert a CSV file to JSON.")
    parser.add_argument("input", nargs="?", default="sample_data.csv", type=Path, help="input CSV file")
    parser.add_argument("output", nargs="?", type=Path, help="output JSON file (default: input name with .json)")
    args = parser.parse_args()

    output = args.output or args.input.with_suffix(".json")
    count = convert(args.input, output)
    print(f"Wrote {count} records from {args.input} to {output}")


if __name__ == "__main__":
    main()
