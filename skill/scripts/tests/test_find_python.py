"""find_python.sh is sourced, so it must set PY and leave the caller's own
variables alone."""
import os
import subprocess
import sys
import unittest

SCRIPTS = os.path.dirname(os.path.dirname(os.path.realpath(__file__)))


class FindPythonTest(unittest.TestCase):
    def test_caller_variables_survive(self):
        script = 'c=/tmp/keep; . "$1/find_python.sh"; printf "%s|%s" "$c" "$PY"'
        env = dict(os.environ, DESLOP_PYTHON=sys.executable)
        r = subprocess.run(["sh", "-c", script, "sh", SCRIPTS], capture_output=True, text=True, env=env)
        self.assertEqual(r.returncode, 0, r.stderr)
        c, py = r.stdout.split("|")
        self.assertEqual(c, "/tmp/keep")
        self.assertTrue(py)


if __name__ == "__main__":
    unittest.main()
