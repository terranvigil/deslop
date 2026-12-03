"""deslop: deterministic detector for AI writing tells. see detect.py."""
import os


def home_dir() -> str:
    """Folder for the user's own settings and logs, outside the skill folder,
    so an update of an installed copy can't overwrite them."""
    return os.environ.get("DESLOP_HOME") or os.path.join(os.path.expanduser("~"), ".claude", "deslop")
