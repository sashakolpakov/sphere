#!/usr/bin/env python3
"""Exact square-root subgroup census over the saved Euler support census.

No manifold gluing search is performed.  The exceptional roots are
enumerated from their quotient block systems, then deduplicated.  Small
degrees are independently checked with exact permutation-group orders.

PYTHONPATH=/tmp/tetra-regina-runtime /Users/sasha/.venvs/global/bin/python \
  worklogs/verify_square_root_subgroup_census.py
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
import hashlib
from itertools import permutations, product
import json
from math import factorial, prod
from pathlib import Path
import time

try:
    from regina import engine as regina
except ImportError:
    import regina


HERE = Path(__file__).resolve().parent


def matchings(size):
    """Every numbered fixed-point-free involution, as its image tuple."""
    mate = [-1] * size
    def visit():
        try:
            first = mate.index(-1)
        except ValueError:
            yield tuple(mate)
            return
        for second in range(first + 1, size):
            if mate[second] == -1:
                mate[first], mate[second] = second, first
                yield from visit()
                mate[first] = mate[second] = -1
    yield from visit()


def signed_roots(tau):
    pairs = [(i, j) for i, j in enumerate(tau) if i < j]
    for choices in product((0, 1), repeat=len(pairs)):
        mask = 0
        for (i, j), bit in zip(pairs, choices):
            mask |= 1 << (i if bit else j)
        yield mask


def root_permutation(tau, mask):
    # y(2i+e)=2*tau(i)+(e xor f_i), with f_i != f_tau(i).
    return [2 * tau[i] + (side ^ ((mask >> i) & 1))
            for i in range(len(tau)) for side in (0, 1)]


def bad_divisors(stations):
    return [b for b in range(2, stations, 2) if stations % b == 0]


def block_criterion(tau, mask):
    """Check the stated condition directly, independently of generation."""
    m = len(tau)
    answer = []
    for b in bad_divisors(m):
        quotient = [tau[i] % b for i in range(b)]
        if any(quotient[i] == i or quotient[quotient[i]] != i for i in range(b)):
            continue
        if all(tau[i] % b == quotient[i % b] and
               ((mask >> i) & 1) == ((mask >> (i % b)) & 1)
               for i in range(m)):
            answer.append(b)
    return answer


def exceptional_roots(stations):
    """Generate all quotient matchings, independent lift bijections/signs."""
    masks_by_matching = defaultdict(set)
    counts_by_divisor = {}
    for b in bad_divisors(stations):
        sheets = stations // b
        bijections = list(permutations(range(sheets)))
        generated = 0
        for quotient in matchings(b):
            pairs = [(i, j) for i, j in enumerate(quotient) if i < j]
            for lifts in product(bijections, repeat=len(pairs)):
                tau = [-1] * stations
                for (i, j), bijection in zip(pairs, lifts):
                    for sheet, target in enumerate(bijection):
                        left, right = i + b * sheet, j + b * target
                        tau[left], tau[right] = right, left
                tau = bytes(tau)
                for bits in product((0, 1), repeat=len(pairs)):
                    mask = 0
                    for (i, j), bit in zip(pairs, bits):
                        residue = i if bit else j
                        for station in range(residue, stations, b):
                            mask |= 1 << station
                    masks_by_matching[tau].add(mask)
                    generated += 1
        expected = prod(range(1, b, 2)) * factorial(sheets)**(b // 2) * 2**(b // 2)
        assert generated == expected
        counts_by_divisor[b] = generated
    return masks_by_matching, counts_by_divisor


def facet_pairing(tau):
    """The quartic quotient of the cyclic station order by tau.

    In the earlier visit, facets 0/1 are incoming/outgoing; in the later
    visit they are facets 2/3. Each cyclic step joins outgoing to incoming.
    """
    m, n = len(tau), len(tau) // 2
    incoming, outgoing = [None] * m, [None] * m
    chamber = 0
    for first, second in enumerate(tau):
        if first < second:
            incoming[first], outgoing[first] = 4 * chamber, 4 * chamber + 1
            incoming[second], outgoing[second] = 4 * chamber + 2, 4 * chamber + 3
            chamber += 1
    assert chamber == n
    mates = [-1] * (4 * n)
    for station in range(m):
        left, right = outgoing[station], incoming[(station + 1) % m]
        mates[left], mates[right] = right, left
    assert all(mates[mates[i]] == i and mates[i] != i for i in range(4 * n))
    text = ' '.join(str(x) for mate in mates for x in divmod(mate, 4))
    pairing = regina.FacetPairing3.fromTextRep(text)
    canonical, _ = pairing.canonical()
    return canonical.textRep()


def rotate_root(tau, mask, shift):
    m = len(tau)
    new_tau = bytes((tau[(i - shift) % m] + shift) % m for i in range(m))
    new_mask = sum(((mask >> ((i - shift) % m)) & 1) << i for i in range(m))
    return new_tau, new_mask


def small_group_checks(max_n):
    from sympy.combinatorics import Permutation, PermutationGroup
    results = []
    for n in range(1, max_n + 1):
        m, d = 2 * n, 4 * n
        generated, by_divisor = exceptional_roots(m)
        generated_set = {(tau, mask) for tau, masks in generated.items() for mask in masks}
        observed_bad = set()
        group_orders = Counter()
        full_orbit_representatives = set()
        matching_graph_masses = Counter()
        for tau_tuple in matchings(m):
            tau = bytes(tau_tuple)
            matching_graph_masses[facet_pairing(tau)] += 1
            for mask in signed_roots(tau):
                y = root_permutation(tau, mask)
                assert all(y[y[i]] == (i ^ 1) for i in range(d))
                group = PermutationGroup(Permutation(list(range(1, d)) + [0]), Permutation(y))
                order = int(group.order())
                primitive = bool(group.is_primitive(randomized=False))
                criterion = bool(block_criterion(tau, mask))
                assert primitive == (not criterion)
                assert (order == factorial(d)) == primitive
                group_orders[order] += 1
                if criterion:
                    observed_bad.add((tau, mask))
                else:
                    orbit = {rotate_root(tau, mask, shift) for shift in range(m)}
                    assert len(orbit) == m
                    full_orbit_representatives.add(min(orbit))
        assert observed_bad == generated_set
        total = prod(range(1, m, 2)) * 2**n
        assert sum(group_orders.values()) == total
        assert len(full_orbit_representatives) == (total-len(observed_bad)) // m
        # Independent consistency check of the station-to-quartic decoder.
        from audit_euler_matching_support import union_find_euler_count
        for text, count in matching_graph_masses.items():
            pairing = regina.FacetPairing3.fromTextRep(text)
            mates = [4*pairing.dest(v,f).simp + pairing.dest(v,f).facet
                     for v in range(n) for f in range(4)]
            e = union_find_euler_count(mates)
            assert Fraction(4*n*e, len(pairing.findAutomorphisms())) == count
        row = {'N':n, 'degree':d, 'signed_roots':total,
               'exceptional_roots':len(observed_bad),
               'symmetric_subgroup_classes':len(full_orbit_representatives),
               'group_order_histogram':dict(sorted(group_orders.items())),
               'quotient_counts_before_union':by_divisor,
               'actual_group_primitive_and_order_checks':total,
               'rotation_orbits_checked_directly':True,
               'quartic_matching_mass_checked':True}
        print(json.dumps({'small_check':row}), flush=True)
        results.append(row)
    return results


def census(prefix, output, max_small_n):
    started = time.monotonic()
    metadata_path = prefix.with_name(prefix.name+'-pairings.json')
    checkpoint_path = prefix.with_name(prefix.name+'-checkpoints.jsonl')
    metadata_bytes, checkpoint_bytes = metadata_path.read_bytes(), checkpoint_path.read_bytes()
    metadata = json.loads(metadata_bytes)
    records = [json.loads(line) for line in checkpoint_bytes.splitlines()]
    n, m = metadata['N'], 2*metadata['N']
    assert len(records) == metadata['canonical_pairings']
    done = {row['pairing']:row for row in records}
    assert len(done) == len(records)
    by_key = {}
    for row in metadata['pairings']:
        result = done[row['pairing']]
        assert result['graph_sha256'] == row['sha256']
        assert result['matching_mass'] == row['matching_mass']
        assert result['status'] in ('supported', 'exhausted')
        assert result['search_returned_normally'] == (result['status']=='exhausted')
        by_key[row['text_rep']] = (row['pairing'], result['status']=='supported')
    total_matching = prod(range(1,m,2))
    supported_matching = sum(row['matching_mass'] for row in records if row['status']=='supported')
    assert sum(row['matching_mass'] for row in records) == total_matching
    checks = small_group_checks(max_small_n)
    exceptions, by_divisor = exceptional_roots(m)
    print(json.dumps({'exceptional_matching_count':len(exceptions),
                      'exceptional_roots':sum(map(len,exceptions.values())),
                      'quotient_counts_before_union':by_divisor}), flush=True)
    counts = Counter()
    overlap_histogram = Counter()
    masks_histogram = Counter()
    for index, (tau, masks) in enumerate(exceptions.items()):
        key = facet_pairing(tau)
        pairing_index, supported = by_key[key]
        counts[pairing_index] += len(masks)
        masks_histogram[len(masks)] += 1
        for mask in masks:
            divisors = block_criterion(tau, mask)
            assert divisors
            overlap_histogram[','.join(map(str,divisors))] += 1
        if (index+1) % 10000 == 0:
            print(json.dumps({'classified_exceptional_matchings':index+1,
                              'seconds':time.monotonic()-started}), flush=True)
    bad_all = sum(counts.values())
    bad_supported = sum(count for i,count in counts.items() if done[i]['status']=='supported')
    all_roots, supported_roots = total_matching * 2**n, supported_matching * 2**n
    symmetric_all, symmetric_supported = all_roots-bad_all, supported_roots-bad_supported
    assert symmetric_all % m == symmetric_supported % m == 0
    for row in metadata['pairings']:
        # Rotation preserves the individual unlabelled quartic support,
        # so freeness must hold within every support, not just in total.
        assert (row['matching_mass']*2**n-counts[row['pairing']]) % m == 0
    per_negative = [{'pairing':row['pairing'], 'matching_mass':row['matching_mass'],
                     'signed_roots':row['matching_mass']*2**n,
                     'exceptional_roots':counts[row['pairing']],
                     'symmetric_roots':row['matching_mass']*2**n-counts[row['pairing']]}
                    for row in sorted(records,key=lambda r:r['pairing']) if row['status']=='exhausted']
    assert all(row['symmetric_roots'] % m == 0 for row in per_negative)
    result = {
        'N':n, 'stations':m, 'degree':2*m, 'regina':regina.versionString(),
        'metadata_sha256':hashlib.sha256(metadata_bytes).hexdigest(),
        'checkpoint_sha256':hashlib.sha256(checkpoint_bytes).hexdigest(),
        'matching_sources':total_matching,
        'sphere_supported_matching_sources':supported_matching,
        'signed_roots':all_roots,
        'sphere_supported_signed_roots':supported_roots,
        'exceptional_matchings':len(exceptions),
        'exceptional_roots':bad_all,
        'sphere_supported_exceptional_roots':bad_supported,
        'sphere_unsupported_exceptional_roots':bad_all-bad_supported,
        'symmetric_roots':symmetric_all,
        'sphere_supported_symmetric_roots':symmetric_supported,
        'symmetric_subgroup_classes':symmetric_all//m,
        'sphere_supported_symmetric_subgroup_classes':symmetric_supported//m,
        'sphere_supported_fraction_among_symmetric_classes':str(Fraction(symmetric_supported,symmetric_all)),
        'quotient_counts_before_union':by_divisor,
        'block_system_overlap_histogram':dict(sorted(overlap_histogram.items())),
        'exceptional_sign_count_per_matching_histogram':dict(sorted(masks_histogram.items())),
        'negative_pairing_details':per_negative,
        'exceptional_root_counts_per_pairing':dict(sorted(counts.items())),
        'small_degree_exact_group_checks':checks,
        'seconds':time.monotonic()-started,
        'scope':'Sphere-supported Euler sources; no claim every root is itself a native sphere table.',
        'method':'Enumerate all exceptional quotient matchings, lift bijections and residue-constant signs; union; classify canonical quartic supports; subtract; divide by stations.'}
    output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({key:result[key] for key in (
        'N','exceptional_roots','sphere_supported_exceptional_roots',
        'symmetric_subgroup_classes','sphere_supported_symmetric_subgroup_classes','seconds')}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--prefix',type=Path,default=HERE/'euler-matching-support-n8')
    parser.add_argument('--output',type=Path,default=HERE/'square-root-subgroup-census-n8.json')
    parser.add_argument('--max-small-n',type=int,default=4)
    args = parser.parse_args()
    census(args.prefix,args.output,args.max_small_n)


if __name__ == '__main__':
    main()
