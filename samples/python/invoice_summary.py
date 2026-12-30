#!/usr/bin/env python3
"""Summarize a CSV of invoices using only the Python standard library."""
from __future__ import annotations

import csv
import json
import sys
from collections import defaultdict
from decimal import Decimal, InvalidOperation
from pathlib import Path

REQUIRED = ("invoice_id", "client", "amount", "currency", "status")


def summarize(path: str | Path) -> dict:
    path = Path(path)
    totals: dict[tuple[str, str], Decimal] = defaultdict(Decimal)
    unpaid: list[dict[str, str]] = []
    count = 0
    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames is None or any(name not in reader.fieldnames for name in REQUIRED):
            raise ValueError("CSV must contain columns: " + ", ".join(REQUIRED))
        for row in reader:
            count += 1
            status = (row["status"] or "").strip().lower()
            currency = (row["currency"] or "").strip().upper()
            try:
                amount = Decimal((row["amount"] or "").strip())
            except InvalidOperation as exc:
                raise ValueError(f"Invalid amount on row {count}: {row['amount']!r}") from exc
            if not status or not currency:
                raise ValueError(f"Missing status or currency on row {count}")
            totals[(status, currency)] += amount
            if status == "unpaid":
                unpaid.append(
                    {
                        "invoice_id": row["invoice_id"],
                        "client": row["client"],
                        "amount": str(amount),
                        "currency": currency,
                    }
                )
    return {
        "rows": count,
        "totals": {f"{status}:{currency}": str(value) for (status, currency), value in sorted(totals.items())},
        "unpaid": unpaid,
    }


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python invoice_summary.py <invoices.csv>", file=sys.stderr)
        return 2
    try:
        result = summarize(argv[1])
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
