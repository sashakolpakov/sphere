"""Exact finite checks for alternating Johansson sister pairings.

Run: python3 -B worklogs/verify_alternating_johansson_pairs.py
Full degree-12 census: python3 -B worklogs/verify_alternating_johansson_pairs.py --census12
Custom zero-based tables: --a 0,3,1,5,4,2 --b 3,1,0,4,2,5

For a connected planar pair A,B, the parameter curves have successor
R(x)=minus(Ax), R(minus(x))=Bx.  Enumerate involutions I pairing DISTINCT
cycles of P=BA, of equal length and with reversed cyclic order.  Set
theta=B^{-1}I and retain only permutations consisting of 3-cycles.
The independent brute check enumerates theta first instead.

The sister involution s(x)=minus(theta x), s(minus(x))=theta^{-1}x
then reverses R and has no self-sister curve.  All crossings have rotation
(plus-out,minus-out,plus-in,minus-in).  Left coorientations satisfy the
global orientable-realizability test, after reversing the orientation of
one curve of each sister pair.  This is the G-class condition of Vigara,
arXiv:math/0407392, Section 12.  Triple relators are read as three sheet
jumps, with inverse letters on sisters (ibid., Section 14.2).

Only certified trivial diagram groups are called sphere certificates:
cyclic free reduction and gcd-one powers of a single surviving generator
are iterated.  A nonzero homomorphism to Z/2, Z/3 or Z/5 certifies a nonsphere.
All remaining presentations are inconclusive.  The
topological implication uses orientable realizability, the sphere domain,
and the trivial-group filling criterion; this file is a combinatorial
verifier, not a native 3-dimensional reconstruction or an asymptotic count.
Counts distinguish named sister maps, orbits preserving the ordered pair
(A,B), and orbits of the full unoriented diagram on the sphere.  The last
test retains the actual matching of halfedges along each pair of sisters.
"""

import argparse
import json
from collections import Counter
from itertools import permutations
from math import gcd


def permutation(values):
    values = tuple(values)
    if not values or sorted(values) != list(range(len(values))):
        raise ValueError("expected a nonempty permutation of 0,...,n-1")
    return values


def compose(a, b):
    return tuple(a[x] for x in b)


def inverse(a):
    out = [0] * len(a)
    for x, y in enumerate(a):
        out[y] = x
    return tuple(out)


def cycles(a):
    seen, out = set(), []
    for start in range(len(a)):
        if start in seen:
            continue
        row, x = [], start
        while x not in seen:
            seen.add(x)
            row.append(x)
            x = a[x]
        assert x == start
        out.append(tuple(row))
    return out


def transitive(a, b):
    seen, queue = {0}, [0]
    for x in queue:
        for y in (a[x], b[x]):
            if y not in seen:
                seen.add(y)
                queue.append(y)
    return len(seen) == len(a)


def planar(a, b):
    return transitive(a, b) and (
        len(cycles(a)) + len(cycles(b)) + len(cycles(compose(inverse(a), b)))
        == len(a) + 2
    )


def perfect(a):
    return all(y != x and a[y] == x for x, y in enumerate(a))


