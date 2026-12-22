"""Check the map comparisons on the full binary solution space of label pairs."""

from collections import Counter
from itertools import permutations, product

from verify_partial_cayley import alignments, incidence
from verify_simultaneous_forest import comp, cycles, inv, rank, rows


def forests(p, d, e, f):
    incidence_rows = rows(p[d]) + rows(p[e])
    n = len(p[d])
    for omit in range(len(cycles(p[f]))):
        for H in product(*(s for i, s in enumerate(cycles(p[f])) if i != omit)):
            if rank(incidence_rows + [1 << i for i in H]) == n:
                yield set(H)


def bypass(ls, c, p, H, d, e):
    n = len(c)
    known = {i: inv(ls[d])[c[i]] for i in H}
    q = list(range(n))
    for i in H - set(known.values()):
        j = i
        while j in H:
            q[known[j]] = j
            j = known[j]
        q[i] = j
    J = comp(q, p[d])
    assert all(J[i] == i for i in H)
    target = comp(q, comp(inv(ls[d]), ls[e]))
    assert comp(J, inv(p[e])) == target
    assert len(rows(J)) + len(rows(p[e])) == n + len(rows(target))
    assert comp(ls[d], comp(inv(q), J)) == c


def constraints(n, rot, m, h, offset):
    x = [1 << (i + offset) for i in range(n)]
    x += [x[m[i]] for i in range(n, 2 * n)]
    diff = [v ^ x[j] for v, j in zip(x, rot)]
    return [w ^ diff[j] for w, j in zip(diff, h)]


def examine(ls, stock, stats):
    for c, (p, m, r, u) in stock.items():
        n = len(c)
        for f in range(3):
            d, e = [l for l in range(3) if l != f]
            cuts = list(forests(p, d, e, f))
            assert cuts
            for H in cuts:
                bypass(ls, c, p, H, d, e)
                stats["forests"] += 1
                assert (
                    rank(u[d][i] ^ u[e][i] for i in range(n) if i not in H)
                    == n - len(H) - 1
                )
            for c2, (p2, m2, _, _) in stock.items():
                if c == c2:
                    continue
                tau = comp(inv(c), c2)
                diffs = [(1 << i) ^ (1 << j) for i, j in enumerate(tau)]
                rhs = diffs + [w << n for w in diffs]
                for H in cuts:
                    if {tau[i] for i in H} != H:
                        continue
                    if H not in list(forests(p2, d, e, f)):
                        continue
                    vertical = [w ^ (w << n) for i, w in enumerate(diffs) if i not in H]
                    for h, k in product(
                        alignments(r[d], m, m2), alignments(r[e], m, m2)
                    ):
                        lhs = (
                            vertical
                            + constraints(n, r[d], m, h, 0)
                            + constraints(n, r[e], m, k, n)
                        )
                        assert rank(lhs) == rank(lhs + rhs)
                        stats["different matches"] += 1
                        stats["moves exception"] += any(tau[i] != i for i in H)


def example(stats):
    a = (0, 1, 2, 3, 6, 7, 8, 9, 10, 4, 11, 5)
    b = (6, 7, 8, 9, 0, 1, 2, 3, 10, 11, 4, 5)
    c = (4, 6, 5, 7, 0, 2, 1, 3, 9, 8, 10, 11)
    cp = (7, 5, 6, 4, 3, 1, 2, 0, 9, 8, 10, 11)
    identity = tuple(range(12))
    ls = [identity, a, b]

    def word(s):
        x = identity
        for y in s:
            x = comp(x, {"A": a, "B": b, "i": inv(a), "j": inv(b)}[y])
        return sorted(len(v) for v in cycles(x))

    assert word("AAABB") == [2, 5, 5]
    assert word("AAAjjijj") == [1, 11]
    for r, h in [
        (a, (3, 2, 1, 0, *range(4, 12))),
        (b, tuple(i ^ 1 for i in range(12))),
    ]:
        assert comp(h, r) == comp(r, h) and comp(h, comp(c, h)) == cp
    table = {r: incidence(ls, r) for r in (c, cp)}
    H = {0, 1, 2, 3, 10, 11}
    assert {c[i] for i in H} == {cp[i] for i in H}
    assert sum(c[i] != cp[i] for i in H) == 4
    for p, m, r, u in table.values():
        assert H in list(forests(p, 1, 2, 0))
    assert not list(alignments(table[c][2][0], table[c][1], table[cp][1]))
    before = stats["moves exception"]
    examine(ls, table, stats)
    assert stats["moves exception"] > before


def main():
    stats = Counter()
    for n in range(1, 5):
        for a, b in product(permutations(range(n)), repeat=2):
            ls = [tuple(range(n)), a, b]
            stock = {
                c: data for c in permutations(range(n)) if (data := incidence(ls, c))
            }
            if stock:
                examine(ls, stock, stats)
    example(stats)
    print(stats)
    assert stats["different matches"] and stats["forests"]


if __name__ == "__main__":
    main()
