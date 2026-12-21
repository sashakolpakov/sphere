"""Test walk projections, pivot pairs and expansion in the commutator mother."""

from itertools import combinations, pairwise
from random import Random

from verify_commutator_comparison import move
from verify_register_first_return import hom
from verify_residue_complements import cycles, from_cycles, inv
from verify_seven_site_lifts import prod
from verify_signed_dual_pair import count, cycle_names, disjoint, rank
from verify_stopping_h import linear, wheel
from verify_twin_tour import orb


def expand(p, v, d):
    names = [[i] for i in range(len(d))]
    pairs = []
    size = len(d)
    for z in cycles(d):
        for i in z[1:-1]:
            names[i].append(size)
            size += 1
        if len(z) == 1:
            pairs.append(z)
        else:
            pairs.extend((names[i][0], names[j][-1]) for i, j in pairwise(z))

    def copies(t):
        return from_cycles([tuple(j for i in z for j in names[i]) for z in cycles(t)])

    a, b, f = copies(p), copies(v), from_cycles(pairs)
    for t, r in ((a, p), (b, v)):
        got = [tuple(i for i in z if i < len(d)) for z in cycles(prod(f, t))]
        assert tuple(got) == cycles(prod(d, r))
    assert prod(inv(b), a) == prod(inv(v), p) + tuple(range(len(d), size))
    return a, b, f


def walk_matrix(p, v, d):
    l = prod(inv(v), p)
    w = prod(d, v)
    comp = cycle_names(d)
    rows = []
    for z in cycles(l):
        word = [(comp[inv(v)[i]], comp[l[i]]) for i in z]
        assert word == [(comp[inv(w)[i]], comp[l[i]]) for i in z]
        rows.append(
            [sum((b == e[0]) - (a == e[0]) for a, b in word) for e in cycles(d)]
        )
    assert rank(rows, 2) == len(rows) - 1
    return list(zip(*rows, strict=True))


def closure(p, v, edges, seeds):
    done = list(seeds)
    while len(done) < len(edges):
        f = list(range(len(p)))
        for i, j in done:
            f[i], f[j] = j, i
        names = [cycle_names(prod(f, r)) for r in (p, v)]
        pair = next(
            (
                (i, j)
                for i, j in edges
                if (i, j) not in done and any(row[i] == row[j] for row in names)
            ),
            None,
        )
        if pair is None:
            return False
        done.append(pair)
    return True


def pivot_check(p, v, d):
    l = prod(inv(v), p)
    columns = walk_matrix(p, v, d)
    pairs, free = [], []
    for i, z in enumerate(cycles(d)):
        (free if len(z) == 1 else pairs).append(i)
    size = count(l) - 1 - rank([columns[i] for i in free], 2)
    s = cycle_names(l)
    labels = list(s)
    for i in free:
        u = cycles(d)[i][0]
        x, y = labels[u], labels[v[u]]
        labels = [x if a == y else a for a in labels]
    assert size == len(set(labels)) - 1
    found = 0
    for guess in combinations(pairs, size):
        cols = [columns[i] for i in free + list(guess)]
        if rank(cols, 2) == count(l) - 1:
            seed = [cycles(d)[i] for i in guess]
            edges = [cycles(d)[i] for i in pairs]
            assert closure(p, v, edges, seed)
            assert closure(prod(d, p), prod(d, v), edges, seed)
            found += 1
            if found >= 25:
                break
    assert found


def check(p, v, d, groups=False):
    n = len(d)
    q, w = prod(d, p), prod(d, v)
    ell = count(prod(inv(v), p))
    assert len(orb(p, v)) == len(orb(q, w)) == 1
    for a, b in ((p, q), (v, w)):
        assert count(a) + count(b) + count(d) == n + 2 * len(orb(a, d))
    assert count(p) + count(v) == count(q) + count(w)
    walk_matrix(p, v, d)
    a, b, f = expand(p, v, d)
    pivot_check(a, b, f)
    if not groups:
        return
    x = [[i + 1 for i in z] for t in (p, v) for z in cycles(t)]
    y = [[i + n + 1 for i in z] for t in (q, w) for z in cycles(t)]
    full = x + y + [[a for i in z for a in (i + n + 1, -d[i] - 1)] for z in cycles(d)]
    num = hom(2 * n, full, {})
    h = (n + 2 - count(p) - count(v) - ell) // 2
    comm = [
        [a for i in range(h) for a in (2 * i + 1, 2 * i + 2, -2 * i - 1, -2 * i - 2)]
    ]
    assert num == 6 ** (ell - 1) * hom(2 * h, comm, {})
    assert hom(n, x, {}) == hom(2 * n, y, {i + 1: (0, 1, 2) for i in range(n)}) == num


def main():
    for p, v, d in (wheel(3), linear(1), linear(2)):
        a, b = inv(p), inv(v)
        check(a, b, d, len(p) <= 10)
        extra = (1, 2, 0)
        x = prod(move(len(d) + 3, 0, len(d)), disjoint(a, extra))
        check(x, disjoint(b, inv(extra)), disjoint(d, (0, 1, 2)))
    rng = Random(751)
    for n in (3, 4, 5, 6, 8, 11, 18, 31):
        for _ in range(15):
            p = tuple(rng.sample(range(n), n))
            v = tuple(rng.sample(range(n), n))
            if len(orb(p, v)) != 1:
                continue
            q, w = p, v
            d = tuple(range(n))
            for _ in range(n):
                idx = [cycle_names(t) for t in (d, q, w)]

                def valid(i, j, idx=idx, p=p, v=v, d=d):
                    return (
                        idx[0][i] != idx[0][j]
                        and sum(row[i] == row[j] for row in idx[1:]) == 1
                        and all(
                            row[i] == row[j]
                            or not any(i in z and j in z for z in orb(t, d))
                            for row, t in zip(idx[1:], (p, v), strict=True)
                        )
                    )

                opts = [(i, j) for i, j in combinations(range(n), 2) if valid(i, j)]
                if not opts:
                    break
                op = move(n, *rng.choice(opts))
                q, w, d = (prod(op, t) for t in (q, w, d))
                if n > 10 and n - count(d) >= 7:
                    break
            check(p, v, d, n <= 5)
    print(
        "Common walk words, path expansions, both pivot orders and S3 assignment counts verified."
    )


if __name__ == "__main__":
    main()
