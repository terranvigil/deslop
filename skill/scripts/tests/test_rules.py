"""per-rule dirty/clean checks.

    make test        # from the repo root

fails if a rule has no example, if its dirty example stops firing it, or
if its clean example fires anything at all. clean text should be clean
text, not merely text that dodges one rule. mutation breaks each pattern
rule's regex in turn and checks its own dirty example notices, so a test
that passes without exercising its rule gets caught.
"""
import os
import re
import sys
import unittest

HERE = os.path.dirname(os.path.realpath(__file__))
SCRIPTS = os.path.dirname(HERE)
sys.path.insert(0, SCRIPTS)
sys.path.insert(0, HERE)

from deslop import contrast as C  # noqa: E402
from deslop import rules as R  # noqa: E402
from deslop.detect import Detector  # noqa: E402
from rule_examples import DERIVED, EXAMPLES, STAGE2_EXAMPLES, FILE_EXAMPLES, PR_CLEAN, doc_examples, pr_examples  # noqa: E402
from deslop import pr as PR  # noqa: E402

TESTDATA = os.path.join(SCRIPTS, "testdata")


def registry() -> set[str]:
    """every fixed rule id the detector can emit, read from the rule table
    and from detect.py's own add() calls, so a new rule can't dodge the
    check by not being listed anywhere."""
    ids = {p[0] for p in R.PATTERNS + R.DENSITY_PATTERNS} | {"quantifier-tail"}
    src = open(os.path.join(SCRIPTS, "deslop", "detect.py"), encoding="utf-8").read()
    ids |= set(re.findall(r'self\.add\("([a-z0-9-]+)"', src))
    ids |= {"contrast:" + name for name, _ in C.COMPILED}
    return ids


def all_examples() -> dict:
    ex = dict(EXAMPLES)
    ex.update(doc_examples())
    for rule, (dirty, clean) in FILE_EXAMPLES.items():
        read = lambda f: open(os.path.join(TESTDATA, f), encoding="utf-8").read()  # noqa: E731
        ex[rule] = (read(dirty), read(clean))
    return ex


def fired(text: str) -> set[str]:
    """every rule that fired, plain-word suggestions aside: those are a
    style list, not tells, and ordinary clean text trips some."""
    return {f.rule for f in Detector(text).run().findings if not f.rule.startswith("plain-word:")}


class PrRuleExamples(unittest.TestCase):
    """the --pr rules, run in PR mode."""

    def test_every_pr_rule_has_an_example(self):
        src = open(os.path.join(SCRIPTS, "deslop", "pr.py"), encoding="utf-8").read()
        emitted = set(re.findall(r'det\.add\("([a-z0-9-]+)"', src))
        self.assertEqual(emitted, set(PR.RULES), "pr.RULES and pr.py's add() calls disagree")
        self.assertEqual(sorted(set(PR.RULES) - set(pr_examples())), [], "--pr rules with no example")

    def test_dirty_fires(self):
        for rule, (dirty, _) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertIn(rule, {f.rule for f in Detector(dirty, pr=True).run().findings})

    def test_clean_quiet(self):
        for rule, (_, clean) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertEqual(sorted({f.rule for f in Detector(clean, pr=True).run().findings}), [])

    def test_details_list_is_outside_the_budget(self):
        details = "\n## Details\n\n" + "".join(f"- Stall {i} moved to row {i + 1}.\n" for i in range(60))
        rules = {f.rule for f in Detector(PR_CLEAN + details, pr=True).run().findings}
        self.assertFalse(rules & {"pr-length", "pr-number-dense"}, rules)

    def test_off_without_the_flag(self):
        for rule, (dirty, _) in pr_examples().items():
            with self.subTest(rule=rule):
                self.assertNotIn(rule, fired(dirty))


