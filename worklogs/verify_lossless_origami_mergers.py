"""Verify the intrinsic inverse for single-circuit origami stabilizations.

    PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_lossless_origami_mergers.py

An edge label s joins the cycles of xy containing y^{-1}s and s. In the
compose convention used here, following y and then x is compose(x, y).
Pass --pure-census 5 --unmarked for the pure-triple sphere census through
fifteen sheets, including native recognition and isomorphism signatures.
"""

import argparse
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
from random import Random

from verify_alternating_johansson_pairs import compose, cycles, inverse
from verify_edge_orbit_sphere_registration import triangulation
from verify_origami_johansson_lifts import (
    action_key,
    face_table,
    orbit_count,
    quotient_group,
)


def trees(x, y):
    contours = cycles(compose(x, y))
    node = {s: i for i, row in enumerate(contours) for s in row}
    edges = {
        y[s]: (node[s], node[y[s]]) for s in range(len(y)) if node[s] != node[y[s]]
    }
    for sites in combinations(edges, len(contours) - 1):
        components = list(range(len(contours)))
        for s in sites:
            a, b = (components[v] for v in edges[s])
            if a == b:
                break
            components = [a if v == b else v for v in components]
        else:
            yield sites


def merge(x, y, sites):
    for s in sites:
        old_contours = len(cycles(compose(x, y)))
        t = y[s]
        a, b, c = range(len(x), len(x) + 3)
        new_x = list(x) + [a, x[s], x[t]]
        new_x[s], new_x[t] = b, c
        x, y = tuple(new_x), y + (b, c, a)
        assert len(cycles(compose(x, y))) == old_contours - 1
    assert len(cycles(compose(x, y))) == 1
    return x, y


def decode(x, y):
    """Use only the final pair. Retain the surviving labels for comparison."""
    removed, records = set(), []
    for a in range(len(x)):
        if x[a] != a:
            continue
        b, c = y[a], y[y[a]]
        assert y[c] == a and len({a, b, c}) == 3 and x[b] != b and x[c] != c
        records.append((b, c))
        removed.update((a, b, c))

    def skip(p, s):
        s = p[s]
        while s in removed:
            s = p[s]
        return s

    old = sorted(set(range(len(x))) - removed)
    old_x = {s: skip(x, s) for s in old}
    old_y = {s: y[s] for s in old}
    back = inverse(x)
    sites = set()
    for b, c in records:
        s, t = skip(back, b), skip(back, c)
        assert s not in sites and old_y[s] == t
        sites.add(s)
    return old_x, old_y, sites


def check_roundtrip(x, y, sites, rename):
    final_x, final_y = merge(x, y, sites)
    undo = inverse(rename)
    recovered_x, recovered_y, recovered_sites = decode(
        compose(rename, compose(final_x, undo)), compose(rename, compose(final_y, undo))
    )
    old = range(len(x))
    assert recovered_x == {rename[s]: rename[x[s]] for s in old}
    assert recovered_y == {rename[s]: rename[y[s]] for s in old}
    assert recovered_sites == {rename[s] for s in sites}
    return action_key(final_x, final_y)


def check_trees():
    # One vertical table per cycle type through six letters. Take all
    # horizontal permutations without singleton sites; keep unrooted pairs.
    verticals = (
        (1, 0),
        (1, 2, 0),
        (1, 0, 3, 2),
        (1, 0, 3, 4, 2),
        (1, 0, 3, 2, 5, 4),
        (1, 2, 0, 4, 5, 3),
    )
    rng = Random(716)
    n_pairs = n_trees = shared = 0
    for y in verticals:
        seen = set()
        for x in permutations(range(len(y))):
            if any(i == j for i, j in enumerate(x)) or orbit_count(x, y) != 1:
                continue
            key = action_key(x, y)
            if key in seen:
                continue
            seen.add(key)
            n_pairs += 1
            q = len(cycles(compose(x, y))) - 1
            choices = list(trees(x, y))
            assert len(choices) ** 2 >= 3**q
            outcomes = set()
            for sites in choices:
                n_trees += 1
                shared += any(y[s] in sites for s in sites)
                rename = list(range(len(x) + 3 * q))
                rng.shuffle(rename)
                outcomes.add(check_roundtrip(x, y, sites, rename))
                if len(sites) > 1:
                    check_roundtrip(x, y, tuple(reversed(sites)), rename)
            assert len(outcomes) * len(x) >= len(choices)
    assert shared > 0
    print(
        f"{n_pairs} unrooted pairs, {n_trees} spanning trees, {shared} trees sharing endpoints"
    )


