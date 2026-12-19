"""Cross-check the A4*C2 presentations and ranks on matched twelve-slot packets."""

from random import Random

from verify_five_directed_returns import parts, plane
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def packets(k):
    e, f = perm(4, (0, 1, 2)), perm(4, (0, 1, 3))
    assert mul(f, e, f, e) == perm(4)
    g = [perm(4)]
    for v in g:
        for p in e, f:
            w = mul(v, p)
            if w not in g:
                g.append(w)
    assert len(g) == 12
    return tuple(
        tuple(12 * r + g.index(mul(v, p)) for r in range(k) for v in g) for p in (e, f)
    )


def cube(e, f, u):
    if not transitive(e, f, u):
        return False
    n = len(e) // 12
    a, b = len(parts(e, u)), len(parts(f, u))
    i, j = ({q: h for h, o in enumerate(parts(g)) for q in o} for g in (e, f))
    assert len({(i[h], j[h]) for h in i}) == 12 * n
    x, y, z = inv(mul(f, e)), inv(e), mul(inv(e), u)
    six = relations((x, y, z), [(1,), (2,), (3,), (2, -1), (3, -1), (2, -3)])
    defect = nullity((x, y, z), six)
    powers = relations((e, f, u), [(1,), (2,), (1, 2), (3,)])
    mixed = relations((e, f, u), [(1, 3), (2, 3)])
    assert nullity((e, f, u), powers) == 5 * n + 1
    assert nullity((e, f, u), powers + mixed) == defect
    w = [
        [1 + i[q], 1 + i[u[q]], 1 + 4 * n + j[q], 1 + 4 * n + j[u[q]]]
        for q in i
        if q < u[q]
    ]
    excess = nullity((perm(4 * n), perm(4 * n)), w) - (n - 1 + a + b)
    # Two identity generators on 4n sites have cycle rank 8n.
    assert excess >= 0
    ok = plane(e, u) and plane(f, u)
    if not defect:
        assert ok and len(parts(x, z)) == a + b - n
    if ok:
        assert cycles(mul(u, e)) == 2 * n + 2 * a
        assert cycles(mul(u, f)) == 2 * n + 2 * b
        assert defect == excess
    return defect == 0


def check_doubles():
    for k in (1, 2, 4, 7):
        e, f = packets(k)
        m = 12 * k

        def both(g, m=m):
            return g + tuple(i + m for i in inv(g))

        # Reversing both cycles is conjugation by the transposition (0 1).
        moves = [(12 * i, 12 * i + 13) for i in range(k - 1)]
        s = perm(m, *moves)
        u = tuple(i + m for i in s) + inv(s)
        assert cube(both(e), both(f), u)


def main():
    check_doubles()
    rng = Random(555)
    for n in (1, 2, 3):
        e, f = packets(n)
        for _ in range(40):
            q = rng.sample(range(len(e)), len(e))
            cube(e, f, perm(len(e), *zip(q[::2], q[1::2])))
    print("Cubic graphs, matching returns, doubled actions and cube ranks passed.")


if __name__ == "__main__":
    main()
