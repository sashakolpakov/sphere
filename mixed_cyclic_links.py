"""Certificates and counting formulas for cyclic covers of the mixed three-tetrahedron link."""
import argparse
from collections import Counter
from math import factorial

from dessin_census import chart, cusp_cycles, rotate
from sphere_chain_rigidity import cube_consistent

SIDE = (24, 17, 30, 15, 33, 13, 21, 35, 27, 18, 22, 31, 14, 5, 12, 3, 23, 1,
        9, 20, 19, 6, 10, 16, 0, 26, 25, 8, 29, 28, 2, 11, 34, 4, 32, 7)
A, C, D, B, *MONOGONS = map(tuple, cusp_cycles(SIDE))
SHORT = set(range(36)) - set(A) - set(B)
P = tuple(rotate(y, -1) for y in SIDE)
VOLTAGE = tuple(1 if x == 32 else -1 if x == 34 else 0 for x in range(36))
ALPHA = (0, 0, 0, 0, 0, 1, 1, 1)
BETA = (0, 0, -1, -1, -1, -1, -1, -1)


def lifted_link(k):
    return tuple(36 * ((i + VOLTAGE[x]) % k) + SIDE[x] for i in range(k) for x in range(36))


def add(*pairs):
    return tuple(map(sum, zip(*pairs)))


def negative(pair):
    return -pair[0], -pair[1]


class Conflict(Exception):
    """The proposed matches contradict one of the completion relations."""


def symbolic_sector(residue):
    """Force rules u(x_i)=y_(i+az+b), recording all necessary modular equations."""
    matching = {}
    relations = set()

    def impose(x, y, offset):
        for start, end, delta in ((x, y, offset), (y, x, negative(offset))):
            if start not in matching:
                matching[start] = end, delta
                continue
            known, previous = matching[start]
            if known != end:
                raise Conflict
            relation = add(previous, negative(delta))
            if relation != (0, 0):
                relations.add(max(relation, negative(relation)))

    for j, x in enumerate(A):
        carry, h = divmod(residue - j, 8)
        impose(x, B[h], (1, 1 - carry + BETA[h] - ALPHA[j]))
    while True:
        before = len(matching)
        for x, (y, shift) in list(matching.items()):
            back = P.index(y)
            impose(P[x], back, add(shift, (0, -VOLTAGE[back] - VOLTAGE[x])))
            next_dart = rotate(y, -1)
            if next_dart in matching:
                z, next_shift = matching[next_dart]
                impose(rotate(z, -1), rotate(x, 1), negative(add(shift, next_shift)))
        if len(matching) == before:
            return matching, relations


def reduced_part(partner, sheet, offset):
    """Close a proposed short cusp pair in the reindexed one- or two-sheet part."""
    fixed, _ = symbolic_sector(2)
    matching = {}
    parts = sheet + 1
    for i in range(parts):
        for x, (y, _) in fixed.items():
            matching[36 * i + x] = 36 * i + y

    def impose(x, y):
        for start, end in ((x, y), (y, x)):
            if start == end or matching.get(start, end) != end:
                raise Conflict
            matching[start] = end

    for j, x in enumerate(C):
        impose(x, 36 * sheet + partner[(offset - j) % 8])
    while True:
        before = len(matching)
        for x, y in list(matching.items()):
            z = matching.get(rotate(y, -1))
            if z is not None:
                impose(rotate(z, -1), rotate(x, 1))
            block, r = divmod(x, 36)
            other, s = divmod(y, 36)
            if r in SHORT:
                if s not in SHORT or (block == other and any(r in orbit and s in orbit
                                                for orbit in (C, D, *MONOGONS))):
                    raise Conflict
                impose(36 * block + P[r], 36 * other + P.index(s))
        if before == len(matching):
            if not cube_consistent(matching):
                raise Conflict
            assert len(matching) == 36 * parts
            return matching


def presentation(matching):
    """Signed one-vertex edge generators in the triangular face relators."""
    sheets = len(matching) // 36
    cusps = [[36 * i + x for i in range(sheets) for x in orbit] for orbit in (A, B)]
    cusps.extend([36 * i + x for x in orbit] for i in range(sheets) for orbit in
                 (C, D, *MONOGONS))
    where = {x: i for i, orbit in enumerate(cusps) for x in orbit}
    generator = {}
    for i, orbit in enumerate(cusps):
        if i not in generator:
            number = len(generator) // 2 + 1
            generator[i] = number
            generator[where[matching[orbit[0]]]] = -number
    words = set()
    for x in matching:
        y = matching[rotate(x, -1)]
        z = matching[rotate(y, -1)]
        word = [generator[where[v]] for v in (x, y, z)]
        inverse = [-v for v in reversed(word)]
        words.add(min(tuple(w[h:] + w[:h]) for w in (word, inverse) for h in range(3)))
    return sorted(words)


