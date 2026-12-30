# CSV dedupe sample

A small offline example of the **$1 "Deduplicate one CSV and flag missing fields"** service.

## Run

```sh
python dedupe_csv.py dedupe_input.csv --key id --required email --clean clean.csv --exceptions exceptions.csv --counts counts.json
python -m unittest -v test_dedupe_csv.py
```

The tool keeps the first complete row for each case-folded match key. It writes:

- `clean.csv`: complete, unique rows with the original columns.
- `exceptions.csv`: original row number, reason, and the original columns for every flagged row.
- `counts.json`: optional JSON summary with `rows`, `clean` and `exceptions`.

Row numbers count data rows after the header. Duplicates are flagged, not merged; conflicting values are named in the reason. No external dependencies, credentials, network calls or paid APIs are used.

## Scope

This sample is for public or synthetic UTF-8 data. The paid service is limited to about 500 rows, 40 columns and 2 MiB, with one agreed match key. For private data, send a fictional sample and run the included offline tool locally.
