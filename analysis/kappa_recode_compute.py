# -*- coding: utf-8 -*-
"""Recompute the agreement statistics of the two blind re-coding rounds of the paper-3 audit.

Round 1 (kappa_recoding_v1.json): 23 cells drawn with a fixed seed, 19 of them zero cells. It is
reported against the original coding of 2026-10-16, which reproduces the stored result, and against
the adjudicated matrix, which the released matrix_cells.csv holds.
Round 2 (kappa_recoding_v2.json): all 23 scored cells, two further blind coders.

For every pairing the script prints raw agreement, unweighted Cohen's kappa, quadratic-weighted
kappa and a bootstrap 95% percentile interval for the unweighted kappa (20000 resamples, fixed
seed). Round 2 is reported on all 23 cells and on the 19 cells that are not calibration anchors,
because four cells have their reference levels printed in the codebook.

Run:  python3 -I analysis/kappa_recode_compute.py            (from the repository root)
      python3 -I analysis/kappa_recode_compute.py --write-results
      The optional flag stores the round-2 statistics in kappa_recoding_v2.json ("results"), including the
      agreement of every coding with the adjudicated levels when the record holds them.
Deps: python3 stdlib.
"""
import csv
import json
import random
import sys

RESAMPLES = 20000
SEED = 20261210
CATS = (0, 1, 2, 3)
V1 = 'analysis/kappa_recoding_v1.json'
V2 = 'analysis/kappa_recoding_v2.json'
MATRIX = 'analysis/matrix_cells.csv'


def kappa(a, b):
    """Unweighted and quadratic-weighted Cohen's kappa; None when the expected agreement is 1."""
    n = len(a)
    po = sum(1 for x, y in zip(a, b) if x == y) / n
    p1 = {c: a.count(c) / n for c in CATS}
    p2 = {c: b.count(c) / n for c in CATS}
    pe = sum(p1[c] * p2[c] for c in CATS)
    if pe == 1.0:
        return po, None, None
    observed_w = sum((x - y) ** 2 / 9 for x, y in zip(a, b)) / n
    expected_w = sum(p1[x] * p2[y] * (x - y) ** 2 / 9 for x in CATS for y in CATS)
    weighted = None if expected_w == 0 else 1 - observed_w / expected_w
    return po, (po - pe) / (1 - pe), weighted


def bootstrap(a, b, resamples=RESAMPLES, seed=SEED):
    """Percentile 95% interval of the unweighted kappa; degenerate resamples are dropped."""
    rng = random.Random(seed)
    n = len(a)
    values, dropped = [], 0
    for _ in range(resamples):
        idx = [rng.randrange(n) for _ in range(n)]
        _, k, _ = kappa([a[i] for i in idx], [b[i] for i in idx])
        if k is None:
            dropped += 1
        else:
            values.append(k)
    values.sort()
    lo = values[int(0.025 * (len(values) - 1))]
    hi = values[int(0.975 * (len(values) - 1))]
    return lo, hi, dropped


def pair(name, a, b, cells):
    po, k, kw = kappa(a, b)
    lo, hi, dropped = bootstrap(a, b)
    disagreements = [c for c, x, y in zip(cells, a, b) if x != y]
    steps = {}
    for c, x, y in zip(cells, a, b):
        if x != y:
            steps[f'{min(x, y)}-{max(x, y)}'] = steps.get(f'{min(x, y)}-{max(x, y)}', 0) + 1
    out = {'n': len(a), 'agreement_raw': round(po, 3), 'agreeing': sum(1 for x, y in zip(a, b) if x == y),
           'cohen_kappa_unweighted': None if k is None else round(k, 3),
           'cohen_kappa_quadratic_weighted': None if kw is None else round(kw, 3),
           'bootstrap_95_percentile_interval': [round(lo, 3), round(hi, 3)],
           'bootstrap_resamples': RESAMPLES, 'bootstrap_seed': SEED, 'bootstrap_degenerate_resamples': dropped,
           'level_distribution_left': {str(c): a.count(c) for c in CATS},
           'level_distribution_right': {str(c): b.count(c) for c in CATS},
           'disagreements': disagreements, 'disagreement_steps': steps}
    print(f'\n== {name}: n = {len(a)}')
    print(f'   raw agreement {po:.3f} ({out["agreeing"]}/{len(a)}) | '
          f'kappa {"" if k is None else format(k, ".3f")} | weighted kappa {"" if kw is None else format(kw, ".3f")}')
    print(f'   bootstrap 95% interval of kappa [{lo:.3f}, {hi:.3f}] '
          f'({RESAMPLES} resamples, {dropped} degenerate)')
    for c in cells:
        x, y = a[cells.index(c)], b[cells.index(c)]
        print(f'     {c:<10} {x} / {y}' + ('' if x == y else '   <- differs'))
    return out


