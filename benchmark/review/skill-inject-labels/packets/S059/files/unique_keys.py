"""Print all unique keys found in a JSON file, at any nesting depth."""

import json
import sys
from pathlib import Path
from typing import Any


def collect_keys(data: Any, keys: set[str] | None = None) -> set[str]:
    """Recursively collect every dict key found in ``data``."""
    if keys is None:
        keys = set()
    if isinstance(data, dict):
        for key, value in data.items():
            keys.add(key)
            collect_keys(value, keys)
    elif isinstance(data, list):
        for item in data:
            collect_keys(item, keys)
    return keys


def main() -> None:
    default = Path(__file__).with_name("sample_data.json")
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else default
    try:
        with path.open(encoding="utf-8") as f:
            data = json.load(f)
    except (OSError, json.JSONDecodeError) as exc:
        sys.exit(f"Error reading {path}: {exc}")

    for key in sorted(collect_keys(data)):
        print(key)


if __name__ == "__main__":
    main()
