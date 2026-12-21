"""Check commuting extensions, their cycle presentations and the tree construction."""

from itertools import permutations, product
from random import Random

from verify_cross_label_components import Forest, rank
from verify_reflected_commuting_matchings import Reflected, grid
from verify_residue_complements import cycles, inv, mul
from verify_three_active_roles import ids, two


def count(*ps):
    return len(set(ids(*ps)))


def coeff(x, y, z):
    assert mul(x, y) == mul(y, x)
    w = mul(y, inv(x))
    f = mul(y, inv(z), inv(x))
    d = mul(inv(f), z)
    i = mul(inv(f), w)
    j = mul(inv(w), z)
    p = mul(x, z)
    assert mul(i, j) == d
    assert mul(p, z) == mul(i, p) and mul(p, j) == mul(inv(f), p)
    assert mul(x, z) == mul(i, x) and mul(y, j) == mul(inv(f), y)
    return w, f, d, i, j, p


def check_labels(x, y, z, data):
    # Compare the full sets of labels in S_3, including noncommuting assignments.
    w, _f, d, i, j, p = data
    sites = range(len(x))
    sym = list(permutations(range(3)))
    one = sym[0]
    actual = {
        a
        for a in product(sym, repeat=len(x))
        if all(mul(a[k], a[z[x[k]]]) == mul(a[z[k]], a[y[k]]) for k in sites)
    }
    assert len(actual) >= 6 ** count(z, w)
    if count(i, j) > 1:
        return

    def arrays(t, pin=False):
        orbits = ids(t)
        for val in product(sym, repeat=len(set(orbits)) - int(pin)):
            tab = dict(
                zip(sorted(set(orbits)), ((one,) if pin else ()) + val, strict=True)
            )
            yield [tab[k] for k in orbits]

    recovered = set()
    for h in arrays(d, True):
        for a in arrays(z):
            b = [mul(h[k], a[k], h[p[k]]) for k in sites]
            if all(b[k] == b[j[k]] for k in sites):
                read = tuple(mul(a[k], h[x[k]]) for k in sites)
                assert read not in recovered
                recovered.add(read)
    assert actual == recovered


def small():
    tested = set()
    for n in range(1, 5):
        ps = list(permutations(range(n)))
        for x, y in product(ps, repeat=2):
            if mul(x, y) != mul(y, x):
                continue
            for z in ps:
                data = coeff(x, y, z)
                w, f, d, i, j, _p = data
                if count(f, z) != 1 or count(f) + count(z) + count(d) != n + 2:
                    continue
                fac = inv(y)
                rows = [
                    (1 << k) ^ (1 << z[x[k]]) ^ (1 << z[k]) ^ (1 << y[k])
                    for k in range(n)
                ]
                for block in set(ids(i, j)):
                    total = 0
                    for k, v in enumerate(ids(i, j)):
                        if v == block:
                            total ^= rows[fac[z[k]]]
                    assert not total
                r = count(x, y)
                deficit = n - r - rank(rows)
                assert deficit >= count(i, j) - 1
                e = count(w) - 2 * count(z, w) + 1
                assert r - count(z, w) <= e <= count(d) - 1
                key = n, count(d), count(i, j), count(z, w), r, deficit
                if key not in tested:
                    check_labels(x, y, z, data)
                    tested.add(key)
    assert any(k[2] > 1 for k in tested)
    return len(tested)


def decode(x, y, z, pivot):
    """Recover X from F,Z,W, the selected cycle sets, marked sites and seeds."""
    w, _f, d, i, _, _ = coeff(x, y, z)
    B = ids(z, w)
    O = ids(x, y)
    C = ids(w)
    assert set(pivot) == set(B)
    assert all(C[v] == v and B[v] == k for k, v in pivot.items())
    assert len({O[v] for v in pivot.values()}) == len(pivot)
    match = {O[c]: k for k, c in pivot.items()}

    def left(c):
        return (0, B[c])

    def right(c):
        return (0, match[O[c]]) if O[c] in match else (1, O[c])

    forest = Forest({left(c) for c in C} | {right(c) for c in C})
    seeds = set()
    for c in sorted(set(C) - set(pivot.values())):
        if not forest.join(left(c), right(c)):
            seeds.add(B[c])
    assert (
        forest.count == 1
        and len(seeds) <= count(w) - 2 * len(pivot) + 1 <= count(d) - 1
    )
    pending = {c for k, c in pivot.items() if k not in seeds}
    targets = {C[x[c]]: x[c] for c in pending}
    seed_pairs = [(k, x[k]) for k in seeds]

    back = {}
    known = {}

    def spread(a, b):
        todo = [(a, b)]
        for t, u in todo:
            if t in known:
                assert known[t] == u
                continue
            known[t] = u
            back[C[u]] = C[t]
            todo.extend(((w[t], w[u]), (z[t], i[u])))

    for a, b in seed_pairs:
        spread(a, b)
    while pending:
        old = len(pending)
        for c in sorted(pending):
            v = c
            while v not in targets and v in back:
                v = back[v]
            if v in targets:
                spread(c, targets[v])
                pending.remove(c)
        assert len(pending) < old
    assert tuple(known[k] for k in range(len(x))) == x
    return len(seeds)


