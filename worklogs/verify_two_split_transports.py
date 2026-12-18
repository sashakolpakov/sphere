"""Two registrations, identical split coefficients, full Tietze eliminations."""

from verify_imprimitive_quartic_factors import clock, lift, planar
from verify_many_cubic_cycles import WORD, B, D, F, H, Q
from verify_opposite_quartic_conjugations import chain, reduced
from verify_quartic_rail_equation import inv
from verify_schreier_fibre_forests import ct
from verify_split_cubic_clock import back, product, pure


def eliminate(rows, n):
    live = set(range(1, n + 1))
    while live:
        rows.sort(key=len)
        for idx, row in enumerate(rows):
            pivot = next((j for j in row if row.count(j) + row.count(-j) == 1), None)
            if pivot is not None:
                break
        else:
            raise AssertionError("No single-occurrence pivot")
        live.remove(abs(pivot))
        rows.pop(idx)
        pos = row.index(pivot)
        rest = row[pos + 1 :] + row[:pos]
        replace = {pivot: back(rest), -pivot: rest}
        rows = [reduced(k for x in row for k in replace.get(x, (x,))) for row in rows]
    assert not any(rows)


def check(c, expected):
    a = [6, 1, 3, 5, 0, 2, 4]
    j = [0, 1, 2, 4, 3, 6, 5]
    r = [1, 0, 2, 3, 4, 5, 6]
    s = [6, 1, 2, 3, 4, 5, 0]
    ell = clock(7)
    idle = list(range(7))
    i = chain(inv(a), inv(j), a)
    x = chain(inv(s), r, s)
    b = chain(r, s, a)
    assert planar(inv(i))
    assert ct(r) + ct(s) + ct(j) + ct(chain(inv(j), inv(s), inv(r), ell)) == 22
    assert chain(b, x, inv(b)) == s
    assert chain(c, x, inv(c), s, c) == b
    u = chain(b, inv(c))
    assert chain(u, u, u) == chain(c, c, c) == idle and chain(s, u, s) == inv(u)

    def make(z, changes):
        return lift(z, [changes.get(t, idle) for t in idle])

    big_b = make(B, {3: inv(s), 5: s, 6: r})
    big_f = make(F, {})
    big_d = make(D, {0: inv(s), 6: chain(s, j)})
    big_h = make(H, {2: i})
    big_l = clock(49)
    for y, w in [(big_b, big_d), (big_f, big_h)]:
        assert ct(y) + ct(w) + ct(chain(inv(w), inv(y), big_l)) == 99
    big_u = chain(inv(big_b), big_f, big_b)
    big_t = chain(big_u, inv(big_f), big_l)
    big_k = chain(big_u, big_h, inv(big_u))

    ss = chain(s, a)
    n = chain(inv(a), inv(ss))
    g = chain(c, inv(s), inv(r))
    e = chain(inv(a), inv(c), inv(s))
    f = chain(inv(g), inv(e))
    shifts = [a, n, e, f, c, g, ss]
    big_q = lift(Q, shifts)
    big_p = chain(big_q, big_t)
    assert big_p[0] == 0
    assert chain(big_p, big_p, big_p) == chain(big_q, big_q, big_q) == list(range(49))
    assert chain(inv(big_q), inv(big_d), big_q) == big_k
    data = dict(zip("bfqphd", [big_b, big_f, big_q, big_p, big_h, big_d]))
    assert (
        ct(chain(*(data[k] if k.islower() else inv(data[k.lower()]) for k in WORD)))
        == expected
    )

    named = {
        name: (shift, [(7 * j0 + t + 1,) for j0 in idle])
        for t, (name, shift) in enumerate(zip("ANEFCGS", shifts))
    }
    named.update({name: pure(shift) for name, shift in zip("lirsj", [ell, i, r, s, j])})

    checks = [
        ("lAlAl", "iANsj"),
        ("rGrF", "SA"),
        ("sCsS", "GF"),
        ("NrGr", "EG"),
        ("sSEs", "srFE"),
        ("rFNr", "rsCC"),
        ("EsCs", "NSs"),
    ]
    rels = []
    for k0 in range(49):
        t = k0 % 7

        left, right = checks[t]
        v1, lab1 = product(*(named[k] for k in left))
        v2, lab2 = product(*(named[k] for k in right))
        assert v1 == v2
        pre = big_q[k0] // 7
        lhs = lab1[pre]
        rhs = lab2[pre]
        if not k0:
            assert lhs[0] == 1
            lhs = lhs[1:]
        start = big_p[k0]
        other = big_q[inv(big_d)[k0]]
        assert lhs == ((start + 1,) if k0 else ()) + (big_p[start] + 1,)
        assert rhs == (other + 1, big_q[other] + 1)
        rels.append(lhs + back(rhs))
    eliminate(rels, 49)
    return big_p, big_q, big_t, big_d, big_k


if __name__ == "__main__":
    first = check([0, 4, 3, 5, 6, 2, 1], 1)
    second = check([6, 1, 3, 5, 0, 2, 4], 1)
    third = check([1, 4, 3, 5, 0, 2, 6], 3)
    assert first[2:] == second[2:] == third[2:]
    assert first[1] != second[1]
    print(
        "Two passes and a failed second return. All three groups eliminated on 49 letters."
    )
