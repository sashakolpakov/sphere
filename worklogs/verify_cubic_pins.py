"""Check cubic pin cycles, mixed forest and contracted tree."""

from itertools import permutations, product
from random import Random

from verify_cubic_sequence import rank5
from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_sequence_pins import exchange
from verify_signed_dual_pair import count, cycle_names
from verify_simultaneous_forest import orbits


def join_names(*perms):
    groups = list(range(len(perms[0])))
    for p in perms:
        for i, j in enumerate(p):
            a, b = groups[i], groups[j]
            if a != b:
                groups = [a if z == b else z for z in groups]
    return groups


def verify(g, pi, u, w, I, J):
    n = len(g)
    ui = mul(u, pi)
    wi = mul(w, pi)
    if any(ui[i] in J for i in I):
        return 0
    d = mul(w, inv(u))
    pcube = mul(pi, pi, pi)
    v = mul(u, pcube)
    hnames = orbits(u, pcube)
    o = len(set(hnames))
    triples = [r for r in cycles(pi) if len(r) % 3 == 0]
    beta = 1 + 2 * len(triples) + length(d) - o
    defect = o - count(pi) - beta
    assert min(beta, defect) >= 0
    total = 3 * n + len(I) + len(J)
    news = tuple(range(3 * n, total))
    new1, new2 = news[: len(I)], news[len(I) :]
    sig = tuple((i // 3) * 3 + (i + 1) % 3 for i in range(3 * n)) + news
    a = tuple(i * 3 + 1 for i in range(n))
    b = tuple(i * 3 + 2 for i in range(n))
    c = tuple(i * 3 for i in mul(inv(g), wi))
    t = list(range(total))
    A = list(range(total))
    for i in range(n):
        t[3 * i : 3 * i + 3] = [a[i], b[i], 3 * inv(g)[i]]
        A[3 * i : 3 * i + 3] = [a[ui[i]], b[wi[i]], 3 * pi[i]]
    f = mul(t, A, inv(sig), inv(A))
    for slots, p in [(a, u), (b, d), (c, v)]:
        assert all(f[slots[p[i]]] == slots[i] for i in range(n))
    B = exchange(total, news, [b[ui[i]] for i in I] + [c[i] for i in J])
    m1 = exchange(total, new1, [a[ui[i]] for i in I])
    m2 = exchange(total, new2, [b[ui[i]] for i in J])
    n1 = exchange(total, new1, [a[i] for i in I])
    n2 = exchange(total, new2, [b[i] for i in J])
    bf = mul(B, f)
    contour = mul(bf, m1, m2)
    assert count(contour) == count(bf) - len(news)
    if not prefix(mul(n1, n2), inv(contour)):
        return 0
    # Projection of M,N walks onto the split-triple incidence graph.
    names = cycle_names(pcube)
    tri = {}
    for k, cycle in enumerate(triples):
        for i in cycle:
            tri[i] = k

    constraints = []
    for r in cycles(pi):
        row = [0] * n
        for i in range(3):
            row[hnames[r[i % len(r)]]] += 1
        constraints.append(row)
    free = o - rank5([row[:] for row in constraints])
    for i in I + J:
        row = [0] * n
        row[hnames[i]] = 1
        constraints.append(row)
    residual = o - rank5(constraints)
    assert free - residual <= beta
    labels = cycle_names(bf)
    vertex = [None] * total
    for i in range(n):
        for site, val in [
            (a[i], ("c", hnames[i])),
            (b[i], ("d", cycle_names(d)[i])),
            (c[i], ("c", hnames[i])),
        ]:
            if vertex[labels[site]] is not None:
                assert vertex[labels[site]] == val
            vertex[labels[site]] = val
    # Direct substitution in (9) checks the endpoints and changed potentials.
    for starts, marks, m, nn, islast in [
        (new1, I, m1, n1, False),
        (new2, J, m2, n2, True),
    ]:
        for start, i in zip(starts, marks, strict=True):
            uidx = ui[i]
            assert hnames[uidx] == hnames[pi[i]]
            if i not in tri:
                assert hnames[i] == hnames[uidx]
            sc = ("c", hnames[i])
            tc = ("c", hnames[uidx])
            sd = ("d", cycle_names(d)[uidx])
            td = ("d", cycle_names(d)[i])
            actual = tuple(vertex[labels[j]] for j in (start, m[start], nn[start]))
            assert actual == ((sc, sd, td) if islast else (sd, tc, sc))
    rows = []
    for i in range(n):
        seq = [i, pi[i], ui[pi[i]]]
        row = [0] * n
        if seq[1] in I:
            row[seq[1]] = 1
        elif seq[2] in J:
            row[seq[2]] = 1
        else:
            for x in seq:
                row[x] += 1
        rows.append(row)
    if rank5(rows) != n:
        return 0
    assert defect == 0 and free == beta and residual == 0
    cluster = join_names(u, pcube, d)
    assert len(set(cluster)) == o - length(d)
    F = mul(n2, bf, m1)
    assert count(F) == count(bf) - len(news)
    assert prefix(mul(m2, n1), inv(F))
    pins = set(I) | set(J)
    assert all(cluster[i] == cluster[pi[i]] for i in pins)
    extra = 0
    for cycle in triples:
        used = {names[i] for i in cycle if i in pins}
        extra += min(len(used), 2)
    assert extra == beta
    return (
        (1 if I else 0) + (2 if J else 0) + (4 if beta else 0) + (8 if length(d) else 0)
    )


def check():
    rng = Random(731)
    found = 0
    for n in range(1, 6):
        g = clock(n)
        pref = [u for u in permutations(range(n)) if prefix(u, g)]
        assignments = list(product(range(3), repeat=n))
        for pi in permutations(range(n)):
            for u in pref:
                w = mul(g, inv(mul(pi, u, pi, pi)))
                if prefix(w, g) and prefix(u, w):
                    for schedule in (
                        assignments if n <= 4 else rng.sample(assignments, 40)
                    ):
                        i = [l for l, x in enumerate(schedule) if x == 1]
                        j = [l for l, x in enumerate(schedule) if x == 2]
                        found |= verify(g, pi, u, w, i, j)
    assert found == 15
    print("Verified the mixed contour, projected walks and cubic tree recovery.")


if __name__ == "__main__":
    check()
