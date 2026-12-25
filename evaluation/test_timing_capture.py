import csv
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
import uuid
from timing_capture import record, export, read_rows, FIELDS

class TimingCaptureTests(unittest.TestCase):
    def test_paired_records_and_anonymous_export(self):
        with TemporaryDirectory() as d:
            p, out = Path(d) / "log.csv", Path(d) / "export.csv"
            pair = str(uuid.uuid4())
            # Fixtures exercise recorder functionality only, not the historical KPI.
            record(p, pair, "preparation", "manual", 12.34, "observed")
            record(p, pair, "preparation", "portal", 8.76, "stopwatch")
            self.assertEqual(export(p, out), 2)
            with out.open(newline="", encoding="utf-8") as f:
                data = csv.DictReader(f)
                self.assertEqual(data.fieldnames, list(FIELDS))
                self.assertEqual([r["elapsed_seconds"] for r in data], ["12.340", "8.760"])
            self.assertEqual(read_rows(p), read_rows(out))
            with self.assertRaises(FileExistsError):
                export(p, out)

    def test_invalid_and_duplicate_records_rejected(self):
        with TemporaryDirectory() as d:
            p = Path(d) / "log.csv"
            pair = str(uuid.uuid4())
            for value in ("nan", -1, 0, .0001, float("inf")):
                with self.assertRaises(ValueError):
                    record(p, pair, "retrieval", "manual", value, "observed")
            with self.assertRaises(ValueError):
                record(p, "real customer", "retrieval", "manual", 1, "observed")
            record(p, pair, "retrieval", "manual", 1, "observed")
            with self.assertRaises(ValueError):
                record(p, pair, "retrieval", "manual", 2, "observed")
            self.assertEqual(len(read_rows(p)), 1)

if __name__ == "__main__":
    unittest.main()
