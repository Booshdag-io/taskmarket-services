# Python data sample

A small, dependency-free example of the kind of Python task this service covers.

## Run

```sh
python invoice_summary.py invoices.csv
python -m unittest -v test_invoice_summary.py
```

The script reads a CSV with `invoice_id`, `client`, `amount`, `currency` and `status`. It prints JSON with the number of rows, totals grouped by status and currency, and the list of unpaid invoices. `invoices.csv` is synthetic data.

## What this demonstrates

- Standard-library code with no credentials or network calls.
- Explicit validation for missing columns and invalid amounts.
- Decimal arithmetic for money.
- A self-test that checks both the function and the command-line output.
