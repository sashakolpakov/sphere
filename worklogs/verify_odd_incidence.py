"""Binary translations of the mixed matrices under change of upper order."""

from itertools import permutations

from verify_common_order_ranks import lorders
from verify_mixed_interlacement import inverse
from verify_residue_complements import cycles, inv, mul
from verify_signed_dual_pair import plane
from verify_three_forests import det
from verify_twin_tour import orb, rank


def matches(sites):
    if not sites:
        yield ()
        return
    i, *other = sites
    for j in other:
        for pairs in matches([s for s in other if s != j]):
            yield ((i, j),) + pairs


def chart(u, w):
    n = len(u)
    cs = cycles(u)[1:] + cycles(w)[1:]
    a = len(cycles(u)) - 1
    b = len(cycles(w)) - 1
    d = mul(u, inv(w))
    orders = list(lorders(u, w))
    ref = None
    total = 0
    for ps in matches(list(range(n))):
        r = list(range(n))
        for i, j in ps:
            r[i] = j
            r[j] = i
        r = tuple(r)
        if not plane(u, r) or not plane(w, r):
            continue
        h = [[(i in z) - (j in z) for i, j in ps] for z in cs]
        if abs(det(h)) != 1:
            continue
        t = inverse(h)
        g = mul(r, inv(u))
        basis = [
            sum(1 << s for s in range(n) if (s in z) != (d[s] in z))
            for z in cycles(g)[1:]
        ]
        assert rank(basis) == b
        base = []
        for order in orders:
            y = mul(u, inv(order))
            (row,) = cycles(order)
            jj = [
                [
                    int(
                        (row.index(s) - row.index(i)) % n
                        < (row.index(j) - row.index(i)) % n
                    )
                    ^ int(
                        (row.index(v) - row.index(i)) % n
                        < (row.index(j) - row.index(i)) % n
                    )
                    if (i, j) != (s, v)
                    else 0
                    for s, v in ps
                ]
                for i, j in ps
            ]
            x = [
                sum(
                    (
                        sum(
                            t[k][i] * jj[k][l] * t[l][j]
                            for k in range(a + b)
                            for l in range(a + b)
                        )
                        % 2
                    )
                    << i
                    for i in range(a)
                )
                for j in range(a, a + b)
            ]
            assert rank(x) == len(cycles(g)) - len(orb(y, g))
            base.append(x)
        if ref is None:
            ref = base, basis
        other, old = ref
        diffs = [
            tuple(i ^ j for i, j in zip(p, q, strict=True))
            for p, q in zip(base, other, strict=True)
        ]
        assert len(set(diffs)) == 1
        assert rank(diffs[0]) == rank(basis + old) - b
        total += len(orders)
    return total


if __name__ == "__main__":
    x = tuple(i ^ 1 for i in range(8))
    print(
        sum(
            chart(u, mul(x, u))
            for u in [p for p in permutations(range(8)) if plane(p, x)][::211]
        )
    )
