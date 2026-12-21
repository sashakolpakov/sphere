"""Check insertion at several interior occurrences of the same layer."""

from itertools import combinations, pairwise, permutations, product
from random import Random

from verify_radius_two import criteria
from verify_residue_complements import clock, cycles, inv, length, mul, prefix
from verify_signed_dual_pair import count, cycle_names


def exchange(total, before, after):
    result = list(range(total))
    for i, j in zip(before, after, strict=True):
        assert result[i] == i and result[j] == j and i != j
        result[i], result[j] = j, i
    return tuple(result)


def verify(seq, ell, selected):
    n, k = len(seq[0]), len(seq)
    total = n * k + len(selected)
    new = tuple(range(n * k, total))
    old = tuple(range(n * k))
    t = tuple(i + 1 if (i + 1) % k else ((i // k - 1) % n) * k for i in old) + new
    a = tuple(seq[(i + 1) % k][i // k] * k + (i + 1) % k for i in old) + new
    sigma = tuple((i // k) * k + (i + 1) % k for i in old) + new
    b = tuple(i * k + ell - 1 for i in selected)
    u = mul(a, sigma, inv(a))
    v = mul(t, inv(u))
    m = exchange(total, new, [a[i] for i in b])
    nn = exchange(total, new, [t[i] for i in b])
    w = exchange(total, new, [t[a[i]] for i in b])
    d = mul(w, v)
    dm = mul(d, m)
    test = prefix(nn, inv(dm))
    assert count(dm) == count(d) - len(selected)
    if len(selected) == 1:
        names = cycle_names(v)
        assert test == (names[t[b[0]]] == names[a[b[0]]])
    if all(seq[ell][i] == i for i in selected):
        assert test
    tt = mul(nn, t)
    aa = mul(m, a)
    uu = mul(aa, sigma, inv(aa))
    assert mul(tt, inv(uu)) == mul(nn, dm)
    assert test == criteria(tt, sigma, aa)
    tau = mul(inv(sigma), t)
    newtau = mul(inv(sigma), tt)
    rows = mul(tau, a)
    newrows = mul(newtau, aa)
    swap = exchange(total, new, b)
    assert newrows == mul(swap, rows, swap)
    assert all(newrows[i] == i for i in b)
    for row in cycles(rows[: n * k]):
        (head,) = [i for i in row if i % k == k - 1]
        j = head // k
        idx = row.index(head)
        for i, p in zip(row[idx:] + row[:idx], seq, strict=True):
            assert i // k == j
            j = p[j]
    return test and any(seq[ell][i] != i for i in selected)


def repeated():
    from verify_positive_sequence import power
    from verify_simultaneous_forest import orbits, rank

    active = False
    for n in range(2, 6):
        g = clock(n)
        for P in permutations(range(n)):
            for k in (3, 4, 5, 6):
                pi = mul(inv(power(P, k - 1)), g)
                u = mul(P, inv(pi))
                if not prefix(u, g):
                    continue
                seq = (pi,) + (P,) * (k - 1)
                even = [row for row in cycles(pi) if len(row) % 2 == 0]
                for size in range(n + 1):
                    for I in combinations(range(n), size):
                        moved = verify(seq, 1, I)
                        if not moved and any(P[i] != i for i in I):
                            continue
                        marks = [
                            next(i for i in row if i in I)
                            for row in even
                            if set(row).intersection(I)
                        ]
                        z = exchange(n, marks, [pi[i] for i in marks])
                        assert prefix(z, u)
                        p2 = mul(z, pi)
                        assert count(p2) == count(pi) + len(marks)
                        assert count(mul(u, z)) == count(u) + len(marks)
                        masks = [1 << i for i in I]
                        for i, j in enumerate(pi):
                            if j in I:
                                continue
                            vec = 1 << i
                            for _ in range(k - 1):
                                vec ^= 1 << j
                                j = P[j]
                            masks.append(vec)
                        if rank(masks) != n:
                            continue
                        l = len(set(orbits(P, p2)))
                        excess = len(marks) + 1 - l
                        deficit = n + 2 * l - count(P) - count(p2) - count(mul(u, z))
                        assert min(excess, deficit) >= 0
                        assert excess + deficit <= 2 * min(
                            length(power(P, k - 2)), length(power(pi, 2))
                        )
                        active |= bool(marks)
    assert active


def check():
    rng = Random(367)
    moved = False
    for n, k in product(range(2, 6), range(3, 6)):
        g = clock(n)
        for _ in range(100):
            cuts = sorted(rng.choices(range(n), k=k - 1))
            for pi in permutations(range(n)):
                seq = (pi,) + tuple(
                    mul(clock(c + 1) + tuple(range(c + 1, n)), pi) for c in cuts
                )
                if mul(*seq[::-1]) != g:
                    continue
                full = seq + (mul(g, pi),)
                assert sum(length(mul(b, inv(a))) for a, b in pairwise(full)) == n - 1
                for ell in range(1, k):
                    for size in (1, 2, n):
                        candidates = list(combinations(range(n), size))
                        selected = rng.choice(candidates)
                        moved |= verify(seq, ell, selected)
                break
    assert moved
    print("Verified simultaneous interior pins, path elimination and prefix criterion.")


if __name__ == "__main__":
    check()
    repeated()
