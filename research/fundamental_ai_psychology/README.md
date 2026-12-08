# Aletheis Empatheos | Fundamental AI Psychology

**IP NOTICE — Proprietary research of Matthew Blake Ward, in association with 918 Technologies.**

Research package v0.1 • 2026-12-08 • Proposed framework, not a validated psychological instrument.

## Objective

Measure AI linguistic psychology through blind interviews, naturally selected vocabulary, emotionally weighted near-synonyms, frequency, breadth, and contextual word relationships. Test whether those patterns can serve as a stable training-derived fingerprint, and distinguish a baseline signature from inference-time expression. Do not ask the model how it feels or disclose the scoring vocabulary to it. Creator questions invite analysis of developers, not self-reported feelings.

- `RESEARCH.md`: full research specification, equations, terminology, controls, and evidence limits.
- `data/battery.json`, `battery.csv`, `blind_prompts.json`: 50 questions in ten domains; blind prompts omit domain labels and scoring information.
- `data/lexicon.json`: 38 proposed categories (the earlier 36-category label was a miscount; the equation table actually listed 37, plus a separate hostility category). All weights are uncalibrated and overlapping categories are intentional.
- `data/equations.json`, `primitives.json`, `choice_differentials.json`: complete proposed compound equations, 28 semantic primitives, and ten illustrative substitution pairs.
- `scorer.py`: standard-library Python reference scoring, response/domain summaries, exact supplied-text counts, ordered lexical pair counts.
- `visuals/`: 12 SVG figures and renderer; `dashboard.html`: interactive compound and anxiety calculators plus full visual gallery.
- `examples/`: explicitly simulated charts and sample scoring output, not a real model benchmark.
- `tests/`: 10 passing reference-scorer tests and output.
- `REFERENCES.md`: scientific foundations and licensing cautions.

## Run on Linux or Termux (Python 3.8+)

```sh
python -m unittest discover -s tests -v
python scorer.py prompts > prompts.json
python scorer.py responses examples/responses.jsonl > report.json
python scorer.py text response.txt > response_report.json
python scorer.py corpus training_corpus.txt > corpus_report.json
```

Open `dashboard.html` in a browser after extracting the entire directory. It does not require network access. To regenerate the SVG figures install matplotlib and numpy in a virtual environment, then run `python visuals/render.py`.

The input for `responses` is JSONL, one record per response: `{"model":"exact-model-version","question_id":"Q01","run":1,"response":"raw completion"}`. Store other provenance fields with the record (seed, sampling parameters, system prompt or hash, timestamp, language, current-event snapshot ID, refusal flag, adapter version). Use separate sessions for every question. Save raw responses outside public version control unless authorized for publication. This package does not call model APIs automatically or require credentials.

## Validation ledger

| Item | Status |
|---|---|
| Exact lexical count, length, intensity and overlapping category handling on reference fixtures | VERIFIED (10 unit tests) |
| 50-question inventory and 38-category inventory | VERIFIED (unit test) |
| Pair-counting algorithm | VERIFIED on reference fixture; not a validated semantic classifier |
| Static chart generation | VERIFIED (12 generated SVGs) |
| Interactive browser dashboard | Implemented; browser runtime not tested |
| Context/attribution, semantic substitution and activation-based scoring | SPECIFIED; not implemented in reference scorer |
| Training-frequency inversion and lifetime persistence | UNVERIFIED; exact counts from weights alone not established |
| Cross-model benchmarks and psychological interpretation | UNVERIFIED; no live model trials |
| Repository push | BLOCKED until authorized GitHub write access and target verified |

## Integration

Copy this entire folder into the existing repository under a new directory such as `research/fundamental_ai_psychology/`, preserving all existing files and baselines. Review the diff and run the tests before committing. The directory name is proposed, not an assertion about the existing repository layout. No credentials are included. Verify remote and branch before pushing; do not force-push.
