"""Check both readings of the chain mother and the independent five-name extensions."""

from itertools import pairwise, product
from random import Random

from verify_individual_cycle_thinning import rotations
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    transitive,
)


def reduce_word(w):
    r = []
    for t in w:
        if r and t == -r[-1]:
            r.pop()
        else:
            r.append(t)
    return r


def ring(
    n,
    k,
):
    def link(t, i, j):
        return (2 * i + t - 1) * n + (j % n)

    seq = [[[link(1, 0, -j) for j in range(n)]], [[link(0, k, j) for j in range(n)]]]
    for i in range(1, k + 1):
        e = 1 if i % 2 else -1
        for j in range(n):
            ls = (
                [link(0, i - 1, j)] * (i > 1)
                + [link(1, i - 1, j + e)]
                + [link(1, i, j)] * (i < k)
                + [link(0, i, j)]
            )
            seq[i % 2].append(ls[::e])
    a, b = [rotations(ls) for ls in seq]
    return a, b


def pair(ps):
    n, k = len(ps[0]), len(ps)
    return perm(
        2 * n * k,
        *(
            (2 * i * n + (j + (-1) ** i) % n, (2 * i + 1) * n + p[j])
            for i, p in enumerate(ps)
            for j in range(n)
        ),
    )


def norm(ps):
    k, n = len(ps), len(ps[0])
    ds = [None] * (k + 2)
    ds[0] = ds[-1] = perm(n)
    c = perm(n, tuple(range(n)))
    ms = [mul(p, inv(c) if i % 2 == 0 else c) for i, p in enumerate(ps)]
    for i in range(1, k, 2):
        ds[i + 1] = mul(ms[i - 1], ds[i - 1])
        j = k + 1 - i
        ds[j - 1] = mul(inv(ms[j - 1]), ds[j + 1])
    return [mul(inv(d), p, d) for p, d in zip(ps, ds[1:-1])], ds


def seq_defect(rs):
    n = len(rs[0])
    c = perm(n, tuple(range(n)))
    out = []
    for seq in ([inv(c)] + rs[1::2] + [perm(n)], [c] + rs[-2::-2] + [perm(n)]):
        out.append(sum(n - cycles(mul(inv(x), y)) for x, y in pairwise(seq)) - n + 1)
    return out


def recover(rs, z):
    n = len(z)
    c = perm(n, tuple(range(n)))
    ds = [perm(n), z]
    ps = []
    for i, r in enumerate(rs):
        p = mul(ds[-1], r, inv(ds[-1]))
        ps.append(p)
        ds.append(mul(p, inv(c) if i % 2 == 0 else c, ds[-2]))
    return ps, ds


def test_group(ps):
    n = len(ps[0])
    a = [[] for _ in range(n)]
    b = [[i + 1] for i in range(n)]
    for i, p in enumerate(ps):
        t = [None] * n
        for j in range(n):
            h = (j + (-1) ** (i + 1)) % n
            t[p[h]] = reduce_word(a[j] + inverse(b[h]) + b[p[h]])
        a, b = b, t
    return b


def verify(ps):
    k, n = len(ps), len(ps[0])
    c = perm(n, tuple(range(n)))
    rs, ds = norm(ps)
    assert recover(rs, ds[1]) == (ps, ds)
    a, b = ring(n, k)
    t = pair(ps)
    h = 2 * k * n
    assert transitive(a, b) and transitive(a, t) and transitive(b, t)
    assert cycles(a) == cycles(b) == k * n // 2 + 1
    assert cycles(t) == k * n and mul(t, t) == perm(h)
    assert mul(a, b) == tuple(i + n if (i // n) % 2 == 0 else i - n for i in range(h))
    for r, e in zip((a, b), seq_defect(rs)):
        assert cycles(r) + cycles(t) + cycles(mul(r, t)) == h + 2 - e
    # X_1(j) is the label ending at Z j on row one.
    u = [[] for _ in range(n)]
    v = [[i + 1] for i in ds[1]]
    for i, r in enumerate(rs, 1):
        s = mul(inv(ds[i]), inv(c) if i % 2 else c, ds[i - 1])
        u, v = v, [reduce_word(u[j] + inverse(v[y]) + v[r[y]]) for j, y in enumerate(s)]
    assert v == test_group(ps)
    return rs, ds[1], v


def binary(bits):
    n = 5 * len(bits)

    def local(bit):
        if bit:
            return perm(5, (0, 3), (2, 4)), perm(5, (1, 3))
        return perm(5, (0, 2), (1, 4)), perm(5, (0, 4))

    def join(indices):
        return tuple(
            (x - 3) % 5 + 5 * i
            for i, sub in enumerate(indices)
            for x in sub[3:] + sub[:3]
        )

    w, v = map(join, zip(*(local(b) for b in bits)))
    c = perm(n, tuple(range(n)))
    ps = [mul(inv(c), w, c), v]
    rs, z, words = verify(ps)
    assert rs == [
        join([perm(5, (0, 1), (2, 4))] * len(bits)),
        join([perm(5, (2, 4))] * len(bits)),
    ]
    assert seq_defect(rs) == [0, 0]
    assert z == mul(inv(c), inv(v))
    eliminate(words, n)
    return z


if __name__ == "__main__":
    rng = Random(18306)
    for k in (2, 4, 6, 8):
        for n in range(1, 13):
            for _ in range(5):
                verify([tuple(rng.sample(range(n), n)) for _ in range(k)])
    for m in range(1, 7):
        assert len({binary(bits) for bits in product(range(2), repeat=m)}) == 2**m
    print("240 chain identities and 126 concatenated passing actions verified.")