def check_native():
    fixtures = (
        ((1, 2, 0), (2, 0, 1), (0, 1), False),
        ((2, 3, 0, 1), (1, 0, 3, 2), (1,), True),
        ((2, 3, 4, 1, 0), (1, 0, 3, 4, 2), (3, 4), True),
    )
    for x, y, sites, sphere in fixtures:
        before = face_table(x, y)
        assert set(sites) in map(set, trees(x, y))
        new_x, new_y = merge(x, y, sites)
        after = face_table(new_x, new_y)
        assert before.isValid() and after.isValid()
        assert before.size() == 24 * len(x) and after.size() == 24 * len(new_x)
        assert before.homology() == after.homology()
        assert before.isSphere() == after.isSphere() == sphere
        print(
            f"Native {len(x)}→{len(new_x)} sheets, sphere={sphere}, H1={before.homology()}"
        )


def triple_tables(d):
    table = list(range(d))

    def extend(free):
        if not free:
            yield tuple(table)
            return
        s, *rest = free
        for a, b in combinations(rest, 2):
            remaining = [i for i in rest if i != a and i != b]
            for t, u in ((a, b), (b, a)):
                table[s], table[t], table[u] = t, u, s
                yield from extend(remaining)

    yield from extend(list(range(d)))


def phase_tables(n):
    # Given the first two bijections, y^3=1 forces the third.
    d = 3 * n
    for first in permutations(range(n)):
        for second in permutations(range(n)):
            y = [None] * d
            for i in range(n):
                a, b, c = 3 * i, 3 * first[i] + 1, 3 * second[first[i]] + 2
                y[a], y[b], y[c] = b, c, a
            yield tuple(y)


def cyclic_orbit_size(y):
    word = tuple((v - i) % len(y) for i, v in enumerate(y))
    rotations = {word[k:] + word[:k] for k in range(len(y))}
    return len(rotations) if word == min(rotations) else 0


def raw_phase_check(n):
    # For a violating site i, gamma^i followed by y and gamma^(-y[i])
    # is a closed walk with exponent sum i+1-y[i] nonzero modulo three.
    # Every x-, y- and commutator return has y-exponent zero modulo three.
    d = 3 * n
    allowed = set()
    totals = Counter()
    for y in triple_tables(d):
        orbit = cyclic_orbit_size(y)
        if not orbit:
            continue
        x = tuple((i + 1) % d for i in inverse(y))
        genus = (d + 1 - n - len(cycles(x))) // 2
        totals[genus] += orbit
        if all((v - i) % 3 == 1 for i, v in enumerate(y)):
            allowed.add(y)
        elif local_spheres(x, y) and local_spheres(y, x):
            assert not quotient_group(x, y).abelianisation().isTrivial()
    assert sum(totals.values()) == factorial(d) // (3**n * factorial(n))
    return allowed, totals


