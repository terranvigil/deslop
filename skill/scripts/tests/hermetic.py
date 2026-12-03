"""Imported first by every test module: point DESLOP_HOME at an empty folder,
so the tester's own pet peeves can't change results."""
import atexit
import os
import shutil
import tempfile

HOME = tempfile.mkdtemp(prefix="deslop-test-")
os.environ["DESLOP_HOME"] = HOME
atexit.register(shutil.rmtree, HOME, ignore_errors=True)
