"""Use PYTHONPATH=worklogs python3 -B worklogs/verify_every_quartet.py."""

from collections import Counter
from itertools import permutations, product
from random import Random

from verify_four_regular_matching_double import check_double, labels, permutation
from verify_packet_shears import canonical, check_plane, count_cycles, step, words
from verify_register_first_return import hom
from verify_residue_complements import cycles
from verify_switched_four_cycles import compatible, insert, tree
from verify_switched_power_tree import prefix
from verify_two_hub_rotations import c, inv, mul, orbs


def probe(q, r, s, f):
    d = len(s)
    a = range(1, d + 1)
    b = range(d + 1, 2 * d + 1)
    y = range(2 * d + 1, 3 * d + 1)
    raw, mixed, cap = [], [], []
    for i in cycles(s)[0]:
        raw.extend([a[i], b[i], -a[q[i]], -b[r[i]]])
        if i == f:
            mixed.extend([a[i], y[i], b[i], -a[i]])
        else:
            mixed.extend([y[i], a[i], b[i], -a[q[i]], -y[q[i]]])
        mixed.append(-b[r[i]])
        if r[i] == f:
            mixed.append(-y[f])
    cap = [i for i in mixed if abs(i) > 2 * d]
    assert step(cap)[-y[f]] == y[f]
    assert count_cycles(cap) == d + 1
    check_plane([cap, mixed, raw])
    ident = {i: (i,) for i in mixed}
    relators = words(mixed, ident)
    sub = dict(ident)
    for i in range(d):
        value = b[i] if i == f else a[i]
        row = canonical((value, -y[i]))
        assert relators.pop(row) == 1
        sub[y[i]] = (value,)
    assert Counter(
        canonical(tuple(sub[k][0] for k in w)) for w in relators.elements()
    ) == words(raw, ident)
    return raw


def check(a, b, m, j, rng, stats):
    n = len(m)
    pairs = cycles(m)
    d = 2 * n + 4
    z0, z1, f, z3 = range(2 * n, d)
    r = tuple(range(n, 2 * n)) + m + (z1, f, z3, z0)
    p = mul(r, r)
    t0 = insert(a, j, m, tree(b, pairs, rng))
    u0 = insert(b, j, m, tree(a, pairs, rng))
    t = t0[:-1] + (f, z3, z1, a[j])
    u = u0 + (z1, f, z3)
    q = mul(r, u, inv(r))
    s = mul(q, inv(t))
    assert c(s) == 1 and prefix(q, s) and prefix(mul(q, p), s)
    assert q[f] == f and s[z1] == f
    assert c(mul(t, p)) == c(mul(t0, p[: 2 * n] + (z0,))) + 2
    assert c(mul(u, p)) == c(mul(u0, p[: 2 * n] + (z0,))) + 1
    k = mul(inv(t), u)
    assert k[j] == j and k[z3] == z1 and k[z1] == f and k[f] == z0
    assert k[z0] == z3 or k[z0] < n
    assert all(len(row) == 4 for row in cycles(r))
    orbit = next(C for C in orbs(t, p) if f in C)
    marked = next(C for C in cycles(r) if f in C)
    assert set(orbit) - set(marked) == set(range(n))
    assert inv(t)[p[f]] == j

    packet = probe(q, r, s, f)
    # Pin the original a letters except f and the b letter at f.
    raw = [[i + 1] for i in range(d) if i != f] + [[d + f + 1]]
    for i in range(d):
        h = r[inv(q)[i]]
        raw.append([i + 1, -d - h - 1, -d - r[h] - 1])
    raw.extend(map(list, words(packet, {i: (i,) for i in packet}).elements()))

    # Substitute the surviving alternating labels directly into the K rows.
    var = {i: idx + 1 for idx, C in enumerate(pairs) for i in C}
    x = [var[i] for i in range(n)] + [-var[i] for i in range(n)] + [0] * 4
    assert all(x[i] == -x[r[i]] for i in range(d))
    short = [[v for i in C for v in (x[i], -x[u[i]]) if v] for C in cycles(k)]
    assert all(x[i] == x[u[i]] for i in range(n, 2 * n))
    assert [x[j]] in short
    pin = x[j]

    def collapse(rows):
        return Counter(
            canonical(w) if w else ()
            for row in rows
            for w in [tuple(v for v in row if abs(v) != pin)]
        )

    original = [
        [v for i in C for v in (x[i], -x[b[i]])] for C in cycles(mul(inv(a), b))
    ]
    core = [
        row
        for C, row in zip(cycles(k), short, strict=True)
        if C[0] not in range(n, 2 * n)
    ]
    assert collapse(core) == collapse(original) + Counter({(): 1})
    if n <= 4:
        name = {v: idx + 1 for idx, v in enumerate(sorted(set(labels(a))))}
        aa = [name[v] for v in labels(a)]
        name = {
            v: len(set(aa)) + idx + 1 for idx, v in enumerate(sorted(set(labels(b))))
        }
        bb = [name[v] for v in labels(b)]
        input_rows = [[aa[j]], [bb[j]]] + [
            [aa[i], bb[i], -bb[l], -aa[l]] for i, l in pairs
        ]
        expected = hom(c(a) + c(b), input_rows, {})
        assert expected == hom(n // 2, short, {}) == hom(2 * d, raw, {})
        stats["trivial S3" if expected == 1 else "nontrivial S3"] += 1
    stats["checks"] += 1


def main():
    rng = Random(318702)
    stats = Counter()
    for n in [2, 4]:
        m = tuple(i ^ 1 for i in range(n))
        choices = [a for a in permutations(range(n)) if compatible(a, m)]
        for a, b in product(choices, repeat=2):
            if compatible(a, b):
                check(a, b, m, rng.randrange(n), rng, stats)
    for n in (8, 12, 18):
        blue = tuple(i % 2 for i in range(n))
        p = tuple(i ^ 1 for i in range(n))
        q = tuple((i + (1 if i % 2 else -1)) % n for i in range(n))
        g = inv(
            permutation(
                n,
                [
                    [i for i in range(n) if not blue[i]],
                    [i for i in reversed(range(n)) if blue[i]],
                ],
            )
        )
        a, b, m = check_double(p, q, g)
        for _ in range(3):
            check(a, b, m, rng.randrange(len(a)), rng, stats)
            a, b, m = check_double(m, a, b)
    assert stats["nontrivial S3"] and stats["trivial S3"]
    print("All quartets", stats)


if __name__ == "__main__":
    main()
