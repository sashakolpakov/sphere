#!/usr/bin/env python3
"""Exact Euler-ensemble probabilities from the completed sphere census.

No gluing enumeration or manifold recognition is performed. The only
enumeration is Regina's original canonical facet-pairing order and the
3**N local transition choices for each pairing.

Run from any directory with Regina on PYTHONPATH, for example:
  PYTHONPATH=/tmp/tetra-regina-runtime python3 \
    worklogs/euler_sphere_probabilities_from_checkpoints.py
"""
from collections import Counter
from fractions import Fraction
from itertools import product
from math import exp, log, prod
from pathlib import Path
import argparse
import csv
import hashlib
import json

try:
    from regina import engine as regina
except ImportError:
    import regina


ROOT = Path(__file__).resolve().parents[1]
TURNS = ((1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0))


def transition_tables(n):
    return [tuple(4 * v + TURNS[c][f]
                  for v, c in enumerate(choices) for f in range(4))
            for choices in product(range(3), repeat=n)]


def euler_count(mate, turns):
    """A connected union of two involutions has two successor orbits."""
    expected = len(mate) // 2
    result = 0
    for turn in turns:
        at, length = 0, 0
        while True:
            at = mate[turn[at]]
            length += 1
            if at == 0:
                break
        result += length == expected
    return result


def read_completed(n):
    checkpoint = ROOT / f'sphere_census_n{n}_checkpoints.jsonl'
    summary = json.loads((ROOT / f'sphere_census_n{n}_summary.json').read_text())
    assert summary['complete'] and summary['n'] == n
    assert summary['regina'] == regina.versionString(), (
        'Canonical order requires the original Regina version',
        summary['regina'], regina.versionString())
    rows = {}
    for line in checkpoint.read_text().splitlines():
        row = json.loads(line)
        assert row['n'] == n
        old = rows.get(row['pairing'])
        assert old is None or old['counts'] == row['counts']
        rows[row['pairing']] = row
    assert sorted(rows) == list(range(summary['pairings_completed']))
    total = Counter()
    for row in rows.values():
        total.update(row['counts'])
    assert total == Counter(summary['counts'])
    return rows, hashlib.sha256(checkpoint.read_bytes()).hexdigest()


def compute(n):
    rows, digest = read_completed(n)
    turns = transition_tables(n)
    details = []
    matching_mass = Fraction()
    supported_mass = Fraction()
    sphere_mass = Fraction()

    def pairing(faces, autos):
        nonlocal matching_mass, supported_mass, sphere_mass
        index = len(details)
        row = rows[index]
        mate = tuple(4 * faces.dest(v, f).simp + faces.dest(v, f).facet
                     for v in range(n) for f in range(4))
        assert all(mate[mate[i]] == i and mate[i] != i for i in range(4*n))
        e = euler_count(mate, turns)
        assert 2**n <= e <= 3**n
        automorphisms = len(autos)
        mass = Fraction(4 * n * e, automorphisms)
        assert mass.denominator == 1
        counts = row['counts']
        weighted = Fraction(counts.get('rooted_all', 0) * e, 6)
        assert weighted.denominator == 1
        matching_mass += mass
        sphere_mass += weighted
        if counts.get('sphere_all', 0):
            supported_mass += mass
        details.append({
            'N': n, 'pairing': index, 'face_mates': list(mate),
            'pairing_automorphisms': automorphisms, 'euler_transitions': e,
            'matching_mass': int(mass),
            'sphere_all': counts.get('sphere_all', 0),
            'rooted_all': counts.get('rooted_all', 0),
            'sphere_outcomes': int(weighted),
        })

    regina.FacetPairing3.findAllPairings(n, regina.BoolSet(False), 0, pairing)
    assert len(details) == len(rows)
    matchings = prod(range(1, 2*n, 2))
    assert matching_mass == matchings
    assert supported_mass.denominator == sphere_mass.denominator == 1
    completions = 2**(n-1) * 3**(2*n)
    outcomes = matchings * completions
    p = sphere_mass / outcomes
    q = supported_mass / matchings
    assert p <= q <= completions * p
    summary = {
        'N': n, 'pairings': len(details),
        'sphere_types': sum(r['sphere_all'] for r in details),
        'matchings': matchings, 'supported_matchings': int(supported_mass),
        'coherent_completions_per_matching': completions,
        'total_outcomes': outcomes, 'sphere_outcomes': int(sphere_mass),
        'p_exact': str(p), 'q_exact': str(q),
        'p_decimal': float(p), 'q_decimal': float(q),
        'N_p_root': n * exp(log(float(p)) / n),
        'N_q_root': n * exp(log(float(q)) / n),
        'checkpoint_sha256': digest,
    }
    return summary, details


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--max-n', type=int, default=7, choices=range(1, 8))
    parser.add_argument('--output-prefix', type=Path,
                        default=ROOT / 'worklogs' / 'exact-euler-sphere-probabilities-n1-7')
    args = parser.parse_args()
    old = {row['N']: row for row in json.loads(
        (ROOT / 'worklogs' / 'exact-euler-sphere-probability-n123.json').read_text())}
    summaries, details = [], []
    for n in range(1, args.max_n+1):
        summary, records = compute(n)
        if n in old:
            assert summary['sphere_outcomes'] == old[n]['sphere_outcomes']
            assert summary['total_outcomes'] == old[n]['total_outcomes']
            assert summary['p_exact'] == old[n]['sphere_probability']
        summaries.append(summary)
        details.extend(records)
        print(json.dumps(summary), flush=True)
    payload = {'regina': regina.versionString(), 'summaries': summaries,
               'pairings': details,
               'validation': 'All matching masses and N<=3 direct probabilities agree.'}
    args.output_prefix.with_suffix('.json').write_text(json.dumps(payload, indent=2)+'\n')
    with args.output_prefix.with_suffix('.csv').open('w', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(summaries[0]))
        writer.writeheader()
        writer.writerows(summaries)


if __name__ == '__main__':
    main()