def diagram_darts(a, b):
    """Crossing rotation and edge matching on the 4n surface halfedges."""
    n = len(a)
    edge = [-1] * (4 * n)
    for x in range(n):
        for first, second in ((4 * x, 4 * a[x] + 3), (4 * x + 1, 4 * b[x] + 2)):
            assert edge[first] == edge[second] == -1
            edge[first], edge[second] = second, first
    rotation = tuple(4 * (x // 4) + (x + 1) % 4 for x in range(4 * n))
    return rotation, tuple(edge)


def dart_faces(a, b):
    rotation, edge = diagram_darts(a, b)
    return len(cycles(compose(rotation, edge)))


def plane_map_code(a, b):
    """Canonical untyped map, and every dart ordering producing that code.

    A connected sphere map is determined by its edge pairing and rotations.
    An isomorphism preserves all local rotations or reverses all of them.
    Trying both orientations and every root allows loops and repeated edges.
    """
    rotation, edge = diagram_darts(a, b)
    best, orderings = None, []
    for turn in (rotation, inverse(rotation)):
        for root in range(len(edge)):
            order, name = [root], {root: 0}
            for dart in order:
                for other in (turn[dart], edge[dart]):
                    if other not in name:
                        name[other] = len(order)
                        order.append(other)
            assert len(order) == len(edge)
            code = tuple((name[turn[x]], name[edge[x]]) for x in order)
            if best is None or code < best:
                best, orderings = code, []
            if code == best:
                orderings.append((order, name))
    return best, orderings


def untyped_sister_code(a, b, theta, orderings):
    """Match both endpoint and tangent direction, including on short curves."""
    ti = inverse(theta)
    lifted = []
    for x in range(len(a)):
        # Each sister reverses the induced curve orientation.  Thus plus-out
        # is paired to minus-in, and minus-out to plus-in.
        lifted.extend((4 * theta[x] + 3, 4 * ti[x] + 2, 4 * theta[x] + 1, 4 * ti[x]))
    _, edge = diagram_darts(a, b)
    assert perfect(lifted) and compose(lifted, edge) == compose(edge, lifted)
    return min(tuple(name[lifted[x]] for x in order) for order, name in orderings)


def three_cycles(n):
    """Every permutation of cycle type 3^(n/3), without repetitions."""
    if n % 3:
        return

    def visit(left, out):
        if not left:
            yield tuple(out)
            return
        x, *rest = left
        for i, y in enumerate(rest):
            for z in rest[i + 1 :]:
                remaining = tuple(w for w in rest if w not in (y, z))
                for u, v in ((y, z), (z, y)):
                    out[x], out[u], out[v] = u, v, x
                    yield from visit(remaining, out)

    yield from visit(tuple(range(n)), [-1] * n)


def reversing_pairings(p):
    """All fixed-point-free reversers pairing distinct P cycles."""
    rows = cycles(p)

    def visit(left, out):
        if not left:
            yield tuple(out)
            return
        first, *rest = left
        c = rows[first]
        for second in rest:
            d = rows[second]
            if len(c) != len(d):
                continue
            for shift in range(len(c)):
                for index, x in enumerate(c):
                    y = d[(shift - index) % len(d)]
                    out[x], out[y] = y, x
                yield from visit(tuple(i for i in rest if i != second), out)

    yield from visit(tuple(range(len(rows))), [-1] * len(p))


def sister_maps(a, b):
    p, bi = compose(b, a), inverse(b)
    for involution in reversing_pairings(p):
        theta = compose(bi, involution)
        if all(len(row) == 3 for row in cycles(theta)):
            assert perfect(compose(b, theta))
            assert perfect(compose(a, inverse(theta)))
            yield theta


def brute_sister_maps(a, b, candidates):
    return {
        theta
        for theta in candidates
        if perfect(compose(b, theta)) and perfect(compose(a, inverse(theta)))
    }


def triangle_words(a, b, theta):
    """Read plus-sheet jumps; independently check the literal R,s model."""
    n = len(a)
    p, involution = compose(b, a), compose(b, theta)
    rows = cycles(p)
    row_of = {x: i for i, row in enumerate(rows) for x in row}
    signed, generator_count = {}, 0
    for i, row in enumerate(rows):
        if i in signed:
            continue
        j = row_of[involution[row[0]]]
        assert i != j and j not in signed
        generator_count += 1
        signed[i], signed[j] = generator_count, -generator_count
    labels = [signed[row_of[x]] for x in range(n)]
    r = tuple(n + a[x] for x in range(n)) + b
    ti = inverse(theta)
    s = tuple(n + theta[x] for x in range(n)) + ti
    assert perfect(s)
    assert compose(s, r) == compose(inverse(r), s)
    literal_rows = cycles(r)
    curve_of = {x: i for i, row in enumerate(literal_rows) for x in row}
    assert len(literal_rows) == 2 * generator_count
    full_labels = tuple(labels) + tuple(labels[b[x]] for x in range(n))
    for row in literal_rows:
        assert len({full_labels[x] for x in row}) == 1
        assert {curve_of[s[x]] for x in row} != {curve_of[row[0]]}
    assert all(full_labels[s[x]] == -full_labels[x] for x in range(2 * n))
    for x in range(n):
        assert {s[x] % n, s[n + x] % n} == {theta[x], ti[x]}
    return generator_count, tuple(
        tuple(labels[x] for x in row) for row in cycles(theta)
    )


def cyclic_reduce(word, killed=frozenset()):
    reduced = []
    for letter in word:
        if abs(letter) in killed:
            continue
        if reduced and reduced[-1] == -letter:
            reduced.pop()
        else:
            reduced.append(letter)
    while len(reduced) > 1 and reduced[0] == -reduced[-1]:
        reduced = reduced[1:-1]
    return tuple(reduced)


def has_prime_quotient(generator_count, words, prime):
    """A nonzero solution of the exponent equations maps onto Z/prime."""
    pivots = {}
    for word in words:
        row = [0] * generator_count
        for letter in word:
            row[abs(letter) - 1] += 1 if letter > 0 else -1
        for i in range(generator_count):
            scale = row[i] % prime
            if not scale:
                continue
            if i not in pivots:
                normalizer = pow(scale, -1, prime)
                pivots[i] = [(x * normalizer) % prime for x in row]
                break
            row = [(x - scale * y) % prime for x, y in zip(row, pivots[i])]
    return len(pivots) < generator_count


def certify_trivial(generator_count, words):
    """A sufficient group proof; incomplete simplification is inconclusive."""
    killed, rounds = set(), []
    while True:
        powers = {}
        for word in words:
            reduced = cyclic_reduce(word, killed)
            support = {abs(x) for x in reduced}
            if len(support) == 1:
                generator = next(iter(support))
                exponent = sum(1 if x > 0 else -1 for x in reduced)
                powers[generator] = gcd(powers.get(generator, 0), abs(exponent))
        new = {generator for generator, power in powers.items() if power == 1}
        if not new:
            break
        assert new.isdisjoint(killed)
        killed.update(new)
        rounds.append(sorted(new))
    residual = [cyclic_reduce(word, killed) for word in words]
    prime = next(
        (p for p in (2, 3, 5) if has_prime_quotient(generator_count, words, p)), None
    )
    assert len(killed) < generator_count or prime is None
    return {
        "certified_sphere": len(killed) == generator_count,
        "nontrivial_abelian_quotient_prime": prime,
        "generator_count": generator_count,
        "killing_rounds": rounds,
        "unresolved_generators": sorted(set(range(1, generator_count + 1)) - killed),
        "residual_relators": [word for word in residual if word],
    }


def centralizer(a, b):
    """At most n automorphisms because the pair is transitive."""
    assert transitive(a, b)
    for image in range(len(a)):
        mapping, queue, valid = {0: image}, [0], True
        for x in queue:
            for table in (a, b):
                y, z = table[x], table[mapping[x]]
                if y in mapping and mapping[y] != z:
                    valid = False
                    break
                if y not in mapping:
                    mapping[y] = z
                    queue.append(y)
            if not valid:
                break
        if valid and len(set(mapping.values())) == len(a):
            yield tuple(mapping[x] for x in range(len(a)))


def analyze(a, b):
    a, b = permutation(a), permutation(b)
    if len(a) != len(b) or not planar(a, b):
        raise ValueError("A,B must have equal degree and be transitive and planar")
    assert dart_faces(a, b) == len(a) + 2
    automorphisms = tuple(centralizer(a, b))
    results, all_orbits, sphere_orbits = [], set(), set()
    _, orderings = plane_map_code(a, b)
    untyped_orbits, untyped_spheres = set(), set()
    for theta in sister_maps(a, b):
        generators, words = triangle_words(a, b, theta)
        result = certify_trivial(generators, words)
        orbit = min(compose(compose(g, theta), inverse(g)) for g in automorphisms)
        all_orbits.add(orbit)
        full_orbit = untyped_sister_code(a, b, theta, orderings)
        untyped_orbits.add(full_orbit)
        if result["certified_sphere"]:
            sphere_orbits.add(orbit)
            untyped_spheres.add(full_orbit)
        results.append({"theta": theta, "triangle_words": words, **result})
    return {
        "A": a,
        "B": b,
        "B_cycle_lengths": list(map(len, cycles(b))),
        "raw_sister_maps": len(results),
        "certified_spheres": sum(row["certified_sphere"] for row in results),
        "certified_nonspheres": sum(
            row["nontrivial_abelian_quotient_prime"] is not None for row in results
        ),
        "unresolved_presentations": sum(
            not row["certified_sphere"]
            and row["nontrivial_abelian_quotient_prime"] is None
            for row in results
        ),
        "typed_automorphism_order": len(automorphisms),
        "typed_sister_orbits": len(all_orbits),
        "typed_certified_sphere_orbits": len(sphere_orbits),
        "untyped_plane_map_automorphism_order": len(orderings),
        "untyped_sister_orbits": len(untyped_orbits),
        "untyped_certified_sphere_orbits": len(untyped_spheres),
        "results": results,
    }


def partitions(n, lower=1):
    if n == 0:
        yield ()
    for first in range(lower, n + 1):
        for rest in partitions(n - first, first):
            yield (first,) + rest


def cycle_type_representatives(n):
    for lengths in partitions(n):
        out, start = [], 0
        for length in lengths:
            out.extend(range(start + 1, start + length))
            out.append(start)
            start += length
        yield tuple(out)


def matching_representatives(theta, matchings):
    """Conjugacy orbits of I under the full centralizer of the fixed theta."""
    blocks = cycles(theta)
    generators = []
    for i, block in enumerate(blocks):
        rotation = list(range(len(theta)))
        for x in block:
            rotation[x] = theta[x]
        generators.append(rotation)
        if i:
            swap = list(range(len(theta)))
            for x, y in zip(block, blocks[i - 1]):
                swap[x], swap[y] = y, x
            generators.append(swap)
    generators = [(g, inverse(g)) for g in generators]
    unseen = set(matchings)
    while unseen:
        seed = min(unseen)
        unseen.remove(seed)
        yield seed
        queue = [seed]
        for current in queue:
            for g, gi in generators:
                other = compose(g, compose(current, gi))
                if other in unseen:
                    unseen.remove(other)
                    queue.append(other)


def transitive_table_code(tables):
    """Forget simultaneous names, preserving the order of the permutations."""
    codes = []
    for root in range(len(tables[0])):
        order, name = [root], {root: 0}
        for x in order:
            for table in tables:
                y = table[x]
                if y not in name:
                    name[y] = len(order)
                    order.append(y)
        assert len(order) == len(tables[0])
        codes.append(tuple(name[table[x]] for table in tables for x in order))
    return min(codes)


def census12_matchings():
    theta = next(three_cycles(12))
    matchings = list(reversing_pairings(tuple(range(12))))
    representatives = list(matching_representatives(theta, matchings))
    assert len(matchings) == 10395 and len(representatives) == 17
    return theta, representatives, matchings


def typed_extensions(theta, representatives, matchings):
    """Fix theta, then let the two involutions vary independently.

    I=B theta and J=A theta^-1 give B=I theta^-1 and A=J theta.
    Only the first matching is reduced by the full centralizer of theta.
    The second ranges over all named matchings, including their relative
    placements against the first.  Yield once per simultaneous relabelling.
    """
    ti = inverse(theta)
    typed = set()
    for first in representatives:
        b = compose(first, ti)
        for second in matchings:
            a = compose(second, theta)
            if not planar(a, b):
                continue
            code = transitive_table_code((a, b, theta))
            if code in typed:
                continue
            typed.add(code)
            yield a, b, theta


def inverse_census12():
    fixed_theta, representatives, matchings = census12_matchings()
    typed_count, untyped, sphere_by_map = 0, {}, Counter()
    for a, b, theta in typed_extensions(fixed_theta, representatives, matchings):
        typed_count += 1
        diagram, orderings = plane_map_code(a, b)
        sister = untyped_sister_code(a, b, theta, orderings)
        if (diagram, sister) in untyped:
            continue
        generators, words = triangle_words(a, b, theta)
        result = certify_trivial(generators, words)
        if result["certified_sphere"]:
            status = "sphere"
            sphere_by_map[diagram] += 1
        elif result["nontrivial_abelian_quotient_prime"] is not None:
            status = f"quotient_mod_{result['nontrivial_abelian_quotient_prime']}"
        else:
            status = "unresolved"
        untyped[diagram, sister] = status
    counts = Counter(untyped.values())
    multiplicities = Counter(sphere_by_map.values())
    assert typed_count == 836 and len(untyped) == 257
    assert counts["sphere"] == 181 and counts["quotient_mod_5"] == 2
    assert counts["unresolved"] == 0 and multiplicities == {1: 179, 2: 1}
    return {
        "degree": len(fixed_theta),
        "first_matching_orbits": len(representatives),
        "second_named_matchings_per_orbit": len(matchings),
        "typed_extension_orbits": typed_count,
        "untyped_extension_orbits": len(untyped),
        "untyped_certificates": dict(counts),
        "untyped_plane_maps_by_number_of_sphere_completions": dict(multiplicities),
    }


def regressions():
    # Every A conjugacy type and every B: covers ALL named pairs through n=6
    # up to simultaneous relabelling, including pairs with no sister map.
    checked, sister_count, certified, unresolved = 0, 0, 0, 0
    quotient_counts = Counter()
    sphere_codes, nonsphere_codes = {}, set()
    for n in (1, 2, 3, 4, 5, 6):
        candidates = tuple(three_cycles(n))
        for a in cycle_type_representatives(n):
            for b in permutations(range(n)):
                if not planar(a, b):
                    continue
                checked += 1
                assert dart_faces(a, b) == n + 2
                fast = set(sister_maps(a, b))
                assert fast == brute_sister_maps(a, b, candidates)
                sister_count += len(fast)
                if fast:
                    diagram, orderings = plane_map_code(a, b)
                for theta in fast:
                    generators, words = triangle_words(a, b, theta)
                    proof = certify_trivial(generators, words)
                    certified += proof["certified_sphere"]
                    sister = untyped_sister_code(a, b, theta, orderings)
                    if proof["certified_sphere"]:
                        sphere_codes.setdefault(diagram, set()).add(sister)
                    elif proof["nontrivial_abelian_quotient_prime"] is not None:
                        quotient_counts[proof["nontrivial_abelian_quotient_prime"]] += 1
                        nonsphere_codes.add((diagram, sister))
                    else:
                        unresolved += 1
    # Odd-degree negative control: coherent triples exist, perfect pairings do not.
    a = tuple(range(1, 9)) + (0,)
    assert planar(a, a)
    assert (
        set(sister_maps(a, a))
        == brute_sister_maps(a, a, tuple(three_cycles(9)))
        == set()
    )
    assert certify_trivial(1, [(1, 1), (1, 1, 1)])["certified_sphere"]
    assert certify_trivial(2, [(1,), (2, 1, -2), (2, 2), (2, 2, 2)])["certified_sphere"]
    assert not certify_trivial(1, [(1, 1), (1, 1, 1, 1)])["certified_sphere"]
    assert cyclic_reduce((1, 2, -1)) == (2,)
    fixture = analyze((0, 3, 1, 5, 4, 2), (3, 1, 0, 4, 2, 5))
    assert fixture["raw_sister_maps"] == 2
    assert fixture["B_cycle_lengths"] == [4, 1, 1]
    assert fixture["typed_certified_sphere_orbits"] == 2
    assert fixture["untyped_certified_sphere_orbits"] == 1
    assert quotient_counts == {2: 27, 3: 16} and unresolved == 0
    assert len(sphere_codes) == 3 and all(
        len(rows) == 1 for rows in sphere_codes.values()
    )
    assert len(nonsphere_codes) == 2
    first_distinct = analyze(
        (0, 3, 1, 8, 6, 2, 11, 4, 5, 9, 7, 10),
        (3, 1, 0, 7, 2, 6, 9, 4, 5, 10, 8, 11),
    )
    assert first_distinct["raw_sister_maps"] == first_distinct["certified_spheres"] == 4
    assert first_distinct["typed_certified_sphere_orbits"] == 3
    assert first_distinct["untyped_certified_sphere_orbits"] == 2
    return {
        "planar_pairs_up_to_A_conjugacy_through_6": checked,
        "raw_sister_maps_in_those_pairs": sister_count,
        "certified_spheres": certified,
        "nonspheres_by_prime_quotient": dict(quotient_counts),
        "unresolved_presentations": unresolved,
        "distinct_untyped_sphere_diagrams_through_6": sum(
            map(len, sphere_codes.values())
        ),
        "distinct_untyped_nonsphere_diagrams_through_6": len(nonsphere_codes),
        "degree_9_brute_theta_negative_control": 2240,
        "non_native_planar_fixture": fixture,
        "first_degree_with_distinct_untyped_sphere_sisters": first_distinct,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--a", help="zero-based comma-separated permutation A")
    parser.add_argument("--b", help="zero-based comma-separated permutation B")
    parser.add_argument(
        "--census12",
        action="store_true",
        help="all untyped alternating extensions in degree 12",
    )
    args = parser.parse_args()
    if (args.a is None) != (args.b is None):
        parser.error("supply both --a and --b")
    if args.census12:
        if args.a is not None:
            parser.error("--census12 takes no input permutations")
        result = inverse_census12()
    elif args.a is not None:
        result = analyze(
            tuple(map(int, args.a.split(","))), tuple(map(int, args.b.split(",")))
        )
    else:
        result = regressions()
    print(json.dumps({"status": "PASS", **result}, indent=2))


if __name__ == "__main__":
    main()
