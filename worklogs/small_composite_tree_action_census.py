"""Census of two-tree sphere actions with a genuine block system on the sheets.

Run in Regina Python, e.g. add --full to include primitive actions at that degree.
"""

import argparse
from collections import Counter, defaultdict
from functools import cache
from itertools import permutations, product
from math import comb, factorial, prod

from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


@cache
def cycle_count(word):
    seen = set()
    count = 0
    for point in range(len(word)):
        if point not in seen:
            count += 1
            while point not in seen:
                seen.add(point)
                point = word[point]
    return count


def rotate(word, shift):
    n = len(word)
    return tuple((word[(i - shift) % n] + shift) % n for i in range(n))


def quotient(word, d):
    on_blocks = tuple(word[i] % d for i in range(d))
    if all(y % d == on_blocks[i % d] for i, y in enumerate(word)):
        return on_blocks
    return None


def block_permutations(n, d):
    e = n // d
    inside = list(permutations(range(e)))
    for outside in permutations(range(d)):
        for rows in product(inside, repeat=d):
            yield tuple(outside[i % d] + d * rows[i % d][i // d] for i in range(n))


@cache
def sphere_at_base(r, t):
    d = len(r)
    c = tuple(range(1, d)) + (0,)
    v = compose(c, r)
    assert cycle_count(r) + cycle_count(v) == d + 1
    assert cycle_count(compose(compose(r, t), inverse(compose(t, v)))) == 1
    return native_table(r, v, t).isSphere()


def star_profiles(word, d):
    base_cycles = cycles(quotient(word, d))
    vertices = {i: j for j, orbit in enumerate(base_cycles) for i in orbit}
    profiles = [[] for _ in base_cycles]
    for orbit in cycles(word):
        j = vertices[orbit[0] % d]
        profiles[j].append(len(orbit) // len(base_cycles[j]))
    return profiles


def check_formulas(n, d):
    e = n // d
    words = list(block_permutations(n, d))
    c = tuple(range(1, n)) + (0,)
    base_c = tuple(range(1, d)) + (0,)
    counts = Counter()
    checked = 0
    for r in words:
        v = compose(c, r)
        if cycle_count(r) + cycle_count(v) != n + 1:
            continue
        parent = quotient(r, d)
        counts[parent] += 1
        profiles = star_profiles(r, d) + star_profiles(v, d)
        expected = e ** (d - 1) * prod(factorial(len(a)-1) * prod(a) for a in profiles)
        by_transport = Counter()
        for t in words:
            if cycle_count(compose(compose(r, t), inverse(compose(t, v)))) == 1:
                by_transport[quotient(t, d)] += 1
        pv = compose(base_c, parent)
        parent_transports = {b for b in permutations(range(d))
                             if cycle_count(compose(compose(parent,b),inverse(compose(b,pv)))) == 1}
        assert set(by_transport) == parent_transports
        assert set(by_transport.values()) == {expected}
        checked += len(by_transport)
    assert len(counts) == comb(2*d,d)//(d+1)
    assert set(counts.values()) == {comb((d+1)*e,e-1)//e}
    print(n, d, 'verified black and white lift counts', checked, flush=True)


def positive_sphere_verdict(words):
    """Return a proved verdict or None when both short certificates fail."""
    rows = [sum(1 << i for i in cycle) for word in words for cycle in cycles(word)]
    remaining = (1 << len(words[0])) - 1
    while remaining:
        previous = remaining
        for row in rows:
            reduced = remaining & row
            if reduced and reduced & (reduced - 1) == 0:
                remaining ^= reduced
        if remaining == previous:
            break
    if not remaining:
        return True
    basis = {}
    for row in rows:
        while row:
            pivot = row.bit_length() - 1
            if pivot not in basis:
                basis[pivot] = row
                break
            row ^= basis[pivot]
    if len(basis) < len(words[0]):
        return False
    return None


def check_star_parents(d, e):
    n = d * e
    c = tuple(range(1, n)) + (0,)
    r = tuple((i-d) % n if i % d == d-1 else i for i in range(n))
    v = compose(c, r)
    identity = tuple(range(d))
    counts = Counter()
    for t in block_permutations(n, d):
        parent = quotient(t, d)
        if sphere_at_base(identity, parent):
            counts[parent] += bool(native_table(r, v, t).isSphere())
    assert len(counts) == comb(2*d, d) // (d+1)
    assert len(set(counts.values())) == 1
    print(n, d, 'star spheres per spherical parent', next(iter(counts.values())), flush=True)


def census(n, full, named_only=False):
    divisors = [d for d in range(2, n) if n % d == 0]
    c = tuple(range(1, n)) + (0,)
    partition = defaultdict(set)
    if full:
        for word in permutations(range(n)):
            partition[word] = {d for d in divisors if quotient(word, d) is not None}
    else:
        for d in divisors:
            for word in block_permutations(n, d):
                partition[word].add(d)
    by_d = {d: {word for word, ds in partition.items() if d in ds} for d in divisors}
    roots = [r for r in partition if cycle_count(r) + cycle_count(compose(c, r)) == n + 1]
    if full:
        assert len(roots) == comb(2*n, n) // (n + 1)
    consumed = set()
    stats = defaultdict(Counter)
    signatures = defaultdict(set)
    base_check = Counter()
    best_templates = {}
    for r in roots:
        if r in consumed:
            continue
        r_orbit = {rotate(r, j) for j in range(n)}
        consumed.update(r_orbit)
        stabilizer = [j for j in range(n) if rotate(r, j) == r]
        v = compose(c, r)
        pool = partition.keys() if full else set().union(*(by_d[d] for d in partition[r]))
        considered = set()
        local = Counter()
        for t in pool:
            if t in considered:
                continue
            t_orbit = {rotate(t, j) for j in stabilizer}
            considered.update(t_orbit)
            tv = compose(t, v)
            white_face = compose(compose(r, t), inverse(tv))
            if cycle_count(white_face) != 1:
                continue
            ds = tuple(sorted(partition[r] & partition[t]))
            assert full or ds
            weight = len(r_orbit) * len(t_orbit)
            row = stats[ds]
            row['classes'] += 1
            row['rooted'] += weight
            record = None
            words = (t, tv, compose(t, inverse(r)), compose(t, c))
            verdict = positive_sphere_verdict(words) if named_only else None
            if verdict is None:
                record = native_table(r, v, t)
                verdict = record.isSphere()
            if not verdict:
                continue
            row['spheres'] += 1
            if ds:
                local['successes'] += len(t_orbit)
            row['rooted_spheres'] += weight
            if not named_only:
                signatures[ds].add(record.isoSig())
            g = (n+1-cycle_count(t)-cycle_count(compose(t,c)))//2
            h = (n+1-cycle_count(tv)-cycle_count(compose(t,inverse(r))))//2
            if g and h:
                row['both_positive'] += 1
                if ds:
                    local['high genus'] += len(t_orbit)
            for d in ds:
                answer = sphere_at_base(quotient(r,d),quotient(t,d))
                base_check[(d, bool(answer))] += 1
        for quantity,value in local.items():
            if quantity not in best_templates or value > best_templates[quantity][0]:
                best_templates[quantity] = value, min(r_orbit)
    for ds in sorted(stats):
        print(n, ds, dict(stats[ds]), 'unmarked',
              None if named_only else len(signatures[ds]), flush=True)
    print(n,'largest fixed templates',best_templates,flush=True)
    print(n,'quotient of sphere classes',dict(sorted(base_check.items())),flush=True)
    if not named_only:
        print(n, 'union unmarked', len(set().union(*signatures.values())), flush=True)
    cycle_count.cache_clear()


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('degrees', type=int, nargs='+')
    cli.add_argument('--full', action='store_true')
    cli.add_argument('--named-only', action='store_true',
                     help='use positive-word certificates and skip unmarked signatures')
    cli.add_argument('--verify-formulas', action='store_true',
                     help='check both lift formulas directly before the census')
    cli.add_argument('--star-parents', action='store_true',
                     help='check constancy over spherical parents of a single ramified star')
    args = cli.parse_args()
    for degree in args.degrees:
        if args.star_parents:
            for d in range(2, degree):
                if degree % d == 0:
                    check_star_parents(d, degree//d)
        if args.verify_formulas:
            for d in range(2, degree):
                if degree % d == 0:
                    check_formulas(degree,d)
        census(degree, args.full, args.named_only)
