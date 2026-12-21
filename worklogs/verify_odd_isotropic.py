"""Odd pairing recurrence and the signed interlacement lift modulo four."""

from itertools import product

from verify_common_order_ranks import lorders
from verify_mixed_interlacement import inverse
from verify_residue_complements import cycles


def matching(sites):
    if not sites:
        yield ()
        return
    i, *other = sites
    for j in other:
        for rest in matching([s for s in other if s != j]):
            yield ((i, j),) + rest


def isotropic(k, pairs):
    for n, (i, j) in enumerate(pairs):
        for s, t in pairs[:n]:
            if (k[i][s] - k[j][s] - k[i][t] + k[j][t]) % 4:
                return False
    return True


def test_tournaments(n):
    ms = list(matching(list(range(n))))
    out = 0
    for vals in product((1, -1), repeat=n * (n - 1) // 2):
        k = [[0] * n for _ in range(n)]
        a = iter(vals)
        for i in range(n):
            for j in range(i):
                k[i][j] = next(a)
                k[j][i] = -k[i][j]
        levels = [
            [s for s in range(1, n) if s != j and (k[0][s] - k[j][s]) % 4]
            for j in range(1, n)
        ]
        counts = [min(len(block), n - 2 - len(block)) for block in levels]
        assert all(sum(t <= r for t in counts) <= 4 * r + 2 for r in range(n // 2))
        count = 0
        for ps in ms:
            if not isotropic(k, ps):
                continue
            count += 1
            block = levels[ps[0][1] - 1]
            assert all((i in block) == (j in block) for i, j in ps[1:])
        out = max(out, count)
    return out


def test_lift():
    u = (11, 7, 9, 10, 4, 2, 5, 8, 3, 6, 1, 0)
    w = (9, 8, 6, 2, 7, 10, 5, 4, 3, 0, 1, 11)
    r = tuple(i ^ 1 for i in range(12))
    ps = cycles(r)
    cs = cycles(u)[1:] + cycles(w)[1:]
    d = [[(i in z) - (j in z) for i, j in ps] for z in cs]
    t = inverse(d)
    indicator = [[int(i in z) for z in cs] for i in range(12)]
    for order in lorders(u, w):
        (row,) = cycles(order)
        o = [
            [
                int(row.index(i) < row.index(j)) - int(row.index(i) > row.index(j))
                for j in range(12)
            ]
            for i in range(12)
        ]
        z = [
            [(o[i][s] - o[i][v] - o[j][s] + o[j][v]) // 2 for s, v in ps] for i, j in ps
        ]
        form = [
            [
                sum(t[p][a] * z[p][q] * t[q][b] for p in range(6) for q in range(6)) % 2
                for b in range(6)
            ]
            for a in range(6)
        ]
        k = [
            [
                o[i][j]
                - 2
                * sum(
                    indicator[i][a] * form[a][b] * indicator[j][b]
                    for a in range(6)
                    for b in range(6)
                )
                for j in range(12)
            ]
            for i in range(12)
        ]
        assert isotropic(k, ps)


def test_pivots_and_colours():
    from random import Random

    from verify_twin_tour import rank

    rng = Random(557)
    for n in range(2, 28, 2):
        for _ in range(15):
            k = [[0] * n for _ in range(n)]
            for i in range(n):
                for j in range(i):
                    k[i][j] = rng.choice([-1, 1])
                    k[j][i] = -k[i][j]
            sites = rng.sample(range(n), n)
            ps = [(sites[i], sites[i + 1]) for i in range(0, n, 2)]
            defect = [
                [((k[i][a] - k[i][b] - k[j][a] + k[j][b]) // 2) % 2 for a, b in ps]
                for i, j in ps
            ]
            r = rank([sum(t << j for j, t in enumerate(row)) for row in defect])
            rest = list(range(n))
            steps = 0
            while not isotropic(k, ps):
                x, y = next(
                    (x, y)
                    for x in ps
                    for y in ps
                    if x != y and not isotropic(k, [x, y])
                )
                for t in (x, y):
                    ps.remove(t)
                    for i in t:
                        rest.remove(i)
                v = {
                    i: [((k[i][s] - k[i][t]) // 2) % 2 for s, t in (x, y)] for i in rest
                }
                steps += 1
                for i in rest:
                    for j in rest:
                        k[i][j] -= 2 * (v[i][0] * v[j][1] - v[i][1] * v[j][0])
            assert r == 2 * steps
            assert isotropic(k, ps)
            assert all(
                k[i][j] == -k[j][i] and k[i][j] % 2 == (i != j)
                for i in rest
                for j in rest
            )
    for _ in range(40):
        a = [[rng.randrange(4) for j in range(4)] for i in range(24)]
        for t in range(5):
            rows = [row for row in a if sum(bool(x) for x in row) == t]
            total = 0
            for choice in product((1, 2, 3), repeat=4):
                batch = [
                    row
                    for row in rows
                    if all(not x or x == y for x, y in zip(row, choice, strict=True))
                ]
                total += len(batch)
                for u, v in product(batch, repeat=2):
                    assert (
                        not sum(
                            (x % 2) * (y // 2) + (x // 2) * (y % 2)
                            for x, y in zip(u, v, strict=True)
                        )
                        % 2
                    )
            assert total == len(rows) * 3 ** (4 - t)


if __name__ == "__main__":
    test_pivots_and_colours()
    test_lift()
    print([test_tournaments(n) for n in [2, 4, 6]])
