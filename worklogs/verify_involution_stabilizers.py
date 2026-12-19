"""Integral row lattices and cyclic lift prescriptions for C2 * Z * C2."""

from itertools import product
from math import gcd
from random import Random

from verify_minimal_transports import lift, path
from verify_one_common_fixed_site import allowed
from verify_signed_coset_intersections import exponents, smith
from verify_two_block_five_returns import relations
from verify_two_free_involutions import MOTHER
from verify_uniform_eight_cycle import mul, perm, transitive


def lattice(a, u, y):
    p = len(a)
    keep = {
        (k, i)
        for k, g in enumerate((a, u, y))
        for i, j in enumerate(g)
        if k == 1 or i < j
    }
    seen = {0}
    queue = [0]
    for i in queue:
        for k, m in enumerate((a, u, y)):
            j = m[i]
            if j not in seen:
                seen.add(j)
                queue.append(j)
                keep.remove((k, i if k == 1 else min(i, j)))
    f = p % 2
    cols = {v: i for i, v in enumerate(sorted(keep), 1)}
    r = p + 1 - f
    assert len(cols) == r
    names = []
    for kind, move in enumerate((a, u, y)):
        for i, j in enumerate(move):
            if kind == 1 or i < j:
                names.append(cols.get((kind, i), 0))
            elif i > j:
                names.append(-cols.get((kind, j), 0))
            else:
                names.append(r + 1 + kind // 2)

    def row(w):
        return exponents([names[abs(i) - 1] for i in w if names[abs(i) - 1]], r + 2 * f)

    groups = []
    for word in MOTHER[2:]:
        groups.append([row(w) for w in relations((a, u, y), [word])])
    torsion = [[2 * int(i == j) for i in range(r + 2 * f)] for j in range(r, r + 2 * f)]
    return groups, names, torsion, r


def solve(rows, rhs, mod):
    aug = [row + [b] for row, b in zip(rows, rhs)]
    for i in range(len(rows)):
        j = next(j for j in range(i, len(rows)) if aug[j][i] % mod)
        aug[i], aug[j] = aug[j], aug[i]
        z = pow(aug[i][i], -1, mod)
        aug[i] = [z * v % mod for v in aug[i]]
        for j in range(len(rows)):
            if j != i:
                aug[j] = [(x - aug[j][i] * y) % mod for x, y in zip(aug[j], aug[i])]
    return [row[-1] for row in aug]


def check(a, u, y, d, rng):
    p = len(a)
    f = p % 2
    assert allowed(a, u, mul(y, u))
    groups, names, torsion, r = lattice(a, u, y)
    tot = [list(map(sum, zip(*g))) for g in groups]
    assert sum(map(len, groups)) == p + 4 - f
    for i, s in enumerate(tot):
        assert s[:r] == tot[0][:r]
        if f:
            assert [x % 2 for x in s[r:]] == [i % 2, i // 2]
    for _ in range(6):
        for g in groups:
            rng.shuffle(g)
        rows = groups[0] + [row for g in groups[1:] for row in g[1:]]
        assert smith([row[:r] for row in rows]) == [1] * r
    count = 0
    for choice in ((0, 3), (1, 2)) if f else ((0, 1, 2, 3),):
        for selected in product(
            *(range(len(g)) if i in choice else [-1] for i, g in enumerate(groups))
        ):
            values = [
                [int(j == k) for j in range(len(g))] for k, g in zip(selected, groups)
            ]
            chosen = values[0] + [b for v in values[1:] for b in v[1:]]
            rhs = [(b - sum(row[r:])) % d for b, row in zip(chosen, rows)]
            vec = solve([row[:r] for row in rows], rhs, d) + [1] * (2 * f)
            scaled = torsion.copy()
            for g, target in zip(groups, values):
                for w, b in zip(g, target):
                    s = sum(x * z for x, z in zip(w, vec)) % d
                    assert s == b
                    scaled.append([x * (d // gcd(s, d)) for x in w])
            assert smith(scaled) == [1] * (r + 2 * f - 1) + [d]

            def transport(k, vec=vec):
                delta = 0 if not k else vec[abs(k) - 1] * (1 if k > 0 else -1)
                return tuple((i + delta) % d for i in range(d))

            shifts = list(map(transport, names))
            aa, tt, yy = [
                lift(g, shifts[i * p : (i + 1) * p]) for i, g in enumerate((a, u, y))
            ]
            assert transitive(aa, tt, yy)
            assert allowed(aa, tt, mul(yy, tt))
            count += 1
    return count


def main():
    rng = Random(30410)
    count = check((0,), (0,), (0,), 2, rng)
    examples = [path(k)[:3] for k in range(2, 6)]
    examples.append((perm(4, (0, 2), (1, 3)), perm(4, (0, 1)), perm(4, (0, 3), (1, 2))))
    for a, u, y in examples:
        for d in (2, 3, 5):
            count += check(a, u, y, d, rng)
        p = len(a)
        count += check(a + (p,), mul(u + (p,), perm(p + 1, (0, p))), y + (p,), 2, rng)
    print("Cyclic prescriptions, Smith forms and lifted pairs", count)


if __name__ == "__main__":
    main()
