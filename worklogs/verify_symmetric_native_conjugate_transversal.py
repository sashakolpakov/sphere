"""Check character counterexamples and the marked native conjugate transversal."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial

from regina import engine as regina

from verify_full_wreath_native_doubling import compose, cycles, group_order, inverse
from verify_fixed_group_six_return_counts import orbit_count
from verify_one_marked_symmetric_sheet import table, transport
from verify_two_block_cubic_six_words import filled_group


def cycle_lengths(permutation):
    return Counter(map(len, cycles(permutation)))


def has_bipartite_dual(link):
    colours = {0: 0}
    pending = [0]
    for triangle in pending:
        for edge in range(3):
            other = link.triangle(triangle).adjacentTriangle(edge).index()
            if other not in colours:
                colours[other] = 1 - colours[triangle]
                pending.append(other)
            elif colours[other] == colours[triangle]:
                return False
    assert len(colours) == link.size()
    return True


def check_mixed_orbits(tri):
    vertices = tri.countVertices()
    bipartite = sum(has_bipartite_dual(a.buildLink()) for a in tri.vertices())
    for promoted in (False, True):
        _, v, x = table(tri, promoted)
        b = compose(inverse(v), x)
        w = compose(inverse(x), compose(v, x))
        assert compose(b, b) == tuple(range(len(b)))
        assert w == compose(b, compose(v, b))
        assert orbit_count((v, b)) == vertices + int(promoted)
        assert orbit_count((v, w)) == vertices + bipartite + int(promoted)
    return vertices, bipartite


def profile(rows):
    return tuple(cycle_lengths(compose(inverse(a), b)) for a, b in combinations(rows, 2))


def centralizer(u, v):
    """Fix the distinguished component and transport all ordinary components."""
    size = len(u)
    components = []
    unused = set(range(size))
    while unused:
        start = min(unused)
        component = sorted(transport((u, v), (u, v), start, start))
        unused.difference_update(component)
        if len(component) != 13:
            components.append(component)
    for destinations in permutations(components):
        choices = [
            [transport((u, v), (u, v), src[0], point) for point in dst]
            for src, dst in zip(components, destinations)
        ]
        for maps in product(*choices):
            c = list(range(size))
            for mapping in maps:
                for i, j in mapping.items():
                    c[i] = j
            yield tuple(c)


def check_coset(tri):
    u, v, x = table(tri, True)
    inv_u, inv_v = inverse(u), inverse(v)
    target = (cycle_lengths(compose(inv_u, x)), cycle_lengths(compose(inv_v, x)))
    e, = (i for i in range(len(v)) if v[i] == i)
    count = 0
    for c in centralizer(u, v):
        xx = compose(c, x)
        assert xx[e] == e
        red = compose(inv_u, xx)
        assert red[red[e]] != e
        passing = (cycle_lengths(red), cycle_lengths(compose(inv_v, xx))) == target
        assert passing == (xx == x)
        count += 1
    assert count == 12 ** (tri.size() - 1) * factorial(tri.size() - 1)
    return count


def grow(rows):
    """Insert on the colour-3 edge at named black sheet 1."""
    fresh = len(rows[0])
    padded = [list(p) + [fresh] for p in rows]
    padded[-1][1], padded[-1][fresh] = padded[-1][fresh], padded[-1][1]
    return [tuple(p) for p in padded]


def character_pair():
    signatures = ("dLQbcbchxcb", "dLQabccbcsw")
    records = []
    for index, sig in enumerate(signatures):
        tri = regina.Triangulation3.fromIsoSig(sig)
        assert tri.isSphere() == (index == 0)
        u, v, x = table(tri, True)
        rows = [tuple(range(len(x))), u, v, x]
        for partner, length in zip(rows[:-1], (8, 2, 2)):
            cycle, = (c for c in cycles(compose(inverse(partner), x)) if 1 in c)
            assert len(cycle) == length
        group = filled_group(dict(x=u, y=v, z=x), ("x", "y", "z", "xY", "xZ", "yZ"))
        group.simplify()
        assert group.countGenerators() == group.countRelations() == index
        if index:
            rel = group.relation(0)
            assert abs(sum(term.exponent for term in rel.terms())) == 2
        records.append(rows)

    assert profile(records[0]) == (
        Counter({2: 17, 3: 1}), Counter({1: 1, 3: 12}), Counter({1: 5, 8: 4}),
        Counter({3: 11, 4: 1}), Counter({2: 17, 3: 1}), Counter({1: 1, 2: 18}),
    )
    for d in range(37, 46):
        assert profile(records[0]) == profile(records[1])
        for rows in records:
            assert rows[-1][36] == 36
            if d in (37, 40):
                assert group_order(rows[1:]) == factorial(d)
        records = [grow(rows) for rows in records]


def native_counts():
    total = [1]
    connected = [0]
    for n in range(1, 7):
        # The same pairing count as 3^(2n) (4n-1)!!.
        total.append(3 ** (2*n) * factorial(4*n) // (2 ** (2*n) * factorial(2*n)))
        connected.append(total[n] - sum(
            comb(n-1, k-1) * connected[k] * total[n-k] for k in range(1, n)
        ))
        assert connected[n] % (12 ** (n-1) * factorial(n-1)) == 0
    return connected[1:]


if __name__ == "__main__":
    character_pair()
    fixtures = [regina.Example3.threeSphere(), regina.Example3.sphere()]
    fixtures += [regina.Triangulation3.fromIsoSig(s) for s in ("dLQbcbchxcb", "dLQabccbcsw")]
    print("Conjugators checked in each fixture:", [check_coset(t) for t in fixtures])
    mixed_fixtures = fixtures + [regina.Example3.figureEight(), regina.Example3.poincare()]
    print("Vertices and bipartite vertex-link duals:", [check_mixed_orbits(t) for t in mixed_fixtures])
    print("Connected named native conjugates through six tetrahedra:", native_counts())
    print("Equal six character profiles at degrees 37 through 45.")
