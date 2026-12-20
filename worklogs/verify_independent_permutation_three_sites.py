"""Check the pinned return lists, sharp orbit equality and nonabelian substitution."""

from collections import Counter
from itertools import permutations
from random import Random

from verify_cross_cycle_label_exchanges import reduced_group, s3_homs
from verify_klein_original_letters import data, plane
from verify_modular_edge_phases import rank
from verify_residue_complements import clock, cycles, inv, mul
from verify_three_active_roles import canonical, ids, two


def randtree(n, rng, k=3):
    c = tuple((i + n) % (3 * n) for i in range(3 * n))
    d = tuple(range(3 * n))
    p = list(range(n))
    rng.shuffle(p)
    for i in range(1, n):
        x = p[i] + n * rng.randrange(3)
        y = p[rng.randrange(i)] + n * rng.randrange(3)
        t = list(d)
        t[x], t[y] = t[y], t[x]
        d = tuple(t)
    for j in range(k):
        rows = [x for x in cycles(mul(c, d)) if len(x) > 1]
        if not rows:
            break
        x, y = rng.sample(rng.choice(rows), 2)
        h = ids(d)
        if h[x] == h[y]:
            continue
        t = list(d)
        t[x], t[y] = t[y], t[x]
        d = tuple(t)
    assert plane(d)
    return d


def lists(p, z):
    return [tuple(j for i in r for j in z[i]) for r in cycles(p)]


def normal(rows):
    return Counter(w for w in map(canonical, rows) if w)


def subst(rows, arrows):
    return [
        tuple(
            i
            for a in w
            for i in (
                arrows[a - 1] if a > 0 else tuple(-b for b in arrows[-a - 1][::-1])
            )
        )
        for w in rows
    ]


def test(d, s, t):
    assert plane(d)
    g = len(s)
    si = inv(s)
    c = tuple((i + g) % (3 * g) for i in range(3 * g))
    f = two(t, tuple(g + i for i in si) + s)
    z = (
        [(i + g + 1,) for i in range(g)]
        + [(-i - 1,) for i in si]
        + [(i + 1,) for i in range(g)]
    )
    h, x = z[:g], z[2 * g :]
    pure = (
        lists(s, x) + lists(t, h) + lists(mul(s, t), [h[i] + x[t[i]] for i in range(g)])
    )
    rows = lists(mul(d, f), z)
    assert normal(pure) == normal(lists(f, z) + lists(mul(inv(c), f), z))
    if t == si:
        a, b = data(d, s)
        assert normal(subst(pure + rows, x + z[g : 2 * g])) == normal(a + b + b)
    labels = ids(s, t)
    k = len(set(labels))
    sharp = sum(len(cycles(a)) for a in (s, t, mul(s, t))) == g + 2 * k
    defect = 2 * g - rank(pure + rows)
    if not sharp:
        assert defect > 0
        return None
    assert rank(pure) == g + k
    p = [() if labels[i] == i else (i + 1,) for i in range(g)]

    def diff(i, j):
        return tuple(-b for b in p[i]) + p[j]

    arrows = [diff(i, q[i]) for q in [s, t] for i in range(g)]
    assert not normal(subst(pure, arrows))
    letters = [diff(i % g, f[i] % g) for i in range(3 * g)]
    out = lists(mul(d, f), letters)
    assert normal(out) == normal(subst(rows, arrows))
    assert defect == g - k - rank(out)
    r = ids(d, f)
    components = len(set(r))
    if (
        len(cycles(d)) + len(cycles(f)) + len(cycles(mul(d, f)))
        != 3 * g + 2 * components
    ):
        assert defect > 0
        return
    a = ids(d)
    q = [() if a[j] == r[j] else (g + a[j] + 1,) for j in range(3 * g)]
    both = [letters[j] + tuple(-i for i in q[f[j]]) + q[j] for j in range(3 * g)]
    assert defect == g - k + len(set(a)) - components - rank(both)
    if g <= 5:
        assert count_homs(out) == count_homs(both)
    return out


def count_homs(rows):
    active = sorted({abs(i) for row in rows for i in row})
    code = {v: i + 1 for i, v in enumerate(active)}
    compressed = [
        tuple(code[abs(j)] * (1 if j > 0 else -1) for j in row) for row in rows
    ]
    result = reduced_group(len(active), compressed)
    return s3_homs(*result)


def trials(g):
    a = tuple(range(g))
    for s in permutations(a):
        for t in permutations(a):
            yield clock(g) + tuple(range(g, 3 * g)), s, t
            yield two(tuple(range(g)), two(clock(g), inv(clock(g)))), s, t


def main():
    rng = Random(617379)
    for g in range(1, 5):
        for d, s, t in trials(g):
            test(d, s, t)
    for g in range(1, 15):
        for r in range(35):
            d = randtree(g, rng, rng.randrange(2 * g + 1))
            s = tuple(rng.sample(range(g), g))
            t = tuple(rng.sample(range(g), g))
            test(d, s, t)
            test(d, s, inv(s))
            test(d, s, tuple(range(g)))
    print(
        "Verified the two moving lists, gradient elimination, and common differences."
    )


if __name__ == "__main__":
    main()
