"""--json output is compact: one line, no indentation, still valid JSON."""
import json
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.realpath(__file__)))
import hermetic  # noqa: E402,F401  sets an empty DESLOP_HOME
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.realpath(__file__))))

from deslop.detect import Detector  # noqa: E402
from deslop.diff import compare, report  # noqa: E402

TEXT = "The kettle is on the stove. It's a seamless and robust kettle.\n"


class JsonOutputTest(unittest.TestCase):
    def test_detector_json_is_one_line(self):
        out = Detector(TEXT).run().as_json()
        self.assertNotIn("\n", out)
        self.assertIn("findings", json.loads(out))

    def test_diff_json_is_one_line(self):
        out = report(compare("The kettle is on.\n", TEXT), as_json=True)
        self.assertEqual(out.count("\n"), 1)
        json.loads(out)


if __name__ == "__main__":
    unittest.main()
