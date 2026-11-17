# Third-party licenses

This project is MIT licensed (see `LICENSE`). One module carries code ported
from another MIT project. MIT requires the original copyright notice to be
preserved for that portion, so it lives here, separate from the top-level
`LICENSE`. Every other borrowed source is listed under Sources below.

## `skill/scripts/deslop/contrast.py`

Ten surface "not X, but Y" regex patterns ported from
[slop-score](https://github.com/sam-paech/slop-score)'s `regexes-stage1.js`,
and 34 part-of-speech patterns ported from its `regexes-stage2.js`.

```
MIT License

Copyright (c) 2025 Sam Paech

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

## `skill/scripts/deslop/data/plain-words.json`

GSA's "Use simple words and phrases" table from
[plainlanguage.gov](https://github.com/GSA/plainlanguage.gov), imported by
`scripts/import_plain_words.py`. A work of the US government, in the public
domain in the United States and dedicated worldwide under CC0 1.0. No
notice is required. It's recorded here as the data's source.

## Sources

Methods, rules and findings this project borrows without copying code or
text. Rules taken from another project are paraphrased.

| Source | License | What we take |
|---|---|---|
| [slop-score](https://github.com/sam-paech/slop-score), Sam Paech | MIT, copyright 2025 Sam Paech | the contrast regexes in `contrast.py` (notice above) |
| [slop-forensics](https://github.com/sam-paech/slop-forensics), Sam Paech | MIT, copyright 2025 Sam Paech | the over-represented word, bigram and trigram method in `scripts/fingerprint.py` |
| [humanizer](https://github.com/blader/humanizer), Siqi Chen | MIT, copyright 2025 Siqi Chen | the idea that some tells are weak alone and count only in clusters |
| [avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing), Conor Bronsdon | MIT, copyright 2026 Conor Bronsdon | four rewrite rules in SKILL.md's Guardrails, paraphrased, and the "humanizer voice" over-correction |
| [diversity](https://github.com/cshaib/diversity), Chantal Shaib et al. | Apache 2.0 | an optional dependency for part-of-speech templates, called, not vendored |
| [plainlanguage.gov](https://github.com/GSA/plainlanguage.gov), GSA | public domain, CC0 1.0 | the simple-words table above |
| [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), WikiProject AI Cleanup | CC BY-SA 4.0 | catalog entries paraphrased and linked; no text copied |
| Kobak et al., [Science Advances 2025](https://pmc.ncbi.nlm.nih.gov/articles/PMC12219543/) | CC BY 4.0 | the finding that most excess model vocabulary is verbs |
| Anthropic, [prompting guides](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1) | documentation | "use the literal phrase when one is available", paraphrased |
| Reinhart et al. ([arXiv 2410.16107](https://arxiv.org/html/2410.16107)), Russell, Karpinska and Iyyer ([arXiv 2501.15654](https://arxiv.org/html/2501.15654)), Shaib et al. ([arXiv 2407.00211](https://arxiv.org/html/2407.00211)), [arXiv 2502.12150](https://arxiv.org/html/2502.12150v2), Pullum ([Fifty years of stupid grammar advice](https://pullum.ppls.ed.ac.uk/50years.pdf)) | papers, cited | measured rates and thresholds, cited where used |
