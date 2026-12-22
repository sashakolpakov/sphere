"""Check noncommuting substitutions, exact permutation orders, and readback."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_two_hub_rotations import c, cyc, inv, mul, o, orbs


def A(i):
    return 2 * i


def B(i):
    return 2 * i + 1


def first(U, bit):
    z = []
    for i in range(bit, len(U), 2):
        j = U[i]
        while j % 2 != bit:
            j = U[j]
        z.append(j // 2)
    return tuple(z)


def data(U):
    J = tuple(i ^ 1 for i in range(len(U)))
    a = first(mul(J, U), 0)
    n = mul(first(U, 0), first(U, 1))
    k = c(mul(J, U)) - c(a)
    return a, n, c(mul(inv(a), n)), k, o(U, J)


def word(*pieces):
    out = []
    for p in pieces:
        for x in p:
            if out and out[-1] == -x:
                out.pop()
            else:
                out.append(x)
    return tuple(out)


def relations(U, values):
    out = []
    for i, j in enumerate(U):
        rhs = tuple(-x for x in reversed(values[j]))
        out.append(word(values[i], values[i - 1] if i % 2 else (), rhs))
    return out


def orbit_partition(a, n):
    return {frozenset(g) for g in orbs(a, n)}


def insertion(U, i, before, stats):
    a, n, faces, hidden, comp = data(U)
    j = len(U) // 2
    k = j + 1
    d = j + 2
    values = [(i + 1,) for i in range(len(U))]
    original = relations(U, values)
    W = list(range(2 * d))
    W[: len(U)] = U
    aa, nn = a + (j, k), n + (j, k)
    if before:
        pred = inv(U)[B(i)]
        W[pred], W[A(j)] = A(j), B(i)
        W[A(k)], W[B(j)], W[B(k)] = B(j), B(k), A(k)
        other = U[B(i)]
        while other % 2:
            other = U[other]
        other //= 2
        aa = mul(cyc(d, (i, k, j)), aa)
        nn = mul(cyc(d, (other, j, k)), nn)
        y = B(i) + 1
        values += [(y,), (-y,), (-y,), ()]
        stats["coincident before"] += int(i == other)
    else:
        old = U[A(i)]
        W[A(i)], W[B(j)] = B(j), old
        W[A(j)], W[B(k)], W[A(k)] = B(k), A(k), A(j)
        back = inv(U)
        other = back[A(i)]
        while other % 2 == 0:
            other = back[other]
        other //= 2
        aa = mul(aa, cyc(d, (i, j, k)))
        nn = mul(nn, cyc(d, (other, k, j)))
        values += [(), (old + 1,), (), ()]
        stats["coincident after"] += int(i == mul(inv(a), n)[other])
    W = tuple(W)
    assert relations(W, values) == original + [()] * 4
    assert data(W) == (aa, nn, faces, hidden + 1, comp)
    assert c(W) == c(U) + 1
    parts = orbit_partition(a, n)
    hit = {g for g in parts if i in g or other in g}
    merged = frozenset((j, k)).union(*hit)
    assert orbit_partition(aa, nn) == (parts - hit) | {merged}
    stats["mergers"] += int(len(hit) == 2)
    return W


def check(U, rng, stats):
    if any(len({i % 2 for i in orb}) < 2 for orb in orbs(U)):
        return
    m = len(U) // 2
    a, n, faces, hidden, comp = data(U)
    stats["inputs"] += 1
    stats["multiple components"] += int(comp > 1)
    stats["strict change"] += int(o(a, n) > comp)
    W = U
    for i in rng.sample(range(m), m):
        j = len(W) // 2
        W = insertion(W, i, True, stats)
        W = insertion(W, j, False, stats)
    aa, nn, ff, kk, cc = data(W)
    assert (o(aa, nn), ff, kk, cc) == (comp, faces, hidden + 2 * m, comp)
    assert c(W) == c(U) + 2 * m and len(W) == 10 * m
    names = rng.sample(range(5 * m), 5 * m)
    lab = tuple(2 * j + i for j in names for i in range(2))
    relabelled = mul(lab, W, inv(lab))
    recovered = {}
    for orb in orbs(relabelled):
        if len(orb) == 3:
            continue
        assert len(orb) >= 4
        # The two letters to drop are the A and first B in every ABB.
        lost = set()
        for i, x in enumerate(orb):
            if x % 2 and orb[i - 1] % 2:
                assert orb[i - 2] % 2 == orb[(i + 1) % len(orb)] % 2 == 0
                lost.update((orb[i - 2], orb[i - 1]))
        keep = tuple(x for x in orb if x not in lost)
        recovered.update(zip(keep, keep[1:] + keep[:1]))
    assert recovered == {lab[i]: lab[j] for i, j in enumerate(U)}


def main():
    rng = Random(4832043)
    stats = Counter()
    for m in range(1, 4):
        for U in permutations(range(2 * m)):
            check(U, rng, stats)
    for m in range(4, 14):
        for _ in range(65):
            check(tuple(rng.sample(range(2 * m), 2 * m)), rng, stats)
    check(cyc(6, (0, 3, 5, 4, 2, 1)), rng, stats)
    check(cyc(4, (0, 1, 2, 3)), rng, stats)
    assert all(
        stats[key]
        for key in (
            "coincident before",
            "coincident after",
            "mergers",
            "multiple components",
            "strict change",
        )
    )
    print(stats)


if __name__ == "__main__":
    main()
