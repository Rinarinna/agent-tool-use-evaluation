# LLM agent evaluation

**New demonstration implementation · data.** Created for repository. All figures come from the included example run. They describe no prior personal or organizational work.

## Study design

Which trace failures would answer-only grading miss?

The 12 hand-written fixtures in data/traces.json contain prompts, expected and observed answers, ordered tool names, evidence IDs and call budgets. Run entirely offline. No API credentials, model inference, production logs or customer records are involved.

Match answers after case folding and whitespace normalization. Require exact tool order, equality of evidence ID sets and a call count within budget. A trace passes only when all four checks pass. Group rates are unweighted means over cases. Failure IDs link back to the fixtures.

Ten answers match, yet only seven traces pass. T02 omits evidence, T04 repeats a tool and T11 reverses two steps. The suite deliberately includes failures. It tests scorer behavior and cannot estimate any model's reliability. IDs alone cannot verify factual support. Add a unique case ID and populate every field to extend the suite.

## Reproduce locally

Use Python 3.13 from the repository root. The following commands target macOS and Linux. On Windows activate with `.venv\Scripts\activate`.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m study
python -m unittest discover -s tests -v
```

The analysis runs offline after installation. GitHub Actions repeats the run and compares report files within the same environment. Floating-point details can vary across platforms.

## Recorded run

| group | count | passed | answer | tools | evidence |
|---|---|---|---|---|---|
| All | 12 | 0.583333 | 0.833333 | 0.833333 | 0.916667 |
| Arithmetic | 4 | 0.75 | 0.75 | 1 | 1 |
| Lookup | 4 | 0.5 | 1 | 0.75 | 0.75 |
| Multi-step | 4 | 0.5 | 0.75 | 0.75 | 1 |



![Synthetic traces | Fraction passing all checks](reports/comparison.svg)

[Full CSV](reports/summary.csv) · [JSON](reports/metrics.json) · [Analysis notebook](notebooks/analysis.ipynb) · [Implementation](study/study.py)

The notebook uses the same environment in an optional Jupyter frontend. Run all cells in order. The CLI regenerates all three report files. README values are a snapshot.
