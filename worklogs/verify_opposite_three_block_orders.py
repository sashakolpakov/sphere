"""Check the opposite-order incidence identity and the alignment bound."""

from random import Random

from verify_five_directed_returns import parts
from verify_three_layer_character_defects import (
    centralizer,
    dimensions,
    lattice_dimension,
    rank,
    sample,
)
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def length(p):
    return len(p) - cycles(p)


def nullity(*args):
    rows = [[i + 1 for i in orbit] for p in args for orbit in parts(p)]
    return len(args[0]) - rank(rows)


def align(j, x):
    d = len(j)
    s = j
    while cycles(s) > 1:
        names = {i: k for k, row in enumerate(parts(s)) for i in row}
        a, b = next(
            (
                (row[0], i)
                for row in parts(mul(x, s))
                for i in row
                if names[i] != names[row[0]]
            ),
            (parts(s)[0][0], parts(s)[1][0]),
        )
        s = mul(s, perm(d, (a, b)))
    assert length(mul(inv(j), s)) + length(mul(x, s)) == length(mul(x, j)) + 2 * (
        len(parts(x, j)) - 1
    )
    return s


def opposite(s, q):
    d = len(s)
    u, v = mul(inv(s), q), mul(inv(s), inv(q))
    p, h = mul(inv(q), s), mul(inv(q), inv(s))
    assert u == inv(p) and v == mul(inv(s), h, s)
    f = mul(inv(u), v)
    assert f == mul(inv(q), inv(q))
    nodes = parts(u, v)
    component = {i: j for j, row in enumerate(nodes) for i in row}
    remaining = set(range(d))
    recovered = [None] * d
    edges = []
    for face in parts(f):
        i = face[0]
        if i not in remaining:
            continue
        # Recover an odd cycle without any arrow, or a double face from one.
        if q[i] in face:
            assert len(face) % 2
            for k, a in enumerate(face):
                recovered[a] = face[(k + len(face) // 2) % len(face)]
                remaining.remove(a)
        else:
            j = q[i]
            edges.append((component[i], component[j]))
            for k, a in enumerate(face):
                recovered[a] = j
                recovered[j] = face[k - 1]
                remaining.remove(a)
                remaining.remove(j)
                j = f[j]
    assert not remaining and tuple(recovered) == q and s == mul(q, inv(u))
    seen = {0}
    while len(seen) < len(nodes):
        old = len(seen)
        for a, b in edges:
            if a in seen or b in seen:
                seen.update((a, b))
        assert len(seen) > old
    beta = len(edges) - len(nodes) + 1
    genus2 = d + 2 * len(nodes) - cycles(u) - cycles(v) - cycles(f)
    assert beta >= 0 and genus2 >= 0 and genus2 % 2 == 0
    assert nullity(q, p, h) == beta + genus2
    return beta, genus2


def check(p, e, f, j, rho, mode):
    n = len(p)
    h = mul(p, f)
    q = mul(j, inv(p))
    x = mul(q, h)
    s = align(j, x)
    a = tuple(range(n, 2 * n)) + tuple(range(n)) + tuple(2 * n + i for i in h)
    A = tuple(n + i for i in p) + p + tuple(2 * n + i for i in rho)
    b = mul(inv(p), inv(p)) + tuple(range(2 * n, 3 * n)) + tuple(range(n, 2 * n))
    B = mul(p, e) + tuple(2 * n + i for i in q) + tuple(n + i for i in q)
    assert transitive(a, A, b, B)
    assert mul(a, A) == mul(A, a) and mul(b, B) == mul(B, b)
    r = len(parts(mul(b, B, a, inv(b)), mul(b, A)))
    if e == rho == perm(n):
        assert r == len(parts(j, x))
    _, _, special = dimensions(a, A, b, B, p)
    b1 = lattice_dimension((a, A, b, B), mode)
    k = nullity(q, p, h)
    cost = length(mul(x, j)) + 2 * (len(parts(x, j)) - 1)
    assert k - length(e) - length(rho) <= special <= b1 + r - 1
    if e == rho == perm(n):
        assert special == k
    beta, g2 = opposite(s, q)
    assert abs(k - beta - g2) <= cost


if __name__ == "__main__":
    rng = Random(97712)
    seen = set()
    for n in range(1, 21):
        s = perm(n, tuple(range(n)))
        for k in range(12):
            q = tuple(rng.sample(range(n), n))
            beta, g2 = opposite(s, q)
            seen.add((bool(beta), bool(g2)))
            if k >= 6 or n > 11:
                continue
            p, e, t = sample(rng, n, k)
            h = mul(p, t)
            rho = centralizer(dict(enumerate(h)), rng)
            rho = tuple(rho[i] for i in range(n))
            if k % 2 == 0:
                e = rho = perm(n)
            j = tuple(rng.sample(range(n), n))
            if k == 0:
                j = s
                t = mul(inv(s), inv(s))
            if not transitive(p, e, t, j, rho):
                j = s
            check(p, e, t, j, rho, k % 3)
    assert len(seen) == 4
    print("240 opposite-order checks and 66 three-block quotient checks passed.")
