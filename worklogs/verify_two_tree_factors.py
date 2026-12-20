"""Test the cyclic factors of interleaved orders using the original signed words."""

from collections import Counter
from math import prod
from random import Random

from verify_batched_rotation_faces import UnionFind
from verify_cross_cycle_label_exchanges import reduced_group, s3_homs, smith
from verify_one_cheap_chord_order import relative_words
from verify_residue_complements import cycles, from_cycles


def generate(g, rng):
    edges = []
    for _ in range(2):
        p = rng.sample(range(g + 1), g + 1)
        edges.extend((p[j], p[rng.randrange(j)]) for j in range(1, g + 1))
    stars = [[] for _ in range(g + 1)]
    for j, (a, b) in enumerate(edges):
        stars[a].append(2 * j)
        stars[b].append(2 * j + 1)
    for s in stars:
        rng.shuffle(s)
    return edges, from_cycles(stars)


def components(g, edges, present):
    uf = UnionFind(g + 1)
    return g + 1 - sum(int(uf.join(*edges[j])) for j in present)


def xt(x, present):
    return tuple(x[i ^ 1] if i // 2 in present else x[i] for i in range(len(x)))


def order(g, edges, rng, safe):
    pool = rng.sample(range(2 * g), 2 * g)
    present = set(range(g))
    while pool:
        available = [
            j
            for j in pool
            if not safe or j >= g or components(g, edges, present - {j}) == 1
        ]
        j = rng.choice(available)
        pool.remove(j)
        present.symmetric_difference_update({j})
        yield j


def exponents(g, edges, x, schedule):
    present = set(range(g))
    h = factors_open = 0
    values = [0] * (2 * g)
    factors = []
    f = 1
    for j in schedule:
        present.symmetric_difference_update({j})
        if components(g, edges, present) != 1:
            return None
        circuits = cycles(xt(x, present))
        hh = 1 + len(present) - g - len(circuits)
        assert hh >= 0 and hh % 2 == 0
        if hh > 2:
            return "higher"
        split = len(circuits) > f
        assert abs(len(circuits) - f) == 1
        if split:
            c = next(c for c in circuits if 2 * j in c)
            assert 2 * j + 1 not in c
            total = sum(
                values[i // 2] * (-1 if i % 2 else 1) for i in c if i // 2 in present
            )
            if j >= g:
                values[j] = -total
            else:
                assert h == factors_open == 1
                factors.append(abs(total))
                factors_open -= 1
        elif j >= g:
            assert h == factors_open == 0
            values[j] = 1
            factors_open += 1
        f = len(circuits)
        h = hh // 2
        assert h == factors_open
        if not h:
            values = [0] * (2 * g)
    assert f == 1 and h == 0
    return factors


def original(g, x, schedule):
    chords = [(2 * j, 2 * j + 1) for j in range(2 * g)]
    signs = {i: (i // 2 + 1) * (-1 if i % 2 else 1) for i in range(4 * g)}
    p = xt(x, set(range(g)))
    assert len(cycles(p)) == len(cycles(xt(x, set(range(g, 2 * g))))) == 1
    return relative_words(p, chords, signs) + relative_words(
        p, [chords[j] for j in schedule], signs
    )


def diagonal(g, words):
    m = []
    for w in words:
        row = [0] * (2 * g)
        for v in w:
            row[abs(v) - 1] += 1 if v > 0 else -1
        if any(row):
            m.append(row)
    return smith(m)


def check(g, edges, x, schedule, out):
    expected = exponents(g, edges, x, schedule)
    if expected == "higher":
        return
    words = original(g, x, schedule)
    diag = diagonal(g, words)
    if expected is None:
        assert len(diag) < 2 * g
        out["disconnected"] += 1
        return
    nonzero = [v for v in expected if v]
    assert 2 * g - len(diag) == expected.count(0)
    assert prod(nonzero) == prod(diag)
    if nonzero:
        a = smith(
            [
                [v * int(i == j) for j in range(len(nonzero))]
                for i, v in enumerate(nonzero)
            ]
        )
        assert [v for v in a if v > 1] == [v for v in diag if v > 1]
    active, rows = reduced_group(2 * g, words)
    if len(active) <= 4:
        target = prod(1 + 3 * (e % 2 == 0) + 2 * (e % 3 == 0) for e in expected)
        assert s3_homs(active, rows) == target
        out["symmetric"] += 1
    out["orders"] += 1
    out["multiple"] += int(len(expected) > 1)
    out["trivial"] += int(all(v == 1 for v in expected))
    out["torsion"] += int(any(v > 1 for v in expected))
    out["infinite"] += int(0 in expected)


def main():
    out = Counter()
    rng = Random(14584)
    for g in range(2, 10):
        for trial in range(250):
            edges, x = generate(g, rng)
            schedule = tuple(order(g, edges, rng, trial % 3))
            check(g, edges, x, schedule, out)
    assert all(
        out[k]
        for k in (
            "disconnected",
            "multiple",
            "trivial",
            "torsion",
            "infinite",
            "symmetric",
        )
    )
    print(dict(out))


if __name__ == "__main__":
    main()
