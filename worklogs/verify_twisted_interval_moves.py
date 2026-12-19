"""Twisted schedules, both stabilizer presentations and first-return recovery."""

from itertools import pairwise
from math import comb, factorial, prod
from random import Random

from verify_five_directed_returns import parts, plane
from verify_individual_cycle_thinning import rotations, signed_test
from verify_two_stem_rotation_transfers import rank
from verify_uniform_eight_cycle import cycles, eliminate, inv, mul, perm, transitive


def insert(b, j, k):
    m = len(b)
    a = perm(m, list(range(m)))
    d = mul(inv(b), a)
    order = []
    i = m - 1
    for _ in b:
        i = d[i]
        order.append(i)
    if order.index(j) > order.index(k):
        j, k = k, j
    c = mul(b + (m, m + 1), perm(m + 2, (j, m), (k, m + 1)))
    assert cycles(c) == 1 and cycles(mul(inv(c), perm(m + 2, list(range(m + 2))))) == 1
    assert c[j] == m and c[k] == m + 1 and c[m] == b[j] and c[m + 1] == b[k]
    return c


def match(b):
    m = len(b)
    i = m - 1
    pairs = []
    for j in range(m):
        i = b[i]
        pairs.append((1 + i, 1 + m + j))
    return perm(2 * m + 1, *pairs)


def swap_schedule(tau):
    n = len(tau)
    orders = [list(range(n))]
    packets = []
    for a, b in (c for c in parts(tau) if len(c) == 2):
        old = orders[-1]
        packet = old[a:b] if 2 * (b - a) < n else old[b:] + old[:a]
        after = old.copy()
        after[a], after[b] = after[b], after[a]
        packets.append(packet)
        orders.append(after)
    return orders, packets


def read(p, q):
    anchor = max(parts(q), key=len)
    for _ in anchor:
        slot = {x: i for i, x in enumerate(anchor)}
        result = []
        for x in anchor:
            y = p[x]
            while y not in slot:
                y = p[y]
            result.append(slot[y])
        yield tuple(result)
        anchor = anchor[1:] + anchor[:1]


def verify(tau, orders, packets, defect=0, signed=True):
    n = len(tau)
    k = cycles(tau)
    assert len(packets) == k - 1 == len(orders) - 1
    assert orders[0] == list(range(n))
    c = rotations([orders[0]])
    assert rotations([orders[-1]]) == mul(inv(tau), c, tau)
    phases = []
    for b, (old, after) in zip(packets, pairwise(orders)):
        assert len(set(b)) == len(b) and 0 < len(b) < n
        split = rotations([b, [s for s in old if s not in b]])
        for row in (old, after):
            assert cycles(mul(inv(split), rotations([row]))) == n - 1
        phases.extend([rotations([old]), split])
    rows = [orders[0], *packets]
    names = {s: i + 1 for i, d in enumerate(parts(tau)) for s in d}
    words = [[names[s] for s in b] for b in rows]
    dual = [
        [(-k if i == 0 else i) for s in d for i, b in enumerate(rows) if s in b]
        for d in parts(tau)
    ]
    for rels in (words, dual):
        assert (
            k
            - rank(
                [
                    sum(
                        (r.count(i) + r.count(-i)) % 2 << (i - 1)
                        for i in range(1, k + 1)
                    )
                    for r in rels
                ]
            )
            == defect
        )
        if not defect and signed:
            eliminate(rels, k)
    if defect:
        return
    for full in (False, True):
        table = [
            (i, s)
            for i, row in enumerate(phases if full else rows)
            for s in (range(n) if full else row)
        ]
        index = {site: j for j, site in enumerate(table)}
        p = rotations(
            [
                [
                    index[i, s]
                    for s in d
                    for i in range(len(phases if full else rows))
                    if (i, s) in index
                ]
                for d in parts(tau)
            ]
        )
        if full:
            q = tuple(index[i, phases[i][s]] for i, s in table)
        else:
            q = rotations([[index[i, s] for s in b] for i, b in enumerate(rows)])
        assert transitive(p, q)
        assert (
            cycles(p) == k
            and cycles(mul(inv(p), inv(q), p, q)) == len(table) + 2 - 2 * k
        )
        assert plane(p, mul(inv(q), p, q))
        if full:
            continue
        assert cycles(q) == k and plane(q, mul(inv(p), q, p))
        if signed:
            signed_test(p, q)
            signed_test(q, p)
        rho = tuple(Random(n).sample(range(len(p)), len(p)))
        assert tau in read(mul(rho, p, inv(rho)), mul(rho, q, inv(rho)))


def main():
    b = perm(3, (0, 2, 1))
    rng = Random(601)
    for m in range(3, 14, 2):
        assert prod(comb(t, 2) for t in range(3, m, 2)) == factorial(m - 2) // 2 ** (
            (m - 3) // 2
        )
        t = match(b)
        c = perm(len(t), list(range(len(t))))
        assert transitive(t, mul(inv(c), t, c))
        verify(t, *swap_schedule(t), signed=m <= 7)
        j, k = rng.sample(range(m), 2)
        b = insert(b, j, k)
    t = perm(7, (1, 4), (2, 5), (3, 6))
    c = perm(7, list(range(7)))
    defect = len(parts(t, mul(inv(c), t, c))) - 1
    assert defect > 0
    verify(t, *swap_schedule(t), defect=defect)
    print("Twisted moves, signed returns, free ranks and factorial insertion verified.")


if __name__ == "__main__":
    main()
