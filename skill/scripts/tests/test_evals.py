"""scripts/eval_output.py and scripts/pairwise.py, the eval helpers."""
import json
import os
import sys
import tempfile
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.realpath(__file__)))))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

import eval_output  # noqa: E402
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
                self.assertEqual(pairwise.score(key, ans), want)


if __name__ == "__main__":
    unittest.main()
