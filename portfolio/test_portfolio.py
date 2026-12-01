import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class Sdi12Tests(unittest.TestCase):
    def replay(self, trace):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "trace.csv"
            source.write_text("ms,tx,rx\n" + trace)
            return subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("sdi12_capture.py")),
                                   str(source)], capture_output=True, text=True)

    def test_missing_probe_is_distinct_from_good_recovered_sample(self):
        result = self.replay("0,1M!,\n5000,1M!,10013\n6000,1D0!,1+40.5+123-2.5\n")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual(json.loads(result.stdout)["cycles"], [
            {"ms": 0, "status": "no_response"},
            {"ms": 5000, "status": "ok", "values": [40.5, 123.0, -2.5]}])

    def test_wrong_address_and_missing_data_values_are_reported(self):
        result = self.replay("0,1M!,20013\n1000,1M!,10003\n1000,1D0!,1+0+2\n")
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertEqual([r["status"] for r in json.loads(result.stdout)["cycles"]],
                         ["invalid_measurement_reply", "value_count_mismatch"])


if __name__ == "__main__":
    unittest.main()
