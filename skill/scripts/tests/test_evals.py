"""scripts/eval_output.py and scripts/pairwise.py, the eval helpers."""
import contextlib
import io
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import eval_output  # noqa: E402
import fingerprint  # noqa: E402
import pairwise  # noqa: E402

AUTHOR = {"short_sentence_share": {"mean": 0.27, "std": 0.21}, "sentence_sd": {"p5": 4.1}}
PLAIN = ("Saturday stalls get assigned by lottery on Thursday night. Most vendors find out by text before ten. "
         "I sat in on the draw twice this spring, once for the flower sellers and once for a cheese stand that kept "
         "losing its corner spot. The complaints were about the rules themselves. Those rules date from before the "
         "website. If vendors ask again at the spring meeting, we'll probably move the draw to Wednesday so the stall "
         "map can go up a day earlier.\n\n") * 2
STACCATO = "We record every session. The engine knows the pose. We save it per frame. Uploads run at night. " * 4


class EvalOutput(unittest.TestCase):
    def test_plain_prose_passes(self):
        self.assertEqual(eval_output.check(PLAIN, 7.0, AUTHOR), [])

    def test_staccato_fails_on_shape(self):
        fails = eval_output.check(STACCATO, 7.0, AUTHOR)
        self.assertTrue(any("under 7 words" in f for f in fails), fails)
        self.assertTrue(any("sentence-length sd" in f for f in fails), fails)


class Pairwise(unittest.TestCase):
    def test_score_passes_at_chance_and_fails_when_spotted(self):
        with tempfile.TemporaryDirectory() as d:
            key = os.path.join(d, "key.json")
            with open(key, "w") as fh:
                json.dump([{"pair": i, "human": "A"} for i in range(1, 11)], fh)
            ans = os.path.join(d, "answers.txt")
            for picks, want in (("AAAAABBBBB", 0), ("AAAAAAAABB", 1)):
                with open(ans, "w") as fh:
                    fh.write("\n".join(f"{i}: {c}" for i, c in enumerate(picks, 1)))
                with contextlib.redirect_stdout(io.StringIO()):
                    self.assertEqual(pairwise.score(key, ans), want)


class Fingerprint(unittest.TestCase):
    def test_ranks_what_drafts_overuse(self):
        with tempfile.TemporaryDirectory() as d:
            paths = {}
            for name, text in (("d1", "We leverage robust tooling. Robust tooling wins."),
                               ("d2", "Robust tooling again, robust tooling everywhere."),
                               ("h1", "The tooling works. We tested the tooling twice.")):
                paths[name] = os.path.join(d, name + ".md")
                with open(paths[name], "w") as fh:
                    fh.write(text)
            out = fingerprint.rank([paths["d1"], paths["d2"]], [paths["h1"]], top=5)
            self.assertIn("robust", out["words"])
            self.assertIn("robust tooling", out["phrases"])
            words = list(out["words"])
            self.assertLess(words.index("robust"), words.index("tooling"))


if __name__ == "__main__":
    unittest.main()
