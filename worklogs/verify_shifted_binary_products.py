"""Check the two hub rotations, primitive exponent and the raw positive lists."""

from math import gcd
from random import Random

from verify_all_commuting_registers import invariants
from verify_binary_hubs import action, data, perm
from verify_cross_cycle_label_exchanges import reduced_group
from verify_free_positive_returns import data as free_data
from verify_one_conjugator_words import positive
from verify_residue_complements import cycles, inv, length, mul


def schedule(m, t, second):
    h = 2 * t + second
    b = (-t * pow(h, -1, m)) % m
    if 2 * b >= m:
        b -= m
    left, right = b + 1, b
    if b < 0:
        left, right = -left, -right
    steps = [1, 2] * min(left, right) + [1 if left > right else 2]
    assert abs(steps.count(1) - steps.count(2)) == 1
    out = {}
    i = 0
    for k in steps:
        assert i not in out
        out[i] = k
        i = (i + (t if k == 1 else t + second)) % m
    assert i == 0
    while len(out) < m:
        new = {}
        for i in range(m):
            if i in out:
                continue
            if (i + t) % m in out:
                new[i] = 1
            elif (i + t + second) % m in out:
                new[i] = 2
        assert new
        out.update(new)
    return out


def rotations(m, t, second=None):
    if second is None:
        second = t + 1
    # X_i and Y_i carry the respective triples (A,V,B).
    rho = perm([list(range(3 * i, 3 * i + 3)) for i in range(2 * m)])

    def x(i):
        return 3 * (i % m)

    def y(i):
        return 3 * m + x(i)

    lam = perm(
        [[x(i), y(i) + 2] for i in range(m)]
        + [[y(i) + 1, x(i + t) + 2] for i in range(m)]
        + [[x(i) + 1, y(i + second)] for i in range(m)]
    )
    c = mul(inv(rho), lam)
    steps = schedule(m, t, second)
    triples = []
    for i, k in steps.items():
        d = x(i + t) + 1 if k == 1 else x(i + t + second) + 2
        triples.append([x(i), y(i) + 1, d])
    free = set(range(6 * m)) - {i for triple in triples for i in triple}
    alpha = perm(triples + [[i] for i in free])
    assert length(alpha) + length(mul(inv(alpha), c)) == length(c) == 5 * m
    j = mul(rho, alpha)
    w = [-1, -1, 2] * m + [1, -2, 1] * m
    assert sorted(sum(w[i] for i in cyc) for cyc in cycles(j)) == [-1, 1]
    assert len(cycles(mul(inv(j), rho))) == 4 * m
    assert len(cycles(mul(inv(j), lam))) == 3 * m
    return j, w


def group_rows(pi, t, second=None):
    if second is None:
        second = t + 1
    m = len(pi)
    a = tuple((j + t) % m for j in pi)
    b = tuple(inv(pi)[(j + second) % m] for j in inv(pi))
    rows = [[i + 1, -b[i] - 1] for i in range(m)]
    rows.extend([pi[i] + 1, i + 1, -a[i] - 1, -pi[a[i]] - 1] for i in range(m))
    return len(cycles(a)) + len(cycles(b)) == m + 1, rows


def output(pi, t, second=None):
    if second is None:
        second = t + 1
    m = len(pi)
    n = 2 * m
    p = tuple(i + m for i in pi) + inv(pi)
    T = [0] * (2 * n)
    for i in range(m):
        T[2 * i] = 2 * i
        T[2 * (m + i) + 1] = 2 * (m + pi[i])
        T[2 * (m + (i + second) % m)] = 2 * (m + pi[i]) + 1
        T[2 * ((i + t) % m) + 1] = 2 * inv(pi)[i] + 1
    H, s = data(p, [False] * n, T)
    hub = [
        q
        for i in range(n)
        for q in (8 * n + 4 + 4 * i, 4 * n + 4 + 4 * p[i], 8 * n + 6 + 4 * i)
    ]
    j, w = rotations(m, t, second)
    h = list(H)
    for i, k in enumerate(inv(j)):
        h[hub[i]] = hub[k]
    for c, x in zip(cycles(j), [4 * n, 4 * n + 2], strict=True):
        k = hub[c[0]]
        h[x] = h[k]
        h[k] = x
    return s, action(h, s), w, j


