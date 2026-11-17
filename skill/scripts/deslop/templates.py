"""part-of-speech template density (Shaib et al., arXiv 2407.00211): the
share of a document's tokens inside 6-grams of POS tags that repeat across
its sentences. generated text reuses syntactic templates more than people
do, even when the words differ.

optional. it needs the `diversity` package (Apache 2.0) and its NLTK data.
without them `rate` returns None and the detector skips the check.
"""


def rate(sentences: list[str], n: int = 6) -> float | None:
    if len(sentences) < 10:
        return None
    try:
        from diversity import extract_patterns
        from diversity.template import templates_per_token
    except ImportError:
        return None
    try:
        pats = extract_patterns(sentences, n=n)
        per_sentence = templates_per_token(sentences, pats)
    except Exception:  # noqa: BLE001  missing NLTK data and the like: skip, don't fail the run
        return None
    return round(sum(per_sentence) / len(per_sentence), 4) if per_sentence else None
