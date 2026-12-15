"""Check the signed potential group and scan two simultaneous seven-site crossings."""

import argparse
from collections import Counter
from itertools import combinations, permutations

from regina import engine as regina

from census_crossing_triples_above_seven_sites import crossing_triples
from verify_tree_shore_positive_cycles import compose, cycles, inverse, native_table


def orbit_ids(*rotations):
    labels = list(range(len(rotations[0])))
    for rotation in rotations:
        for i, j in enumerate(rotation):
            a, b = labels[i], labels[j]
            if a != b:
                labels = [a if val == b else val for val in labels]
    return labels


def prepare(r, p):
    """Assign one nontrivial potential per non-root red star in each planar component."""
    n = len(r)
    orbits = orbit_ids(r, p)
    pieces = cycles(r)
    o = len(set(orbits))
    count_p = len(cycles(p))
    if count_p + len(pieces) + len(cycles(compose(p, inverse(r)))) != n + 2 * o:
        return None
    seen = set()
    variables = 0
    at = [0] * n
    for part in pieces:
        comp = orbits[part[0]]
        if comp in seen:
            variables += 1
            for i in part:
                at[i] = variables
        seen.add(comp)
    return at, variables, n - count_p - len(pieces) + o


def potential_group(a, q, b, a_data, q_data):
    xs, n_x, _ = a_data
    ts, n_t, _ = q_data
    ts = [x + n_x if x else 0 for x in ts]
    ai = inverse(a)
    group = regina.GroupPresentation(n_x + n_t)
    for part in cycles(b):
        word = regina.GroupExpression()
        for j in part:
            for x in (-ts[j], ts[q[j]], -xs[q[j]], xs[ai[q[j]]]):
                if x:
                    word.addTermLast(abs(x) - 1, 1 if x > 0 else -1)
        group.addRelation(word)
    group.simplify()
    return group


def scan(r, v, crossing_pairs=False):
    n = len(r)
    ps = list(permutations(range(n)))
    digits = tuple(range(n))
    data = {p: prepare(r, p) for p in ps}
    length = {p: n - len(cycles(p)) for p in ps}
    rd = r + tuple(n + i for i in digits)
    vd = tuple(n + i for i in digits) + v
    bs = ps
    if crossing_pairs:
        c = compose(inverse(r), v)
        triples = crossing_triples(c)
        bs = [compose(triples[s], triples[t]) for s, t in combinations(triples, 2)
              if set(s).isdisjoint(t)]
    counts = Counter()
    for a in ps:
        if data[a] is None:
            continue
        av = compose(a, v)
        for b in bs:
            q = compose(av, b)
            if data[q] is None:
                continue
            group = potential_group(a, q, b, data[a], data[q])
            table = native_table(rd, vd, a + tuple(n + i for i in b))
            if not crossing_pairs:
                assert group.abelianisation() == table.homology()
            # Triviality after exact Tietze simplification is a positive certificate.
            if group.countGenerators() == 0:
                sphere = True
            elif not group.abelianisation().isTrivial():
                sphere = False
            else:
                sphere = table.isSphere()
            if not crossing_pairs or sphere:
                assert sphere == table.isSphere()
            if not crossing_pairs:
                u = compose(v, b)
                k = len(set(orbit_ids(a, q, r)))
                l = len(set(orbit_ids(v, b)))
                red_components = len(cycles(r))
                overlap = data[a][1] + data[q][1] + k - red_components
                exterior_planar = len(cycles(v)) + len(cycles(b)) + len(cycles(u)) == n + 2*l
                exterior_tree = len(cycles(u)) == k + l - 1
                if sphere:
                    assert exterior_planar and exterior_tree and overlap < l
                    assert len(set(orbit_ids(r, u))) == k
                if overlap == 0:
                    assert sphere == (exterior_planar and exterior_tree)
                bd = compose(v, inverse(u))
                dual = native_table(rd, tuple(n + i for i in digits) + inverse(v),
                                    q + tuple(n + i for i in bd))
                assert dual.isSphere() == sphere
            counts["two planar residues"] += 1
            counts["spheres"] += sphere
            h = data[a][2] + data[q][2]
            excess = length[a] + length[q] + length[b] - length[v]
            assert not sphere or excess <= 2 * h
            if h == 0:
                counts["forest pairs"] += 1
                assert sphere == (excess == 0)
            if q == digits:
                assert sphere == (length[compose(a, inverse(r))] + length[av] == n-1)
            if q == a:
                assert sphere == (length[a] + length[compose(a, inverse(r))] == length[r])
    print("Sites", n, "restricted B" if crossing_pairs else "all B",
          "raw", len(ps) * len(bs), dict(counts), flush=True)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--crossing-pairs", action="store_true")
    args = cli.parse_args()
    if args.crossing_pairs:
        scan((0, 2, 1, 6, 5, 4, 3), (1, 3, 2, 0, 6, 5, 4), True)
    else:
        scan((1, 0, 2), (0, 2, 1))
        scan((1, 0, 3, 2), (0, 2, 1, 3))
        scan((1, 2, 0, 3), (0, 1, 3, 2))
        scan((1, 0, 3, 2, 4), (0, 2, 1, 4, 3))