def projected_face_types(local_u):
    """Forget sheets in each raw face occurrence, keeping all three corner-side darts."""
    def step(x):
        return local_u[rotate(x, -1)]
    return {tuple(sorted((x, step(x), step(step(x))))) for x in range(36)}


def verify_distinct_face_sites():
    sphere = symbolic_sector(3)[0]
    triangles = projected_face_types({x: y for x, (y, _) in sphere.items()})
    assert len(triangles) == 12
    assert all(len({x // 12 for x in face}) == 1 for face in triangles)
    for partner, sheet, offset in ((D, 0, 6), (D, 1, 6), (C, 1, 4)):
        matching = reduced_part(partner, sheet, offset)
        local_u = {x: matching[x] % 36 for x in range(36)}
        assert all(y % 36 == local_u[x % 36] for x, y in matching.items())
        others = projected_face_types(local_u)
        assert len(others) == 12
        assert all(len({x // 12 for x in face}) >= 2 for face in others)


def fixed_colorings(cycle_lengths):
    result = 1
    for length, count in Counter(cycle_lengths).items():
        single = 1 + 2 * (length % 2 == 0)
        result *= sum(factorial(count) * length**j * single**(count - 2*j) //
                      (factorial(j) * factorial(count - 2*j)) for j in range(count // 2 + 1))
    return result


def totals(k):
    colored = fixed_colorings([1] * k)
    sectors = 1 + (k % 2)
    burnside = 0
    for sign in (1, -1):
        for shift in range(k):
            remaining = set(range(k))
            lengths = []
            while remaining:
                start = next(iter(remaining))
                i, size = start, 0
                while i in remaining:
                    remaining.remove(i)
                    size += 1
                    i = (sign * i + shift) % k
                lengths.append(size)
            burnside += fixed_colorings(lengths)
    assert burnside % (2 * k) == 0
    return colored + sectors, burnside // (2*k) + sectors


def recognize(side, completion=None):
    """For a connected oriented input, recognize L_k and classify a supplied triangulation realizing it.

    Darts must be grouped in positive consecutive triples. The result on a
    triangulation realizing the link is (k, number of RP^3 summands, number of S^2 x S^1 summands).
    An empty connected sum is S^3. On a bare matching the result is k.
    """
    k, leftover = divmod(len(side), 36)
    if not k or leftover:
        return None
    sizes = {x: len(cycle) for cycle in cusp_cycles(side) for x in cycle}
    if k == 1:
        candidates = range(36)
    else:
        root = next((x for x in range(len(side)) if sizes[x] == 8*k and sizes[side[x]] == 1),
                    None)
        if root is None:
            return None
        candidates = (root,)
    reference = lifted_link(k)
    ref_code, _, ref_labels = chart(reference, 26)
    for root in candidates:
        code, order, labels = chart(side, root)
        if code == ref_code:
            break
    else:
        return None
    if completion is None:
        return k
    ref_order = [0] * len(side)
    for x, label in enumerate(ref_labels):
        ref_order[label] = x

    def image(x):
        return ref_order[labels[completion[order[ref_labels[x]]]]]

    # Only the local type matters for the reversing offset modulo eight.
    residue = B.index(image(A[0]) % 36)
    if residue == 3:
        return k, 0, 0
    if residue == 5:
        return k, 1, 0
    assert residue == 2
    # All darts of C and D keep their sheet in the reindexing.
    fixed = sum(image(36*i + C[0]) // 36 == i for i in range(k))
    return k, fixed, (k - fixed) // 2


def check_local():
    k = 5
    t = lifted_link(k)
    p = [rotate(y, -1) for y in t]
    for orbit, shifts, sign in ((A, ALPHA, 1), (B, BETA, -1)):
        lifted = [36*((sign * h + shift) % k) + dart for h in range(k)
                  for dart, shift in zip(orbit, shifts)]
        assert all(p[x] == lifted[(i + 1) % len(lifted)] for i, x in enumerate(lifted))
    set_aside = {}
    for s in range(8):
        try:
            matching, relations = symbolic_sector(s)
        except Conflict:
            print(f'Long residue {s}: inconsistent dart types')
            continue
        set_aside[s] = len(matching), relations
        print(f'Long residue {s}: {len(matching)} entries; congruences {relations}')
        if len(matching) == 36:
            assert cube_consistent({x: y for x, (y, _) in matching.items()})
            assert all(any(x in c and y not in c for c in (A, B, C, D, *MONOGONS))
                       for x, (y, _) in matching.items())
    assert set_aside == {2: (16, {(1, 0)}), 3: (36, {(1, 0)}), 5: (36, {(2, 1)})}
    shift = [0] * 12
    shift[8], shift[9] = -1, 1
    for x, (y, (_, h)) in symbolic_sector(2)[0].items():
        assert shift[y//3] - shift[x//3] == h
    assert all(shift[P[x]//3] == shift[x//3] for x in SHORT)
    for q, partner, target in ((0, D, 6), (1, D, 6), (1, C, 4)):
        allowed = {}
        for h in range(8):
            try:
                allowed[h] = reduced_part(partner, q, h)
            except Conflict:
                pass
        assert set(allowed) == {target}
        print(f'{q + 1} sheet(s), partner starts at dart {partner[0]}: '
              f'offset {target}, relators {presentation(allowed[target])}')
    # A positive map exchanging the long cusps. Negating sheets compensates
    # for exchanging the directed sides 32 and 34 of the slit.
    _, original, _ = chart(SIDE, 0)
    _, other, _ = chart(SIDE, 8)
    rho = dict(zip(original, other))
    assert all(rho[P[x]] == P[rho[x]] and rho[rotate(x, 1)] == rotate(rho[x], 1)
               and rho[rho[x]] == x and VOLTAGE[rho[x]] == -VOLTAGE[x] for x in rho)
    assert {rho[x] for x in C} == set(D)
    assert all(shift[rho[x] // 3] == -shift[x // 3] for x in rho)
    assert len([x for x in A if P[SIDE[x]] == SIDE[x]]) == 1
    assert len([x for x in B if P[SIDE[x]] == SIDE[x]]) == 1
    for k in (1, 2, 3, 4, 5):
        t = lifted_link(k)
        assert recognize(t) == k
        renamed, _, _ = chart(t, len(t) - 1)
        assert recognize(renamed) == k
    from dessin_census import completion_counts
    assert completion_counts(SIDE) == (3, 3)
    verify_distinct_face_sites()


def topology_certificate():
    import regina
    from sphere_link_chain import link
    signatures = ('dLQabccbcor', 'dLQbcbchxcb')
    raw = [(v, f) for v in range(4) for f in range(4) if v != f]
    goal, original, positions = chart(SIDE, 0)
    seen = {}
    for sig in signatures:
        for reflected in (False, True):
            tri = regina.Triangulation3.fromIsoSig(sig)
            tri.orient()
            if reflected:
                tri.reflect()
            b, across = link(tri)
            order = [x for first in range(0, 36, 3) for x in
                     (first, b[first], b[b[first]])]
            labels = {x: i for i, x in enumerate(order)}
            t = [labels[across[x]] for x in order]
            # The cusp corner is the intersection of sides x and b(x) in its
            # corner triangle. Its other tetrahedral endpoint is opposite b^-1(x).
            edges = [(r // 12, raw[order[r] % 12][0], raw[order[rotate(r, -1)] % 12][1])
                     for r in range(36)]
            u = [edges.index((tet, w, v)) for tet, v, w in edges]
            for root in range(36):
                code, traversal, lab = chart(t, root)
                if code != goal:
                    continue
                x = traversal[positions[0]]
                s = B.index(original[lab[u[x]]])
                tet, v, w = edges[x]
                edge = tri.tetrahedron(tet).edge(regina.Edge3.edgeNumber[v][w]).index()
                exterior = regina.Triangulation3(tri)
                exterior.pinchEdge(exterior.edge(edge))
                result = tri.isSphere(), str(tri.homology()), exterior.isSolidTorus()
                assert seen.setdefault(s, result) == result
    assert seen == {2: (False, 'Z_2', False), 3: (True, '0', True), 5: (False, 'Z_2', True)}
    print('Base sphere, first homology and drilled solid torus checks:', seen)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--topology', action='store_true', help='run the Regina base-knot checks')
    parser.add_argument('--sat', type=int, default=0, help='independent exhaustive SAT counts up to k')
    args = parser.parse_args()
    check_local()
    if args.topology:
        topology_certificate()
    if args.sat:
        from link_completion_sat import count
        for size in range(1, args.sat + 1):
            found = count(lifted_link(size))
            assert found == totals(size)
            print(f'k={size}: {found[0]} realizations on the labelled link, {found[1]} oriented isomorphism classes')