class Stage2VerbStream(unittest.TestCase):
    """stage 2 contrast frames that need verb tags, run with a stub tagger
    so the test doesn't need spaCy."""

    VERBS = frozenset({"listen", "act", "react", "warns"})

    def tag(self, text):
        return [(m.start(), m.end(), m.group(0).lower() in self.VERBS) for m in re.finditer(r"[\w']+", text)]

    def test_verb_frame_maps_back_to_the_raw_span(self):
        text = 'He paused. "They don\'t just listen - they act." Then he left.'
        hits = {name: text[a:z] for name, a, z in C.stage2(text, self.tag)}
        self.assertIn("pos-dont-just-verb", hits)
        self.assertTrue(hits["pos-dont-just-verb"].startswith('"They don\'t just listen'))
        self.assertTrue(hits["pos-dont-just-verb"].endswith("act"))

    def test_untagged_frames(self):
        untagged = {name for name, _, needs_verb in C.COMPILED2 if not needs_verb}
        self.assertEqual(sorted(untagged - set(STAGE2_EXAMPLES)), [], "stage 2 frames with no example")
        for name, (dirty, clean) in STAGE2_EXAMPLES.items():
            with self.subTest(rule=name):
                self.assertIn(name, {n for n, _, _ in C.stage2(dirty)})
                self.assertTrue(any(r.startswith("contrast:") for r in fired(dirty)))
                self.assertEqual(sorted(fired(clean)), [])

    def test_plain_claim_has_no_frame(self):
        self.assertEqual(list(C.stage2("The crew listens to the radio and acts on the call.", self.tag)), [])


class Tiers(unittest.TestCase):
    def test_weak_alone_doesnt_count(self):
        det = Detector("Pickup moves to the side door — the front steps are being redone.").run()
        self.assertEqual([(f.rule, f.counted) for f in det.findings], [("em-dash", False)])
        self.assertEqual(det.metrics["findings"], 0)

    def test_weak_in_a_cluster_counts(self):
        det = Detector("We leverage a robust — and seamless — kiosk.").run()
        self.assertTrue(det.metrics["clusters"])
        self.assertTrue(all(f.counted for f in det.findings if f.rule == "em-dash"))

    def test_weak_findings_alone_are_no_cluster(self):
        det = Detector("The sign says “back soon” and the other says “closed” on Mondays.").run()
        self.assertEqual((det.metrics["clusters"], det.metrics["findings"]), ([], 0))

    def test_advisory_never_counts(self):
        dirty, _ = doc_examples()["no-hedges"]
        det = Detector(dirty).run()
        self.assertEqual({f.rule for f in det.findings if not f.counted}, {"no-hedges"})

    def test_p0_counts_alone(self):
        det = Detector("Not a bake sale. A fundraiser.").run()
        self.assertTrue(all(f.counted and f.tier == "p0" for f in det.findings))
        self.assertEqual(det.metrics["p0"], len(det.findings))


class OptionalTemplates(unittest.TestCase):
    def test_skips_cleanly_without_diversity(self):
        from deslop import templates
        try:
            import diversity  # noqa: F401
        except ImportError:
            self.assertIsNone(templates.rate(["The stall opens at nine."] * 12))
            self.assertIsNone(Detector(doc_examples()["flat-rhythm"][0]).run().metrics["pos_templates_per_token"])
            return
        self.assertIsNotNone(templates.rate(["The stall opens at nine on Saturday morning."] * 12))


