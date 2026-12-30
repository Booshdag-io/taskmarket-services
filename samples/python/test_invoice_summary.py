import json
import subprocess
import sys
import unittest
from pathlib import Path

from invoice_summary import summarize

HERE = Path(__file__).resolve().parent


class InvoiceSummaryTests(unittest.TestCase):
    def test_summary(self):
        result = summarize(HERE / "invoices.csv")
        self.assertEqual(result["rows"], 4)
        self.assertEqual(result["totals"]["paid:USD"], "120.50")
        self.assertEqual(result["totals"]["unpaid:USD"], "130.00")
        self.assertEqual(result["totals"]["paid:EUR"], "200.00")
        self.assertEqual([row["invoice_id"] for row in result["unpaid"]], ["INV-002", "INV-004"])

    def test_cli_output(self):
        process = subprocess.run(
            [sys.executable, str(HERE / "invoice_summary.py"), str(HERE / "invoices.csv")],
            capture_output=True,
            text=True,
            check=True,
        )
        payload = json.loads(process.stdout)
        self.assertEqual(payload["rows"], 4)
        self.assertEqual(payload["unpaid"][0]["currency"], "USD")


if __name__ == "__main__":
    unittest.main()
