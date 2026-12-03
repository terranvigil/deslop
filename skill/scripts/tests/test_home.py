"""The user's settings folder (DESLOP_HOME): pet peeves and the rewrite log."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.realpath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, HERE)
sys.path.insert(0, SCRIPTS)
import hermetic  # noqa: E402,F401  sets an empty DESLOP_HOME

from deslop import detect  # noqa: E402
from deslop.detect import Detector  # noqa: E402


class HomeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.home = self.tmp.name
        os.environ["DESLOP_HOME"] = self.home
        detect._HOME_LAYER = None

    def tearDown(self):
        os.environ["DESLOP_HOME"] = hermetic.HOME
        detect._HOME_LAYER = None
        self.tmp.cleanup()

    def write(self, text):
        with open(os.path.join(self.home, "personal.json"), "w") as fh:
            fh.write(text)

    def rules(self, text):
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            found = {f.rule for f in Detector(text).run().findings}
        return found, err.getvalue()

    def test_home_pet_peeve_is_flagged(self):
        self.write(json.dumps({"words": {"kettle": "say pot"}, "phrases": {}}))
        found, err = self.rules("The kettle is on the stove.\n")
        self.assertIn("word:kettle", found)
        self.assertEqual(err, "")

    def test_bad_home_file_is_skipped_with_a_warning(self):
        self.write('{"words": {"kettle": "x"},}')
        found, err = self.rules("The kettle is on the stove.\n")
        self.assertNotIn("word:kettle", found)
        self.assertIn("skipping", err)

    def test_half_bad_home_file_is_skipped_whole(self):
        self.write(json.dumps({"words": {"kettle": "say pot"}, "phrases": "abc"}))
        found, err = self.rules("The kettle is on the stove.\n")
        self.assertNotIn("word:kettle", found)
        self.assertIn("skipping", err)

    def test_empty_key_and_non_string_hint_are_rejected(self):
        for bad in ({"words": {"": "x"}}, {"words": {"kettle": None}}):
            detect._HOME_LAYER = None
            self.write(json.dumps(bad))
            found, err = self.rules("The kettle is on the stove.\n")
            self.assertNotIn("word:kettle", found)
            self.assertIn("skipping", err)

    def test_log_triple_writes_to_home(self):
        env = dict(os.environ, DESLOP_LOG_TRIPLES="1")
        r = subprocess.run([sys.executable, os.path.join(SCRIPTS, "log_triple.py"), "--rule", "r",
                            "--layer", "lexical", "--original", "a", "--rewrite", "b"],
                           env=env, capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        with open(os.path.join(self.home, "logs", "triples.jsonl")) as fh:
            self.assertEqual(json.loads(fh.readline())["rule"], "r")


if __name__ == "__main__":
    unittest.main()
