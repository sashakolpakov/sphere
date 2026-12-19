"""Verify the fixed P action, the sign quotient and all seven-cycle words."""

from itertools import combinations

from verify_involution_square_trees import construct, flag_matchings, regina, word_group
from verify_ternary_symmetric_fibres import group, perm, product, r, s, t
from verify_visible_component_pins import cycles, inverse, orbit_labels


def check_signs():
    gen = {"r": (r, (0,) * 6), "s": (s, (0, 0, 0, 1, 0, 1))}
    signs = group(gen.values())
    assert len(signs) == 96 and len({v for v, _ in signs}) == 24
    v, a = tuple(range(6)), (0,) * 6
    for j in "rsrrsrrsrsrs":
        x, b = gen[j]
        v, a = product(v, x), tuple(a[i] ^ b[v[i]] for i in range(6))
    assert (v, a) == (t, (1,) * 6)


def check_words():
    for count in range(1, 4):
        for sent in combinations(range(3), count):
            for swap in range(2 if count == 1 else 1):
                y = perm(
                    10,
                    *[(i, j + 7) for j, i in enumerate(sent)],
                    tuple(set(range(3)) - set(sent)) if swap else (),
                )
                p = perm(10, tuple(range(7)))
                u = product(y, p, y)
                words = {"R": p, "r": inverse(p), "T": u, "t": inverse(u)}
                if count == 1:
                    word = ["RRtRtt", "RRTRT", "RRttRt"][sent[0]] if swap else "Rt"
                elif count == 2:
                    word = "RTrtRTrt" if sent == (0, 2) else "RRRTTRRTT"
                else:
                    word = "RRRTrTRRRTT"
                f = product(*(words[ch] for ch in reversed(word)))
                moved = {i for i, j in enumerate(f) if i != j}
                assert len(moved) == 3 and min(moved) < 7 <= max(moved)


def check_lift(y, z, k):
    n = len(z)
    e = tuple(range(n))

    def lift(base, perms):
        return tuple(n * base[a] + i for a in range(6) for i in perms[a])

    rr = lift(r, [e] * 6)
    ss = lift(s, [y, inverse(y), e, inverse(z), e, z])
    tt = lift(t, [inverse(k)] * 3 + [k] * 3)
    ident = tuple(range(6 * n))
    assert product(rr, rr, rr) == product(ss, ss) == product(tt, tt) == ident
    assert product(rr, tt, rr, tt) == product(ss, tt, ss, tt, ss, tt) == ident
    assert orbit_labels(rr, ss)[1] == 1
    p = product(rr, ss)
    assert len(cycles(p)) == n + 2
    assert p[:n] == inverse(y)
    assert p[3 * n : 4 * n] == tuple(3 * n + i for i in z)
    fourth = product(p, p, p, p)
    assert fourth[n : 2 * n] == tuple(n + i for i in product(inverse(z), y))
    assert [
        j for j in range(6) if fourth[j * n : (j + 1) * n] == ident[j * n : (j + 1) * n]
    ] == [0]


def check_insertions(b, y, z):
    n = len(b)
    fixed = {i for i in range(n) if i == b[i]}
    ports = [
        min(fixed.intersection(c))
        for c in cycles(z)
        if len(c) == 3 and fixed.intersection(c)
    ]
    h, j = ports[:2]
    parity = (n - len(cycles(z))) % 2
    q = n + 5 - parity
    extra = tuple(range(n, q))
    b1 = b + extra
    y1 = y + extra
    z1 = product(
        perm(q, (h, n, n + 1, n + 2, n + 3), (j, n + 4) if not parity else ()),
        z + extra,
    )
    k = product(z1, b1)
    assert (q - len(cycles(z1))) % 2 == 1 and (q - len(cycles(y1))) % 2 == 0
    assert all(z1[i] == z[i] for i in range(n) if i not in fixed)
    assert product(inverse(z1), k) == b1
    assert product(k, k) == product(z1, k, y1)
    assert set(map(len, cycles(k))) <= set(range(12, 27))
    assert orbit_labels(y1, z1)[1] == 1
    assert sum(len(cycles(f)) for f in (y1, z1, product(z1, y1))) == q + 2
    m = product(*([z1] * 36))
    assert m == perm(q, (z[h], z[z[h]], h, n, n + 1, n + 2, n + 3))
    assert word_group(q, k, z1).countGenerators() == 0
    check_lift(y1, z1, k)
    print(f"Verified {n} -> {q} names and degree {6 * q}.")


if __name__ == "__main__":
    check_signs()
    check_words()
    b = perm(8, (1, 3), (4, 6))
    z = perm(8, (0, 1, 2), (3, 4, 5), (6, 7))
    k = product(z, b)
    check_insertions(b, product(inverse(k), b, k), z)
    for example in (regina.Example3.threeSphere(), regina.Example3.simplicialSphere()):
        rows = flag_matchings(example)
        rows = (tuple(range(len(rows[0]))), *rows)
        b, y, z, _, pairs = construct(tuple(rows[i] for i in (3, 0, 2, 1)))
        assert pairs == 180 * example.size()
        check_insertions(b, y, z)