def check(pi, t):
    m = len(pi)
    ok, rows = group_rows(pi, t)
    if not ok:
        return False
    s, v, *_ = output(pi, t)
    z = mul(inv(s), inv(v), s, v)
    assert length(z) == 2 * len(cycles(s)) - 2
    dim, words = positive(v, v, s)
    pin = rows + [[1]]
    if invariants(m, pin) == (0, []):
        assert invariants(dim, words) == (0, [])
        assert free_data(s, v)[0]
    if len(reduced_group(m, rows)[0]) == 1:
        assert not reduced_group(dim, words)[0]
        return True
    return False


def read(s, v):
    # The first length-two cycle of v is positive.
    i = next(c[0] for c in cycles(v) if len(c) == 2)
    sign = {i: True}
    queue = [i]
    for i in queue:
        for j, f in [(v[i], sign[i]), (s[i], not sign[i])]:
            if j not in sign:
                queue.append(j)
            assert sign.setdefault(j, f) == f
    assert len(queue) == len(v)
    vi = inv(v)
    h = tuple(vi[i] if sign[i] else v[i] for i in range(len(v)))
    ci = {i: c for c in cycles(h) for i in c}
    hubs = {j for i in queue if sign[i] and h[s[i]] == s[i] for j in ci[i]}
    si = inv(s)

    def base(i):
        (a,) = [si[k] for k in ci[i] if si[k] not in hubs and s[k] == si[k]]
        return a

    p = {}
    b = {}
    slots = {}
    for i in hubs:
        if h[s[i]] == s[i]:
            continue
        if s[s[i]] in hubs:
            slots[base(s[i])] = i
        else:
            a = h[s[s[i]]]
            p[a] = base(s[i])
            b[a] = base(si[i])
    owner = {i: a for a, i in slots.items()}
    t = {a: owner[si[si[i]]] for a, i in slots.items()}
    x = {a for a in p if t[a] == a}
    assert len(p) == 2 * len(x)
    xy = {p[t[j]]: a for a, j in b.items() if a not in x}
    xb = {j: a for a, j in b.items() if a in x}
    yx = {j: i for i, j in xy.items()}
    ti = {j: i for i, j in t.items()}
    step0 = {i: xb[ti[b[p[xy[i]]]]] for i in x}
    step1 = {i: yx[ti[b[p[i]]]] for i in x}
    step = {step0[i]: step1[i] for i in x}
    order = [min(x)]
    for _ in range(1, len(x)):
        order.append(step[order[-1]])
    assert set(order) == x
    return tuple(order.index(yx[p[i]]) for i in order)


def main():
    rng = Random(164)
    for m in range(1, 36):
        for t in range(m):
            if gcd(3 * t + 1, m) == 1:
                rotations(m, t)
    for pi, t in [
        ((0,), 0),
        ((2, 0, 1), 1),
        ((1, 3, 2, 0), 2),
        ((0, 4, 2, 1, 3), 1),
        ((4, 1, 0, 5, 3, 2), 2),
        ((6, 3, 4, 2, 0, 1, 5), 1),
        ((4, 0, 7, 1, 3, 6, 2, 5), 2),
    ]:
        assert check(pi, t)
        m = len(pi)
        s, v, *_ = output(pi, t)
        z = rng.sample(range(len(v)), len(v))
        out = read(mul(z, s, inv(z)), mul(z, v, inv(z)))
        assert any(
            out == tuple((pi[(j + k) % m] - k) % m for j in range(m)) for k in range(m)
        )
    print("Verified the signed exponent, cycle counts, recovery and group elimination.")


if __name__ == "__main__":
    main()