def unsieved_named_counts(n):
    """Full-cycle character formula for sum_y t^c(gamma y^-1), y of type 3^n.

    Only hooks (d-r,1^r) survive at the full cycle, with sign (-1)^r.
    Their 3^n character coefficients are those of (1+z^3)^n/(1+z).
    The central sum of t^c(pi) acts on a hook by its content product.
    """
    d = 3 * n
    total = [0] * (d + 1)
    character = 0
    for r in range(d):
        character = (comb(n, r // 3) if r % 3 == 0 else 0) - character
        product = [1]
        for content in range(-r, d - r):
            next_product = [0] * (len(product) + 1)
            for i, coefficient in enumerate(product):
                next_product[i] += content * coefficient
                next_product[i + 1] += coefficient
            product = next_product
        for i, coefficient in enumerate(product):
            total[i] += (-1) ** r * character * coefficient
    denominator = 3**n * factorial(n)
    assert all(v % denominator == 0 for v in total)
    counts = {g: total[2 * n + 1 - 2 * g] // denominator for g in range(n + 1)}
    assert sum(counts.values()) == factorial(d) // denominator
    return counts


def local_spheres(p, q):
    # The components cut along the p-centres and capped have these Euler
    # characteristics in total. They bound the compression manifold;
    # its simple connectivity forces every such orientable boundary to be spherical.
    h = compose(q, compose(p, inverse(q)))
    chi = 2 * len(cycles(p)) + len(cycles(compose(inverse(h), p))) - len(p)
    return chi == 2 * orbit_count(p, h)


def colour_matchings(x, y):
    """Read the four face matchings from the contour phases and y-orbit columns."""
    n = len(x) // 3
    layers = [tuple(range(0, 3 * n, 3))]
    for _ in range(2):
        layers.append(tuple(y[s] for s in layers[-1]))
    maps = [tuple(range(n))]
    for phase, layer in enumerate(layers):
        column = {s: i for i, s in enumerate(layer)}
        assert all(s % 3 == phase for s in layer)
        maps.append(tuple(column[x[s]] for s in layer))
    return maps


def coloured_table(x, y):
    return triangulation(colour_matchings(x, y))


def crossing_factors(y):
    """Restrict y to each component of the crossing graph, in contour order."""
    triples = [sorted(c) for c in cycles(y)]
    neighbours = [set() for _ in triples]
    for i, (a, b, c) in enumerate(triples):
        for j in range(i):
            # Two triples alternate somewhere iff one meets distinct
            # complementary arcs of the other on the contour circle.
            arcs = {0 if a < p < b else 1 if b < p < c else 2 for p in triples[j]}
            if len(arcs) > 1:
                neighbours[i].add(j)
                neighbours[j].add(i)
    remaining = set(range(len(triples)))
    while remaining:
        queue = [remaining.pop()]
        for i in queue:
            new = neighbours[i] & remaining
            queue.extend(new)
            remaining -= new
        sites = sorted(s for i in queue for s in triples[i])
        names = {s: j for j, s in enumerate(sites)}
        yield tuple(names[y[s]] for s in sites)


def check_crossing_factor_spheres():
    """Independently recognize whole and restricted coloured tables, before any H1 sieve."""
    results = {}

    def native(y):
        if y not in results:
            x = tuple((i + 1) % len(y) for i in inverse(y))
            results[y] = coloured_table(x, y).isSphere()
        return results[y]

    checks = Counter()
    for n in range(2, 6):
        for y in phase_tables(n):
            if not cyclic_orbit_size(y):
                continue
            factors = tuple(crossing_factors(y))
            if len(factors) < 2:
                continue
            answers = tuple(native(f) for f in factors)
            assert native(y) == all(answers)
            checks[all(answers), any(answers)] += 1
    assert checks[False, True] and checks[True, True]
    return checks


def check_growth_certificate(connected):
    def critical(t):
        return (
            sum((3 * i - 1) * count * t**i for i, count in enumerate(connected, 1)) - 1
        )

    lo, hi = Fraction(10081142, 10**8), Fraction(10081143, 10**8)
    assert critical(lo) < 0 < critical(hi)
    base = 1 + sum(count * lo**i for i, count in enumerate(connected, 1))
    assert base**3 / hi > Fraction(157805, 10000)


def pure_census(through, unmarked, small_only=False, start=1):
    print(
        "triples genus phase_named phase_orbits locally_planar_orbits H1_zero_orbits sphere_named sphere_orbits unmarked_2n unmarked_72n"
    )
    connected_counts = {}
    for n in range(start, through + 1):
        d = 3 * n
        counts = defaultdict(Counter)
        signatures = defaultdict(set)
        small_signatures = defaultdict(set)
        native_sphere = {}
        found = set()
        for y in phase_tables(n):
            orbit = cyclic_orbit_size(y)
            if not orbit:
                continue
            if n <= 4:
                found.add(y)
            x = tuple((i + 1) % d for i in inverse(y))
            genus, remainder = divmod(d + 1 - n - len(cycles(x)), 2)
            assert genus >= 0 and not remainder
            row = counts[genus]
            row["named"] += orbit
            row["orbits"] += 1
            if not (local_spheres(x, y) and local_spheres(y, x)):
                continue
            row["local"] += 1
            group = quotient_group(x, y)
            if not group.abelianisation().isTrivial():
                continue
            row["H1"] += 1
            table = None
            if small_only and not unmarked:
                small = coloured_table(x, y)
                assert small.size() == 2 * n
                sig = small.isoSig()
                if sig not in native_sphere:
                    native_sphere[sig] = small.isSphere()
                if not native_sphere[sig]:
                    continue
                small_signatures[genus].add(sig)
            else:
                group.simplify()
                if group.countGenerators():
                    table = face_table(x, y)
                    if not table.isSphere():
                        continue
            row["spheres"] += orbit
            row["sphere_orbits"] += 1
            if len(tuple(crossing_factors(y))) == 1:
                row["connected"] += orbit
            if unmarked:
                small = coloured_table(x, y)
                assert small.size() == 2 * n and small.isSphere()
                small_signatures[genus].add(small.isoSig())
                if table is None:
                    table = face_table(x, y)
                assert table.isSphere()
                signatures[genus].add(table.isoSig())
        assert sum(row["named"] for row in counts.values()) == factorial(n) ** 2
        unsieved = unsieved_named_counts(n)
        if n <= 4:
            allowed, totals = raw_phase_check(n)
            assert allowed == found and totals == unsieved
        print(f"{n} triples: unsieved named tables by genus {unsieved}")
        assert (
            counts[0]["named"] == counts[0]["spheres"] == comb(3 * n, n) // (2 * n + 1)
        )
        assert counts[n - 1]["spheres"] == int(n % 3 != 0)
        for genus in range(n + 1):
            row = counts[genus]
            fields = ("named", "orbits", "local", "H1", "spheres", "sphere_orbits")
            small_count = (
                len(small_signatures[genus]) if unmarked or small_only else "-"
            )
            large_count = len(signatures[genus]) if unmarked else "-"
            print(
                n,
                genus,
                *(row[k] for k in fields),
                small_count,
                large_count,
                flush=True,
            )
        connected_counts[n] = sum(row["connected"] for row in counts.values())
        print(
            f"{n} triples: {connected_counts[n]} named spheres with connected crossing graph",
            flush=True,
        )
        if unmarked or small_only:
            print(
                f"{n} triples: {len(set.union(*small_signatures.values()))} distinct 2n-tetrahedron sphere triangulations across all genera",
                flush=True,
            )
        if unmarked:
            print(
                f"{n} triples: {len(set.union(*signatures.values()))} distinct 72n-tetrahedron sphere triangulations across all genera",
                flush=True,
            )
    if start == 1 and through >= 6:
        first_six = [connected_counts[n] for n in range(1, 7)]
        assert first_six == [1, 1, 12, 85, 1534, 18438]
        check_growth_certificate(first_six)
        print(
            "Six-coefficient growth bound exceeds 15.7805 by rational interval arithmetic."
        )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    degrees = parser.add_mutually_exclusive_group()
    degrees.add_argument(
        "--pure-census",
        type=int,
        metavar="TRIPLES",
        help="exhaust one-contour pure triples up to this size",
    )
    degrees.add_argument(
        "--pure-degree",
        type=int,
        metavar="TRIPLES",
        help="exhaust just this single number of triples",
    )
    parser.add_argument(
        "--unmarked",
        action="store_true",
        help="also recognize and take the isomorphism signature of every sphere orbit",
    )
    parser.add_argument(
        "--unmarked-small",
        action="store_true",
        help="recognize and sign only the 2n-tetrahedron realizations",
    )
    parser.add_argument(
        "--check-crossing-factors",
        action="store_true",
        help="compare native spheres for crossing components through five triples",
    )
    args = parser.parse_args()
    if args.check_crossing_factors:
        print(
            f"Native multi-component checks by (all spheres, any sphere): {dict(check_crossing_factor_spheres())}"
        )
    if args.pure_degree is not None:
        pure_census(
            args.pure_degree, args.unmarked, args.unmarked_small, start=args.pure_degree
        )
    elif args.pure_census is None and not args.check_crossing_factors:
        check_trees()
        check_native()
    elif args.pure_census is not None:
        pure_census(args.pure_census, args.unmarked, args.unmarked_small)
