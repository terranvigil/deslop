.PHONY: test gate fingerprint plain-words

# per-rule dirty/clean examples (skill/scripts/tests/rule_examples.py)
test:
	. skill/scripts/find_python.sh && "$$PY" -m unittest discover -s skill/scripts/tests

# the full eval gate; runs the tests too, as gate 5
gate:
	scripts/gate.sh

# words and phrases our drafts over-use against the human corpus, printed
# for review: make fingerprint DRAFTS=<dir of drafts>
fingerprint:
	. skill/scripts/find_python.sh && "$$PY" scripts/fingerprint.py "$(DRAFTS)" voice/human-baseline

# re-import GSA's simple-words table: make plain-words GSA=<plainlanguage.gov checkout>
plain-words:
	. skill/scripts/find_python.sh && "$$PY" scripts/import_plain_words.py "$(GSA)"
