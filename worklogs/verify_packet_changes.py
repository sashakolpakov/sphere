"""Test arbitrary local frames, transport equations, and the real direct sum."""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from random import Random

rng = Random(80837)
stats = Counter()
idx = range(4)
all_roles = list(permutations(idx))


def parity(p):
    return sum(x > y for i, x in enumerate(p) for y in p[i + 1 :]) % 2


def inverse(p):
    return {v: k for k, v in p.items()}


def mul(p, q):
    return {k: p[v] for k, v in q.items()}


def swap(n, i, j):
    return {k: j if k == i else i if k == j else k for k in range(n)}


def basis(maps):
    unseen = set(maps[0])
    while unseen:
        s = unseen.pop()
        todo = [s]
        part = {s}
        while todo:
            x = todo.pop()
            for p in maps:
                y = p[x]
                if y in unseen:
                    unseen.remove(y)
                    part.add(y)
                    todo.append(y)
        yield part


def rank(cols):
    pivots = {}
    for col in cols:
        v = {i: Fraction(1) for i in col}
        while v:
            i = min(v)
            if i not in pivots:
                pivots[i] = v
                break
            z = pivots[i]
            f = v[i] / z[i]
            for j, a in z.items():
                v[j] = v.get(j, 0) - a * f
                if not v[j]:
                    del v[j]
    return len(pivots)


def check(n):
    # Global corner frame first. Four distinct transpositions share
    # one packet name. A face l may independently move the name l.
    A = [swap(n, i, 4) for i in idx]
    D = []
    for l in idx:
        rest = [l, *range(5, n)]
        mix = rest[:]
        rng.shuffle(mix)
        d = {t: t for t in range(n)}
        d.update(zip(rest, mix))
        D.append(d)
    packets = list(range(2 * n))
    frames = {}
    v = {}
    vp = {}
    for side in range(2):
        choices = [p for p in all_roles if parity(p) == side]
        joint = rng.choice(choices)
        for t in range(n):
            frames[t + side * n] = joint if t <= 4 else rng.choice(choices)
    altD = [mul(A[(l + 1) % 4], mul(D[l], inverse(A[(l + 1) % 4]))) for l in idx]
    for table, match in [(D, v), (altD, vp)]:
        for t in range(n):
            for ww in all_roles:
                if parity(ww):
                    continue
                i, j, k, l = ww
                target = table[l][t] + n
                r = tuple(frames[t][x] for x in ww)
                s = tuple(frames[target][x] for x in (j, i, k, l))
                match[t, r] = target, s
                match[target, s] = t, r
    # The new matching is initially in its own packet names. Pull it
    # back by the first corner of each locally relabelled flag.
    psi = {}
    for t, r in v:
        j = frames[t].index(r[0])
        psi[t, r] = A[j][t % n] + (t // n) * n, r
    vp = mul(inverse(psi), mul(vp, psi))
    assert all(vp[z][1] == v[z][1] for z in v)
    a = {(t, (i, j, k, l)): (t, (j, k, i, l)) for t, (i, j, k, l) in v}
    u = {(t, (i, j, k, l)): (t, (j, i, l, k)) for t, (i, j, k, l) in v}
    mu = mul(vp, v)
    sigma = mul(u, v)
    kappa = mul(a, v)
    ap = mul(kappa, vp)
    up = mul(sigma, vp)
    assert mul(mu, sigma) == mul(sigma, mu)
    assert mul(ap, mul(ap, ap)) == {z: z for z in v}
    assert mul(psi, ap) == mul(a, psi) and mul(psi, up) == mul(u, psi)
    # Re-identify all P's from the flags alone in the gauge P_0=id.
    M = defaultdict(dict)
    for (t, r), (q, s) in mu.items():
        assert r == s
        M[r[0], r[1]][t] = q
    P = [{t: t for t in packets}, M[0, 1], M[0, 2], M[0, 3]]
    for i, j in permutations(idx, 2):
        assert M[i, j] == mul(inverse(P[i]), P[j])
    newpsi = {(t, r): (P[r[0]][t], r) for t, r in v}
    assert mul(newpsi, ap) == mul(a, newpsi) and mul(newpsi, up) == mul(u, newpsi)
    transports = defaultdict(dict)
    for (t, (i, j, k, l)), (q, (y, x, z, w)) in v.items():
        b = dict(zip((i, j, k, l), (x, y, z, w)))
        phi = tuple(b[j] for j in idx)
        assert parity(phi) == 1
        assert transports[l, phi].setdefault(t, q) == q
    for (l, phi), d in transports.items():
        copies = []
        for i in idx:
            if i == l:
                continue
            copies.append({P[i][t]: P[phi[i]][q] for t, q in d.items()})
            for j in idx:
                if j in (l, i):
                    continue
                assert all(d[M[i, j][t]] == M[phi[i], phi[j]][q] for t, q in d.items())
        assert copies[0] == copies[1] == copies[2]
    H = list(basis(P))
    HL = [
        list(basis([M[i, j] for i, j in combinations(idx, 2) if l not in (i, j)]))
        for l in idx
    ]
    assert rank([c for h in HL for c in h]) == sum(map(len, HL)) - 3 * len(H)
    # Check the four separately type-dependent neighbor readings.
    cells = {t: j for j, h in enumerate(H) for t in h}
    for l in idx:
        value = {
            t: (phi, cells[q])
            for (ll, phi), d in transports.items()
            if ll == l
            for t, q in d.items()
        }
        assert all(len({value[t] for t in part}) == 1 for part in HL[l])
    stats["systems"] += 1
    stats["roles"] += len(mu)
    stats["moved"] += sum(i != j for i, j in mu.items())
    stats["partial transports"] += len(transports)
    stats["independent extra dimensions"] += sum(map(len, HL)) - 4 * len(H)


if __name__ == "__main__":
    for n in range(6, 20):
        for _ in range(3):
            check(n)
    print(stats)
