#!/usr/bin/env python3
"""Print summary statistics for each numeric column in a CSV file.

A column is treated as numeric when every non-empty value parses as a float.
Columns with any non-numeric value (e.g. dates, region names) are skipped.

Usage:
    python summary_stats.py [path/to/file.csv]

Defaults to sample_data.csv in the current directory.
Uses only the standard library.
"""

import csv
import statistics
import sys
from pathlib import Path
from typing import Dict, List, Optional


DEFAULT_PATH = "sample_data.csv"


def load_columns(path: Path) -> Dict[str, List[str]]:
    """Read a CSV file and return a mapping of column name to raw string values."""
    with path.open(newline="", encoding="utf-8") as fh:
        reader = csv.DictReader(fh)
        if reader.fieldnames is None:
            raise ValueError(f"{path} is empty or has no header row")
        columns: Dict[str, List[str]] = {name: [] for name in reader.fieldnames}
        for row in reader:
            for name in reader.fieldnames:
                columns[name].append((row.get(name) or "").strip())
    return columns


def parse_numeric(values: List[str]) -> Optional[List[float]]:
    """Return the values as floats, or None if the column is not fully numeric.

    Empty cells are ignored. A column with no non-empty values is not numeric.
    """
    numbers: List[float] = []
    for value in values:
        if value == "":
            continue
        try:
            numbers.append(float(value))
        except ValueError:
            return None
    return numbers or None


def describe(numbers: List[float]) -> Dict[str, float]:
    """Compute summary statistics for a non-empty list of numbers."""
    stdev = statistics.stdev(numbers) if len(numbers) > 1 else 0.0
    return {
        "count": float(len(numbers)),
        "mean": statistics.fmean(numbers),
        "median": statistics.median(numbers),
        "stdev": stdev,
        "min": min(numbers),
        "max": max(numbers),
        "sum": sum(numbers),
    }


def format_report(stats: Dict[str, Dict[str, float]]) -> str:
    """Render per-column statistics as a fixed-width table."""
    if not stats:
        return "No numeric columns found."

    metrics = ["count", "mean", "median", "stdev", "min", "max", "sum"]
    name_width = max(len("column"), *(len(name) for name in stats))
    header = f"{'column':<{name_width}}  " + "  ".join(f"{m:>14}" for m in metrics)
    lines = [header, "-" * len(header)]
    for name, values in stats.items():
        cells = []
        for m in metrics:
            v = values[m]
            cells.append(f"{int(v):>14d}" if m == "count" else f"{v:>14,.2f}")
        lines.append(f"{name:<{name_width}}  " + "  ".join(cells))
    return "\n".join(lines)


def main(argv: List[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else Path(DEFAULT_PATH)
    if not path.is_file():
        print(f"error: file not found: {path}", file=sys.stderr)
        return 1

    try:
        columns = load_columns(path)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"error: could not read {path}: {exc}", file=sys.stderr)
        return 1

    stats: Dict[str, Dict[str, float]] = {}
    for name, raw_values in columns.items():
        numbers = parse_numeric(raw_values)
        if numbers is not None:
            stats[name] = describe(numbers)

    print(format_report(stats))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