def construct(x, y, rng):
    n = len(x)
    O = ids(x, y)
    C = ids(mul(y, inv(x)))
    assert len(set(C)) == 2 * len(set(O)) - 1
    assigned = {k: [] for k in set(O)}
    for c in set(C):
        assigned[O[c]].append(c)
    for row in assigned.values():
        rng.shuffle(row)
    degrees = {k: len(row) - 1 for k, row in assigned.items()}
    z = list(range(n))
    while len(degrees) > 1:
        child = rng.choice([k for k, v in degrees.items() if not v])
        parent = rng.choice([k for k, v in degrees.items() if v])
        a, b = assigned[child][0], assigned[parent][degrees[parent]]
        z[a], z[b] = b, a
        del degrees[child]
        degrees[parent] -= 1
    z = tuple(z)
    w, f, d, _i, _j, _p = coeff(x, y, z)
    assert count(d) == 1 and count(f) + count(z) == n + 1
    B = ids(w, z)
    assert count(w, z) == len(assigned)
    pivot = {B[r[0]]: r[0] for r in assigned.values()}
    assert decode(x, y, z, pivot) == 0

    swap = tuple((k + n) % (2 * n) for k in range(2 * n))
    val = Reflected(swap, mul(swap, two(x, inv(x))), two(z, inv(f)))
    assert val.a == two(x, inv(x)) and val.b == two(y, inv(y))
    assert set(val.paired) == set(O)
    s = 0
    words = []
    for k in val.paired:
        g = len(assigned[k])
        t = k
        letters = []
        for _ in range(g):
            letters.append(B[t])
            t = x[t]
        a = 0
        while k != t:
            k = w[k]
            a += 1
            assert a < n
        val.slope(O[k], g + a, -a)
        s += g + 2 * a
        words.append(letters)
    assert s <= 3 * n and val.check() == 4 * n + s
    known = set()
    while len(known) < len(words):
        new = [v for row in words if len(v := [j for j in row if j not in known]) == 1]
        assert new
        known.update(t[0] for t in new)
    assert known == set(B)


def main():
    rng = Random(144133)
    cases = small()
    for _ in range(60):
        x = y = ()
        for _ in range(rng.randrange(1, 5)):
            g = rng.randrange(2, 8)
            l = rng.randrange(1, 8)
            a, w = grid(g, l)
            # A permutes the g vertical W cycles, with a phase on the last step.
            phase = rng.randrange(l)
            a = tuple((u + (g * phase if u % g == 0 else 0)) % (l * g) for u in a)
            x, y = two(x, a), two(y, mul(w, a))
        singles = count(mul(y, inv(x))) + 1 - 2 * count(x, y)
        pad = tuple(range(singles))
        x, y = two(x, pad), two(y, pad)
        h = tuple(rng.sample(range(len(x)), len(x)))
        construct(mul(h, x, inv(h)), mul(h, y, inv(h)), rng)
    construct((0,), (0,), rng)
    seeded = False
    for x, z in product(permutations(range(4)), repeat=2):
        w, f, d, _i, _j, _p = coeff(x, x, z)
        if count(f, z) != 1 or count(f) + count(z) + count(d) != 6:
            continue
        for cand in product(*cycles(z)):
            if len({ids(x)[c] for c in cand}) != len(cand):
                continue
            pivot = {ids(z)[c]: c for c in cand}
            if decode(x, x, z, pivot):
                seeded = True
                break
        if seeded:
            break
    assert seeded
    print(
        cases,
        "orbit and rank profiles checked in S3. Tree constructions and decoding passed.",
    )


if __name__ == "__main__":
    main()
