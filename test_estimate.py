import tempfile
import unittest
from pathlib import Path

from estimate import duration, estimate, load_jobs, parse_queue


class EstimateTests(unittest.TestCase):
    def test_load(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "test.csv"
            path.write_text("job_id,job_type,pages,start_time,end_time\n"
                            "1,print,10,2026-01-01T10:00:00,2026-01-01T10:01:00\n",
                            encoding="utf-8")
            self.assertEqual(load_jobs(path), [("print", 10, 60)])
 
    def test_parallel_stations(self):
        jobs = [("print", 10, 60), ("bind", 10, 180)]
        self.assertEqual(estimate(jobs, [("print", 10), ("bind", 10)],
                                  ("print", 20), 2), (60, 120))

    def test_busy_station(self):
        self.assertEqual(estimate([("print", 10, 60)], [], ("print", 10), 1, [3]), (180, 60))

    def test_invalid_queue(self):
        for item in ["print:0", "unknown:2", "print:no", "print"]:
            with self.assertRaises(ValueError):
                parse_queue([item])

    def test_missing_type(self):
        with self.assertRaisesRegex(ValueError, "No observations"):
            duration([("print", 10, 60)], "bind", 10)

    def test_bad_row(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "bad.csv"
            path.write_text("job_id,job_type,pages,start_time,end_time\n"
                            "1,print,2,2026-01-01T10:00:00,2026-01-01T09:00:00\n",
                            encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Row 2"):
                load_jobs(path)

    def test_invalid_stations(self):
        with self.assertRaises(ValueError):
            estimate([], [], ("print", 1), 0)
        with self.assertRaises(ValueError):
            estimate([], [], ("print", 1), 1, [1, 2])


if __name__ == "__main__":
    unittest.main()
