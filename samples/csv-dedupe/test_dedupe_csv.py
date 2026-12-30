import csv
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from dedupe_csv import dedupe_csv

HERE = Path(__file__).resolve().parent
SAMPLE = HERE / "dedupe_input.csv"


class DedupeCsvTests(unittest.TestCase):
    def test_sample_dedupe(self):
        with tempfile.TemporaryDirectory() as tmp:
            clean = Path(tmp) / "clean.csv"
            exceptions = Path(tmp) / "exceptions.csv"
            counts = dedupe_csv(SAMPLE, clean, exceptions, "id", ["email"])
            self.assertEqual(counts, {"rows": 6, "clean": 3, "exceptions": 3})
            with clean.open(encoding="utf-8", newline="") as handle:
                clean_rows = list(csv.DictReader(handle))
            self.assertEqual([row["id"] for row in clean_rows], ["1", "2", "4"])
            with exceptions.open(encoding="utf-8", newline="") as handle:
                exception_rows = list(csv.DictReader(handle))
            self.assertEqual([row["row_number"] for row in exception_rows], ["3", "4", "6"])
            self.assertIn("duplicate key", exception_rows[0]["reason"])
            self.assertIn("missing required field", exception_rows[1]["reason"])
            self.assertIn("conflicting field(s): name", exception_rows[2]["reason"])

    def test_missing_column_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = Path(tmp) / "bad.csv"
            source.write_text("id,name\n1,A\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                dedupe_csv(source, Path(tmp) / "clean.csv", Path(tmp) / "exceptions.csv", "id", ["email"])

    def test_cli_outputs_counts(self):
        with tempfile.TemporaryDirectory() as tmp:
            counts = Path(tmp) / "counts.json"
            process = subprocess.run(
                [
                    sys.executable,
                    str(HERE / "dedupe_csv.py"),
                    str(SAMPLE),
                    "--key",
                    "id",
                    "--required",
                    "email",
                    "--clean",
                    str(Path(tmp) / "clean.csv"),
                    "--exceptions",
                    str(Path(tmp) / "exceptions.csv"),
                    "--counts",
                    str(counts),
                ],
                capture_output=True,
                text=True,
                check=True,
            )
            payload = json.loads(process.stdout)
            self.assertEqual(payload, {"rows": 6, "clean": 3, "exceptions": 3})
            self.assertEqual(json.loads(counts.read_text(encoding="utf-8")), payload)


if __name__ == "__main__":
    unittest.main()
