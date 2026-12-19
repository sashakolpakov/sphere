"""Check arbitrary guest splices, the signs and the split into joint orbits.

Run python3 -B worklogs/verify_arbitrary_guest_splice.py.
"""

from itertools import combinations, permutations
from math import factorial
from random import Random

from verify_two_block_return_endomorphism import cycles, eliminate, inv, mul, perm


def orbits(*generators):
    unseen = set(generators[0])
    result = []
    while unseen:
        queue = [min(unseen)]
        unseen.remove(queue[0])
        for i in queue:
            for p in generators:
                if p[i] in unseen:
                    unseen.remove(p[i])
                    queue.append(p[i])
        result.append(tuple(queue))
    return result


def returns(p, sites):
    index = {s: i for i, s in enumerate(sites)}
    out = []
    for s in sites:
        j = p[s]
        while j not in index:
            j = p[j]
        out.append(index[j])
    return tuple(out)


def view(action):
    a, x, y = action
    d = mul(a, y)
    return a, mul(a, x), d, mul(d, x)


def prefix(p, q):
    return cycles(p) + cycles(mul(inv(p), q)) == len(p) + cycles(q)


def group(action):
    # Use signed square rows directly, with one X variable pinned.
    a, x, y = action
    names = {i: r for r, pair in enumerate(orbits(x), 1) for i in pair}
    rows = [[1]]
    for s, t in orbits(y):
        rows.append([names[s], -names[a[s]], names[t], -names[a[t]]])
    eliminate(rows, len(x) // 2)
    v = view(action)
    for u, w in [(0, 1), (2, 3), (0, 2), (1, 3)]:
        assert len(orbits(v[u], v[w])) == 1
    return sum(map(cycles, v)) == len(a) + 4


def common(action):
    d, dx = view(action)[2:]
    for c in orbits(d):
        for f in orbits(dx):
            subset = tuple(i for i in c if i in f)
            if subset:
                assert returns(dx, subset) == perm(
                    len(subset), tuple(range(len(subset)))
                )
                yield subset


def splice(host, guest, hs, js):
    n = len(host[0])
    a, x, y = [list(p) + [n + i for i in q] for p, q in zip(host, guest)]
    before = inv(a)
    for i, (h, j) in enumerate(zip(hs, js)):
        a[before[h]] = n + j
        a[before[n + j]] = hs[i - 1]
    return tuple(a), tuple(x), tuple(y)


def split_check(host, hs, kpair, components, cycle):
    a, x, y = host
    n = len(a)
    d = mul(a, y)
    tree = perm(n)
    for i, j in orbits(x):
        new = mul(tree, perm(n, (i, j)))
        if cycles(mul(new, d)) < cycles(mul(tree, d)):
            tree = new
    b = mul(tree, d)
    assert cycles(b) == 1
    marks = tuple(tree[i] for i in hs)
    assert returns(b, marks) == cycle
    sectors = []
    for s in marks:
        sector = {s}
        j = b[s]
        while j not in marks:
            sector.add(j)
            j = b[j]
        assert {x[i] for i in sector} == sector
        sectors.append(sector)
    e = perm(len(hs), *(tuple(sorted(c)) for c in components))
    reorder = mul(inv(cycle), e)
    w = list(range(n))
    for i, j in enumerate(reorder):
        w[hs[i]] = hs[j]
    modified = (mul(w, a), x, y)
    new_hs = tuple(hs[j] for j in reorder)
    assert all(
        cycles(q) == cycles(p) + len(components) - 1
        for p, q in zip(view(host), view(modified))
    )
    assert tuple(returns(p, new_hs) for p in view(modified)) == tuple(
        mul(inv(k), e) for k in kpair
    ) + (e, e)
    pieces = []
    for comp in components:
        sites = set().union(*(sectors[i - 1] for i in comp))
        assert all({p[t] for t in sites} == sites for p in modified)
        names = tuple(sorted(sites))
        part = tuple(returns(p, names) for p in modified)
        assert group(part)
        pieces.append((part, names))
    return modified, new_hs, e, pieces


def verify(host, guest, hs, js, stats):
    r = len(hs)
    cycle = perm(r, tuple(range(r)))
    ph = tuple(returns(p, hs) for p in view(host))
    qg = tuple(returns(q, js) for q in view(guest))
    assert ph[2:] == (cycle, cycle)
    assert all(prefix(p, cycle) for p in ph)
    kpair = tuple(mul(cycle, inv(p)) for p in ph[:2])
    expected = all(prefix(k, q) for k, q in zip(kpair, qg))
    out = splice(host, guest, hs, js)
    assert group(out) == expected
    for i, (p, q, u, v, w) in enumerate(
        zip(ph, qg, view(host), view(guest), view(out))
    ):
        assert returns(w, hs) == mul(inv(cycle), q, p)
        assert cycles(w) == cycles(u) + cycles(v) - cycles(p) - cycles(q) + cycles(
            mul(p, inv(cycle), q)
        )
        assert cycles(w) <= cycles(u) + cycles(v) - 1
        if i >= 2:
            assert returns(w, tuple(j + len(host[0]) for j in js)) == q
    stats["splices"] += 1
    stats["passes"] += expected
    stats["noncommon"] += expected and any(cycles(q) > 1 for q in qg[:2])
    components = orbits(*kpair)
    assert len(components) <= len(orbits(*host[1:]))
    stats["pieces"] = max(stats["pieces"], len(components))
    modified, new_hs, e, pieces = split_check(host, hs, kpair, components, cycle)
    # Reassemble disjoint pieces in one step, using the restricted cut orders.
    n = len(host[0])
    a, x, y = [list(p) + [n + i for i in q] for p, q in zip(modified, guest)]
    before = inv(a)
    for i in range(r):
        a[before[new_hs[i]]] = n + js[i]
        a[before[n + js[e[i]]]] = new_hs[i]
    assert out == (tuple(a), tuple(x), tuple(y))
    assert sum(len(names) for _, names in pieces) == n
    if expected:
        # Check the reconstruction from guest prefixes and one seed per orbit.
        ordered = tuple(sorted(js))
        positions = tuple(ordered.index(i) for i in js)
        images = [mul(positions, k, inv(positions)) for k in kpair]
        assert all(prefix(k, returns(q, ordered)) for k, q in zip(images, view(guest)))
        decoded = {}
        for comp in components:
            decoded[comp[0]] = positions[comp[0]]
            for i in comp:
                for k, q in zip(kpair, images):
                    previous = decoded.setdefault(k[i], q[decoded[i]])
                    assert previous == q[decoded[i]]
        assert tuple(decoded[i] for i in range(r)) == positions
    return out


def stars(r):
    n = 2 * r
    x = perm(n, *[(i, i + r) for i in range(r)])
    y = perm(n, *[(r + (i + 1) % r, i) for i in range(r)])
    rotation = perm(n, tuple(range(r)))
    return (rotation, x, x), (mul(rotation, y), x, y)


def factorial_example(stats):
    r = 5
    h, j = stars(r)
    assert group(h) and group(j) and len(orbits(*j[1:])) == 1
    hs = tuple(range(r))
    identity = verify(h, j, hs, hs, stats)
    total = 0
    for js in permutations(hs):
        out = verify(h, j, hs, js, stats)
        # Each guest site has acquired an identical private pair.
        f = list(range(4 * r))
        for i, s in enumerate(js):
            f[(i - 1) % r] = (s - 1) % r
            f[r + (i - 1) % r] = r + (s - 1) % r
        assert all(mul(f, p) == mul(q, f) for p, q in zip(out, identity))
        total += 1
    assert total == factorial(r)


def main():
    stats = {"splices": 0, "passes": 0, "noncommon": 0, "pieces": 0}
    h = (perm(4, (0, 1, 2, 3)), perm(4, (0, 1), (2, 3)), perm(4, (0, 3), (1, 2)))
    a, x, y = h
    j = mul(a, x), x, mul(x, y, x)
    assert group(h) and group(j)
    verify(h, j, (1, 3), (1, 3), stats)
    assert stats["noncommon"] == 1

    def dual(z):
        return mul(z[0], z[2]), z[1], z[2]

    rng = Random(731)
    fixtures = [h, j, dual(h), dual(j)]
    for r in range(2, 8):
        u, v = stars(r)
        fixtures.extend([u, v, dual(v)])
    for _ in range(8):
        first, second = rng.choice(fixtures), rng.choice(fixtures)
        a = max(common(first), key=len)
        b = max(common(dual(second)), key=len)
        r = min(len(a), len(b))
        fixtures.append(splice(first, second, a[:r], b[:r]))
    for host in fixtures:
        assert group(host)
        sites = max(common(host), key=len)
        for r in range(1, min(len(sites), 6) + 1):
            guest = rng.choice([z for z in fixtures if len(z[0]) >= r])
            restricted = rng.choice(list(combinations(sites, r)))
            for js in (rng.sample(range(len(guest[0])), r) for _ in range(4)):
                verify(host, guest, restricted, tuple(js), stats)
    factorial_example(stats)
    assert stats["splices"] > stats["passes"] > stats["noncommon"] > 0
    print("Arbitrary guest registrations verified", stats)


if __name__ == "__main__":
    main()