class FalsePositives(unittest.TestCase):
    def test_physical_lever_and_surface(self):
        self.assertEqual(fired("Pull the red lever on the left side of the press. Wipe the work surface before each run."), set())
        self.assertIn("word:lever", fired("The lever for quality is the QP setting."))

    def test_ui_path_and_scroll_hint(self):
        self.assertEqual(fired("In the app, open File → Export and pick PNG.\n\nscroll →\n"), set())
        self.assertIn("arrow", fired("Book a slot → get a confirmation text."))

    def test_tldr_has_no_semicolon(self):
        self.assertNotIn("dash-budget", fired("**TL;DR** The pool opens at six. Lanes are marked; the deep end is roped off."))

    def test_quoted_example_is_exempt(self):
        self.assertEqual(fired('Avoid filler such as "we leverage a robust pipeline" in a design doc.'), set())
        self.assertIn("word:robust", fired("We built a robust pipeline."))

    def test_plain_summary_heading_is_fine(self):
        page = "# Van delivery\n\n## Summary\n\nWe want to rent a van for four weeks and deliver to the four cafes that already order by phone. The board decides on buying it after the trial.\n"
        self.assertEqual(fired(page), set())
        self.assertIn("template-heading", fired(page.replace("## Summary", "## TL;DR")))

    def test_html_page_reads_as_markdown(self):
        page = ("<!doctype html><html><head><title>x</title><style>p{}</style></head><body>"
                "<h1>Proposal</h1><h2>Video is cheap; labels aren&#39;t</h2>"
                "<ul><li><strong>Speed:</strong> it is fast.</li></ul>"
                "<p>The pool opens at six.</p><script>var a = 'delve';</script></body></html>")
        det = Detector(page).run()
        self.assertEqual(det.doc.src.split("\n")[0], "# Proposal")
        self.assertEqual({f.rule for f in det.findings}, {"heading-contrast", "bold-label"})
        fragment = "<title>x</title>\n<h2>Why it matters</h2>\n<p>The pool opens at six.</p>\n"
        self.assertEqual(fired(fragment), {"template-heading"})
        self.assertIn("<p", Detector('<p align="center">logo</p>\n\n# Pool\n\nIt opens at six.\n').doc.src)


class PlainWords(unittest.TestCase):
    def test_suggestion_is_advisory(self):
        det = Detector("The draw will commence at nine.").run()
        self.assertEqual([(f.rule, f.counted) for f in det.findings], [("plain-word:commence", False)])
        self.assertIn("plainer-word suggestion", det.as_text())


class RuleExamples(unittest.TestCase):
    def test_every_rule_has_an_example(self):
        have = {k.split(":caption")[0] for k in all_examples()}
        missing = sorted(registry() - have - DERIVED)
        self.assertEqual(missing, [], "rules with no dirty/clean example in tests/rule_examples.py")

    def test_every_rule_has_a_fix_scope(self):
        # fix_scope defaults to "sentence"; a rule scored per paragraph or
        # document that forgets to register gets a wrong routing hint. the
        # check: anything emitted without a span is not sentence-scoped.
        for rule, (dirty, _) in all_examples().items():
            rule = rule.split(":caption")[0]
            for f in Detector(dirty).run().findings:
                if f.rule == rule and f.end <= f.start:
                    self.assertNotEqual(f.scope, "sentence", f"{rule} has no span but is sentence-scoped")

    def test_dirty_fires(self):
        for rule, (dirty, _) in all_examples().items():
            rule = rule.split(":caption")[0]
            with self.subTest(rule=rule):
                self.assertIn(rule, fired(dirty), f"dirty example doesn't trip {rule}")

    def test_clean_quiet(self):
        for rule, (_, clean) in all_examples().items():
            rule = rule.split(":caption")[0]
            with self.subTest(rule=rule):
                self.assertEqual(sorted(fired(clean)), [], f"clean example for {rule} fires something")

    def test_mutation(self):
        # Detector compiles R.PATTERNS at construction, so swapping the
        # table in place is enough. "(?!)" never matches.
        ex = all_examples()
        original = list(R.PATTERNS)
        try:
            for p in original:
                rid = p[0]
                if rid not in ex:
                    continue
                R.PATTERNS[:] = [(q[0], *q[1:5], "(?!)", *q[6:]) if q[0] == rid else q for q in original]
                with self.subTest(rule=rid):
                    self.assertNotIn(rid, fired(ex[rid][0]), f"{rid} still fires with its regex broken")
        finally:
            R.PATTERNS[:] = original

    def test_mutation_density(self):
        ex = all_examples()
        original = list(R.DENSITY_PATTERNS)
        try:
            for p in original:
                rid = p[0]
                R.DENSITY_PATTERNS[:] = [(q[0], *q[1:5], "(?!)", *q[6:]) if q[0] == rid else q for q in original]
                with self.subTest(rule=rid):
                    self.assertNotIn(rid, fired(ex[rid][0]), f"{rid} still fires with its regex broken")
        finally:
            R.DENSITY_PATTERNS[:] = original


if __name__ == "__main__":
    unittest.main()