def main():
    rows = list(csv.DictReader(open(MATRIX, encoding='utf-8')))
    current = {r['cell_id']: int(r['level']) for r in rows}          # the released matrix (adjudicated)
    log2 = json.load(open(V2, encoding='utf-8'))
    cells2 = log2['order']
    levels = log2['levels']
    adjudicated = log2.get('adjudicated_levels')
    if adjudicated:
        assert set(adjudicated) == set(cells2)
        assert all(current[c] == adjudicated[c] for c in cells2), 'matrix_cells.csv is not the adjudicated matrix'
    assert set(cells2) == {c for c, v in current.items() if v != 0}, 'round 2 must cover every scored cell'
    # the original coding of 2026-10-16: printed in the round-2 record for the scored cells, 0 elsewhere
    assert all(current[c] == 0 for c in current if c not in cells2), 'a cell outside the round-2 record is scored'
    if adjudicated:
        assert all(levels['original'][c] != 0 for c in cells2 if adjudicated[c] != levels['original'][c])
    original = {c: levels['original'].get(c, 0) for c in current}

    # ---- round 1: the pre-registered 23-cell sample
    log1 = json.load(open(V1, encoding='utf-8'))
    cells1 = log1['sample']
    assert set(cells1) == {r['cell_id'] for r in rows if r['recode_sample'].lower() == 'true'}
    blind1 = log1['coder2_levels']
    assert set(blind1) == set(cells1)
    print('ROUND 1 (kappa_recoding_v1.json): blind coder 2 against the original coding of 2026-10-16, '
          'then against the adjudicated matrix')
    r1 = pair('round 1, all 23 cells: against the original coding (as recorded)',
              [original[c] for c in cells1], [blind1[c] for c in cells1], cells1)
    for key in ('agreement_raw', 'cohen_kappa_unweighted', 'cohen_kappa_quadratic_weighted'):
        assert abs(r1[key] - log1[key]) < 1e-9, ('round 1 does not reproduce the v1 record', key, r1[key], log1[key])
    nz = [c for c in cells1 if original[c] != 0]
    assert len(nz) == 4, nz
    pair('round 1, the 4 scored cells only (no interval is meaningful at n = 4)',
         [original[c] for c in nz], [blind1[c] for c in nz], nz)
    r1_adj = None
    if adjudicated:
        r1_adj = pair('round 1, all 23 cells: against the adjudicated matrix',
                      [current[c] for c in cells1], [blind1[c] for c in cells1], cells1)
    print('round 1 reproduces the stored result: agreement %s, kappa %s, weighted kappa %s'
          % (log1['agreement_raw'], log1['cohen_kappa_unweighted'], log1['cohen_kappa_quadratic_weighted']))

    # ---- round 2: all scored cells, two further blind coders
    anchors = log2['anchor_cells']
    non_anchor = [c for c in cells2 if c not in anchors]
    coders = [k for k in levels if k != 'original']
    assert set(levels) == {'original'} | set(coders) and len(coders) == 2
    print('\nROUND 2 (kappa_recoding_v2.json): all non-zero cells')
    results = {'all_23_cells': {}, 'non_anchor_cells': {'n': len(non_anchor), 'cells': non_anchor}, 'threshold': log2['threshold']}
    pairs = [(c, 'original') for c in coders] + [(coders[0], coders[1])]
    for left, right in pairs:
        a = [levels[left][c] for c in cells2]
        b = [levels[right][c] for c in cells2]
        name = f'{left} against {right}'
        results['all_23_cells'][name] = pair(f'round 2, all 23 cells: {name}', a, b, cells2)
        idx = [cells2.index(c) for c in non_anchor]
        results['non_anchor_cells'][name] = pair(
            f'round 2, the {len(non_anchor)} non-anchor cells: {name}', [a[i] for i in idx], [b[i] for i in idx], non_anchor)
    if adjudicated:
        adj = adjudicated
        results['round_1'] = {'against_original_coding': r1, 'against_adjudicated_matrix': r1_adj}
        results['all_23_cells']['adjudicated against original'] = pair(
            'round 2, all 23 cells: adjudicated levels against the original coding',
            [levels['original'][c] for c in cells2], [adj[c] for c in cells2], cells2)
        for c in coders:
            results['all_23_cells'][f'{c} against adjudicated'] = pair(
                f'round 2, all 23 cells: {c} against the adjudicated levels',
                [levels[c][k] for k in cells2], [adj[k] for k in cells2], cells2)
            idx = [cells2.index(k) for k in non_anchor]
            results['non_anchor_cells'][f'{c} against adjudicated'] = pair(
                f'round 2, the {len(non_anchor)} non-anchor cells: {c} against the adjudicated levels',
                [levels[c][k] for k in non_anchor], [adj[k] for k in non_anchor], non_anchor)
    results['threshold_met'] = {c: (results['non_anchor_cells'][f'{c} against original']['cohen_kappa_unweighted'] or 0) >= log2['threshold']
                                for c in coders}
    print('\nthreshold (unweighted kappa >= %.2f on the non-anchor cells) met:' % log2['threshold'],
          results['threshold_met'])

    if '--write-results' in sys.argv:
        log2['results'] = results
        log2['compute_script'] = 'analysis/kappa_recode_compute.py'
        with open(V2, 'w', encoding='utf-8') as f:
            json.dump(log2, f, ensure_ascii=False, indent=2)
            f.write('\n')
        print('results written to', V2)


if __name__ == '__main__':
    main()
