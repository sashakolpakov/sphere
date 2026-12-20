"""Check the square action above a system of blocks, including full noncommuting labels."""

from itertools import permutations, product

from verify_commuting_tree_slope import ONE, S3, word
from verify_five_directed_returns import orbits, parts
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def tree_data(h, z, root):
    k = len(h) // 4
    for choices in product([0, 1], repeat=k):
        edges = [(4 * i + t, 4 * i + t + 2) for i, t in enumerate(choices)]
        if transitive(h, perm(len(h), *edges)):
            break
    else:
        raise AssertionError
    other = [(i ^ 1, j ^ 1) for i, j in edges]
    j = mul(h, z)
    links = {
        x: (e, 1 if x == b else -1) for e, (b, d) in enumerate(other) for x in (b, d)
    }
    order = []

    def dfs(start, incoming):
        children = []
        x = start
        while True:
            if x in links and links[x][0] != incoming:
                child = dfs(z[x], links[x][0])
                children.append(child)
            x = j[x]
            if x == start:
                break
        order.append((start, children))
        return start

    dfs(h[root], -1)
    assert len(order) == k + 1
    return edges, other, order


def lift(p, trans):
    m = len(trans[0])
    return tuple(p[i] * m + r for i, t in enumerate(trans) for r in t)


def check(h, m):
    n = len(h)
    one = perm(m)
    clock = perm(m, list(range(m)))
    a = tuple(i ^ 1 for i in range(n))
    z = tuple(i ^ 2 for i in range(n))
    k = n // 4
    assert cycles(h) == cycles(mul(h, a)) == cycles(mul(h, z)) == k + 1
    seen = set()
    for root in range(n):
        edges, other, order = tree_data(h, z, root)
        hv = [one] * n
        hv[root] = clock
        hh = lift(h, hv)
        aa = lift(a, [one] * n)
        left = orbits(h)
        nonroot = sorted(set(left.values()) - {left[root]})
        assert cycles(hh) == cycles(mul(hh, aa)) == k * m + 1 and transitive(hh, aa)
        for vals in product(permutations(range(m)), repeat=k):
            g0 = dict(zip(nonroot, vals, strict=True))
            g0[left[root]] = one
            g = [g0[left[i]] for i in range(n)]
            zv = [one] * n
            for (i, c), (b, d) in zip(edges, other, strict=True):
                zv[b] = mul(g[d], inv(g[c]), g[i], inv(g[b]))
                zv[d] = inv(zv[b])
            zz = lift(z, zv)
            jj = mul(hh, zz)
            returns = {}
            for v, children in order:
                base = clock if v == h[root] else zv[v]
                down = [zv[x] for x in children]
                returns[v] = mul(*(inv(t) for t in reversed(down)), base)
                assert mul(*down, returns[v]) == base
            assert mul(*returns.values()) == clock
            assert cycles(jj) == sum(cycles(t) for t in returns.values())
            if cycles(jj) != k * m + 1:
                continue
            assert sum(m - cycles(r) for r in returns.values()) == m - 1
            tau = [zv[b] for b, _ in other]
            f = mul(*list(returns.values())[:-1])
            assert parts(*tau) and orbits(f) == {
                i: min(row) for row in parts(*tau) for i in row
            }
            gg = lift(perm(n), g)
            assert mul(gg, hh) == mul(hh, gg)
            reg = mul(inv(gg), zz, gg)
            assert mul(aa, reg) == mul(reg, aa)
            assert cycles(mul(hh, reg)) == cycles(jj)
            assert transitive(hh, reg)
            shift = lift(perm(n), [clock] * n)
            assert mul(inv(shift), reg, shift) == mul(
                inv(mul(gg, shift)), zz, gg, shift
            )
            label = orbits(hh)
            native = []
            rows = []
            for (i, c), (b, d) in zip(edges, other, strict=True):
                x = mul(inv(g[c]), g[i])
                assert x == mul(inv(g[d]), zv[b], g[b])
                for t, v in enumerate(x):
                    u = i * m + t
                    native.append(
                        [label[u], label[reg[u]], label[aa[reg[u]]], label[aa[u]]]
                    )
                    rows.append(
                        [
                            label[i * m + t],
                            label[c * m + v],
                            label[d * m + v],
                            label[b * m + t],
                        ]
                    )
            assert native == rows and len(rows) == k * m
            if m <= 3:
                val = {i: S3[(3 * i + i // m) % 6] for i in label.values()}
                val[label[m * root]] = ONE
                for x, y, q, p in rows:
                    l = word([val[x], inv(val[y])])
                    r = word([val[p], inv(val[q])])
                    assert (l == r) == (
                        word([val[x], inv(val[y]), val[q], inv(val[p])]) == ONE
                    )
            seen.add(sum(v != one for v in list(returns.values())[:-1]))
    return seen


def main():
    examples = [
        (0, 2, 3, 1),
        (0, 2, 4, 5, 1, 7, 3, 6),
        (3, 4, 9, 11, 10, 0, 2, 7, 6, 8, 1, 5),
    ]
    seen = set()
    for h in examples:
        for m in [2, 3]:
            seen |= check(h, m)
    assert {0, 1, 2} <= seen, seen
    print(
        "Klein block actions, dual return factorization, centralizers and lifted equations verified."
    )


if __name__ == "__main__":
    main()
