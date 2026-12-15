"""Check sparse cubic imprimitive actions and the corresponding gated red maps."""

from itertools import combinations
from math import factorial

from verify_two_exposed_root_gates import planar, reduced, stars
from verify_tree_shore_positive_cycles import compose, cycles, inverse


def triple_sets(sites, remaining):
    if remaining == 0:
        yield ()
    elif len(sites) >= 3 * remaining:
        first, *rest = sites
        yield from triple_sets(rest, remaining)
        for b, c in combinations(rest, 2):
            others = [i for i in rest if i not in (b, c)]
            for tail in triple_sets(others, remaining - 1):
                yield ((first, b, c),) + tail


def orient_triples(initial, triples):
    ids = tuple(range(len(initial)))
    sigma = ids
    for x, y, z in triples:
        for a, b in ((y, z), (z, y)):
            turn = list(ids)
            turn[x], turn[a], turn[b] = a, b, x
            candidate = compose(sigma, turn)
            if len(cycles(compose(initial, candidate))) == 1:
                sigma = candidate
                break
        else:
            raise AssertionError("Neither triple orientation preserves the full cycle")
    return sigma


def build(q, triples):
    ids = tuple(range(q))
    c = ids[1:] + (0,)
    sigma = orient_triples(c, triples)
    circle, = cycles(inverse(compose(sigma, c)))
    t = [None] * (2 * q)
    for i, src in enumerate(circle):
        dst = circle[(i + (q + 1) // 2) % q]
        t[2 * src] = 2 * dst + 1
        t[2 * dst + 1] = 2 * src
    s = tuple(range(1, 2 * q)) + (0,)
    d = compose(t, compose(s, compose(t, inverse(s))))
    assert tuple(d[2 * i] for i in ids) == tuple(2 * j for j in sigma)
    r = len(triples)
    assert sorted(map(len, cycles(d))) == [1] * (2 * q - 6 * r) + [3] * (2 * r)
    return tuple(t)


def check_two_orders(c, p, exceptional):
    q = len(c)
    step = inverse(c)
    e_next = dict(zip(exceptional, exceptional[1:] + exceptional[:1]))
    entries = set(exceptional) | {(i + 1) % q for i in exceptional}
    for e, successor in e_next.items():
        length = (successor - e) % q
        for parity in (0, 1):
            track = [(e + j) % q for j in range(parity, length, 2)]
            assert all(step[i] == j for i, j in zip(track, track[1:]))
            target = successor if parity == length % 2 else (p[successor] + 1) % q
            assert target in entries and step[track[-1]] == target
    assert len(cycles(tuple(exceptional.index(p[e_next[i]]) for i in exceptional))) == 1


def check_prescribed_gaps(q, exceptional, two_orders=False):
    exceptional = tuple(exceptional)
    u = tuple(range(1, q)) + (0,)
    actions = set()
    r = len(exceptional) // 3
    for parts in triple_sets(exceptional, r):
        p = orient_triples(compose(u, u), parts)
        c = inverse(compose(u, compose(p, u)))
        assert len(cycles(c)) == 1
        assert compose(inverse(u), compose(inverse(c), inverse(u))) == p
        assert {i for i, j in enumerate(p) if i != j} == set(exceptional)
        if two_orders:
            check_two_orders(c, p, exceptional)
        actions.add(c)
    assert len(actions) == factorial(3*r) // (6**r * factorial(r))


def check_map(t, r):
    m = len(t)
    # stars() places both banks in physical angular order; reverse the index
    # on the right so that its forward angular cycle acts as s inverse.
    pairing = tuple(m - 1 - j for j in t)
    red, a, q, rho = stars(pairing)
    gate = list(range(len(rho)))
    for start in (0, m):
        for i in range(m):
            gate[6 * (start + i)] = 6 * (start + (i + 1) % m)
    expanded = tuple(4 * gate[i // 4] if i % 4 == 0 else i for i in range(len(q)))
    assert planar(red, a) and planar(red, compose(expanded, q))
    group = reduced(pairing, compose(rho, gate))
    abelian = group.abelianisation()
    assert abelian.rank() == 4 * r + 1 and abelian.countInvariantFactors() == 0


if __name__ == "__main__":
    for q, r in ((3, 0), (3, 1), (7, 2), (9, 3), (11, 2)):
        actions = {build(q, triples) for triples in triple_sets(range(q), r)}
        assert len(actions) == factorial(q) // (factorial(q - 3*r) * 6**r * factorial(r))
        check_map(min(actions), r)
        print("q", q, "triples", r, "distinct partner orders", len(actions), flush=True)
    check_prescribed_gaps(19, range(9))
    check_prescribed_gaps(19, range(0, 18, 2), two_orders=True)
    print("All 280 triple partitions retained at each prescribed gap pattern")
