#!/usr/bin/env python3
"""Deduplicate one UTF-8 CSV on a match key and write clean and exception files."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path


def _value(value: str | None) -> str:
    return "" if value is None else value


def dedupe_csv(
    input_path: str | Path,
    clean_path: str | Path,
    exceptions_path: str | Path,
    key: str,
    required: list[str] | tuple[str, ...] = (),
) -> dict[str, int]:
    """Keep the first complete row per case-folded key; flag the rest."""
    input_path = Path(input_path)
    clean_path = Path(clean_path)
    exceptions_path = Path(exceptions_path)
    required = list(required or [])

    with input_path.open("r", encoding="utf-8-sig", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None:
            raise ValueError("input CSV has no header")
        fieldnames = list(reader.fieldnames)
        missing_columns = [name for name in [key, *required] if name not in fieldnames]
        if missing_columns:
            raise ValueError("CSV is missing required column(s): " + ", ".join(missing_columns))

        total = 0
        clean: list[dict[str, str]] = []
        exceptions: list[dict[str, object]] = []
        seen: dict[str, dict[str, object]] = {}

        for row_number, raw_row in enumerate(reader, start=1):
            total += 1
            row = {name: _value(raw_row.get(name)) for name in fieldnames}
            missing_fields = [name for name in required if row[name].strip() == ""]
            key_value = row[key].strip().casefold()

            if missing_fields:
                exceptions.append(
                    {
                        "row_number": row_number,
                        "reason": "missing required field(s): " + ", ".join(missing_fields),
                        **row,
                    }
                )
                continue
            if not key_value:
                exceptions.append(
                    {"row_number": row_number, "reason": "missing match key: " + key, **row}
                )
                continue
            if key_value in seen:
                first = seen[key_value]
                differing = [
                    name
                    for name in fieldnames
                    if name != key and row[name].strip() != first["row"][name].strip()
                ]
                reason = (
                    f"duplicate key {row[key]!r}; first complete row kept at data row "
                    f"{first['row_number']}"
                )
                if differing:
                    reason += "; conflicting field(s): " + ", ".join(differing)
                exceptions.append({"row_number": row_number, "reason": reason, **row})
                continue

            seen[key_value] = {"row_number": row_number, "row": row}
            clean.append(row)

    clean_path.parent.mkdir(parents=True, exist_ok=True)
    exceptions_path.parent.mkdir(parents=True, exist_ok=True)
    with clean_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(clean)
    with exceptions_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["row_number", "reason", *fieldnames])
        writer.writeheader()
        writer.writerows(exceptions)

    return {"rows": total, "clean": len(clean), "exceptions": len(exceptions)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Deduplicate one UTF-8 CSV on a match key.")
    parser.add_argument("input", help="input UTF-8 CSV")
    parser.add_argument("--key", required=True, help="column to deduplicate on")
    parser.add_argument("--required", nargs="*", default=[], help="columns that must not be blank")
    parser.add_argument("--clean", required=True, help="output clean CSV")
    parser.add_argument("--exceptions", required=True, help="output exceptions CSV with row numbers and reasons")
    parser.add_argument("--counts", help="optional output path for a JSON counts file")
    args = parser.parse_args(argv)

    try:
        counts = dedupe_csv(args.input, args.clean, args.exceptions, args.key, args.required)
    except (OSError, ValueError, csv.Error) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    text = json.dumps(counts, indent=2, sort_keys=True) + "\n"
    if args.counts:
        counts_path = Path(args.counts)
        counts_path.parent.mkdir(parents=True, exist_ok=True)
        counts_path.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
