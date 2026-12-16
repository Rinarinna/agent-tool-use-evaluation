"""Deterministic offline scoring of synthetic agent traces."""
import json
from pathlib import Path
from statistics import mean


def normalize(text):
    return ' '.join(text.casefold().split())


def score(case):
    answer = normalize(case['answer']) == normalize(case['expected'])
    tools = case['calls'] == case['required']
    grounded = set(case['citations']) == set(case['evidence'])
    efficient = len(case['calls']) <= case['budget']
    return dict(passed=answer and tools and grounded and efficient, answer=answer,
                tools=tools, evidence=grounded, within_budget=efficient)


def summarize(cases):
    ids = [row['id'] for row in cases]
    if not ids or len(ids) != len(set(ids)):
        raise ValueError('Expected unique nonempty test suite')
    rows = [score(case) for case in cases]
    result = []
    for group in ['All'] + sorted(set(c['group'] for c in cases)):
        subset = [r for c, r in zip(cases, rows) if group == 'All' or c['group'] == group]
        rates = {k: mean(r[k] for r in subset) for k in rows[0]}
        result.append(dict(group=group, **rates, count=len(subset),
                           failures=','.join(c['id'] for c, r in zip(cases, rows)
                           if not r['passed'] and group in ('All', c['group']))))
    return result


def run():
    path = Path(__file__).parents[1] / 'data/traces.json'
    return summarize(json.loads(path.read_text()))
