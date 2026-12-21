"""Check simultaneous pins distributed across arbitrary interior layers."""

from itertools import permutations, product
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


def verify(seq, marks):
    selected = [i for i, layer in enumerate(marks) if layer]
    n, k = len(seq[0]), len(seq)
    total = n * k + len(selected)
    new = tuple(range(n * k, total))
    old = tuple(range(n * k))
    t = tuple(i + 1 if (i + 1) % k else ((i // k - 1) % n) * k for i in old) + new
    a = tuple(seq[(i + 1) % k][i // k] * k + (i + 1) % k for i in old) + new
    sigma = tuple((i // k) * k + (i + 1) % k for i in old) + new
    b = tuple(i * k + marks[i] - 1 for i in selected)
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
    if all(seq[marks[i]][i] == i for i in selected):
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
    return test


def check_pins(pi, P, k, marks):
    from verify_positive_sequence import power
    from verify_simultaneous_forest import orbits, rank

    n = len(pi)
    inv_p = inv(P)
    seq = (pi,) + (P,) * (k - 1)
    rows = {1: inv(pi)}
    for j in range(2, k):
        rows[j] = mul(rows[j - 1], inv_p)
    selected = [i for i, layer in enumerate(marks) if layer]
    deleted = {rows[marks[i]][i] for i in selected}
    if len(deleted) != len(selected) or not verify(seq, marks):
        return set()
    u = mul(P, inv(pi))
    j = power(P, k - 2)
    pi2 = mul(pi, pi)
    t = length(pi2)
    w = length(j)
    names = cycle_names(mul(j, pi2))
    for i in selected:
        if 1 < marks[i] < k - 1:
            assert P[i] == i
        if marks[i] == k - 1:
            assert names[inv_p[i]] == names[i]
    masks = [1 << i for i in selected]
    for i in range(n):
        if i in deleted:
            continue
        bits = 0
        for p in seq:
            bits ^= 1 << i
            i = p[i]
        masks.append(bits)
    passing = rank(masks) == n
    seen = {marks[i] for i in selected if P[i] != i}
    for by_t in (False, True):
        first = []
        last = []
        fixed = []
        for cycle in cycles(pi):
            if len(cycle) % 2:
                continue
            if not by_t and any(j[i] != i for i in cycle):
                continue
            pins = [i for i in cycle if marks[i] == 1 or (not by_t and marks[i])]
            if not pins:
                continue
            i = pins[0]
            if P[i] == i and not by_t:
                fixed.append(i)
            elif marks[i] == 1:
                first.append(i)
            else:
                assert cycle_names(pi2)[i] == cycle_names(pi2)[inv_p[i]]
                last.append(i)
        za = exchange(n, first, [pi[i] for i in first])
        zb = exchange(n, last, [inv_p[i] for i in last])
        assert prefix(za, u)
        new_p = mul(P, zb)
        new_pi = mul(za, pi, zb)
        new_u = mul(u, za)
        assert new_u == mul(new_p, inv(new_pi))
        z = len(first) + len(last)
        assert count(new_p) == count(P) + len(last)
        assert count(new_pi) == count(pi) + z
        assert count(new_u) == count(u) + len(first)
        for i in last + fixed:
            assert new_p[i] == i and new_pi[i] not in last + fixed
        if passing:
            o = len(set(orbits(new_p, new_pi)))
            b = z + 1 - o
            h2 = n + 2 * o - count(new_p) - count(new_pi) - count(new_u)
            assert min(h2, b) >= 0
            assert h2 + b <= 4 * (t if by_t else w)
    return seen


def main():
    from verify_positive_sequence import power

    rng = Random(1189)
    moved0 = moved1 = False
    for n in range(2, 6):
        g = clock(n)
        for p in permutations(range(n)):
            for k in (3, 4, 5):
                pi = mul(inv(power(p, k - 1)), g)
                if not prefix(mul(p, inv(pi)), g):
                    continue
                if n <= 3:
                    schedules = product(range(k), repeat=n)
                else:
                    schedules = [
                        tuple(rng.randrange(k) for _ in range(n)) for _ in range(40)
                    ]
                    schedules.extend(
                        tuple(ell if i == z else 0 for i in range(n))
                        for z in range(n)
                        for ell in (1, k - 1)
                    )
                for marks in schedules:
                    touched = check_pins(pi, p, k, marks)
                    moved0 |= 1 in touched
                    moved1 |= (k - 1) in touched
    assert moved0 and moved1
    print("Verified arbitrary pin layers and both bounds for the repeated permutation.")


if __name__ == "__main__":
    main()
