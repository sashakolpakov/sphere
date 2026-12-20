"""Cycle packet tests in the HNN presentation and a closed list of open inputs."""

from fractions import Fraction
from itertools import permutations
from random import Random

from verify_all_commuting_registers import based, invariants
from verify_braid_cycle_matching import build, u, v
from verify_five_directed_returns import parts
from verify_uniform_eight_cycle import (
    cycles,
    eliminate,
    inv,
    inverse,
    mul,
    perm,
    reduce_word,
    transitive,
)


def comp(n, *moves):
    labels = list(range(n))
    for g in moves:
        for i, j in enumerate(g):
            if j < 0 or labels[i] == labels[j]:
                continue
            x, y = labels[i], labels[j]
            labels = [x if z == y else z for z in labels]
    return labels


def back(g):
    s = [-1] * len(g)
    for i, j in enumerate(g):
        if j >= 0:
            assert s[j] < 0
            s[j] = i
    return tuple(s)


def passive(c, d, k):
    n = len(c)
    b = [-1] * n
    for i, j in enumerate(k):
        if j >= 0:
            assert k[d[i]] == c[j] and b[j] < 0
            b[j] = c[i]
        else:
            assert k[d[i]] < 0
    return tuple(b)


def passive_rows(c, d, k):
    return [[i + 1 for i in block] for block in parts(c)] + [
        [i + 1, j + 1, -d[i] - 1] for i, j in enumerate(k) if j >= 0
    ]


def data(c, d, k):
    n = len(c)
    b = passive(c, d, k)
    w = comp(n, b, d)
    q = len(set(w))
    r = len(set(comp(n, c, b, d)))
    mass = k.count(-1)
    count = sum(k[e[0]] < 0 for e in parts(d))
    assert mass and count
    rows = passive_rows(c, d, k)
    rank = invariants(n, rows)[0]
    assert rank >= max(mass - count, q - r)
    # Test the universal passive solutions in independent free letters.
    h = [[] if i == w[0] else [i + 1] for i in w]
    y = [reduce_word(inverse(h[i]) + h[c[i]]) for i in range(n)]
    for row in rows:
        assert not reduce_word(
            [a for x in row for a in (y[x - 1] if x > 0 else inverse(y[-x - 1]))]
        )
    return w, q, r, mass, count, rank


def full(c, d, k, *, solve=False):
    n = len(c)
    b = passive(c, d, k)
    assert min(b) >= 0 and mul(b, k) == c and mul(k, d) == mul(c, k)
    assert transitive(b, d)
    assert mul(k, k) == mul(inv(b), k, d)
    Q = mul(b, c, inv(b))
    assert mul(c, d, inv(c)) == Q
    native = based((b, c), [(1,), (2,), (-2, 1, 2, -1, 2, 1)])
    hnn = based((c, d, b), [(1,), (2,), (3,), (3, 2), (2, 1, -3, -1, 3, -1)])
    result = invariants(2 * n, native)
    assert result == invariants(3 * n, hnn)
    if cycles(b) + cycles(d) + cycles(mul(d, b)) != n + 2:
        assert not solve
        return False
    rows = [[i + 1, k[i] + 1, -d[i] - 1] for i in range(n)]
    assert result == invariants(n, rows) == invariants(n, passive_rows(c, d, k))
    if solve:
        assert result == (0, [])
        eliminate(rows, n)
    return True


def used(b, holes):
    return sum(bool(set(e) & holes) for e in parts(b))


def completion(c, d, partial, k, *, solve=False):
    assert all(j < 0 or j == k[i] for i, j in enumerate(partial))
    b = passive(c, d, k)
    if not transitive(b, d):
        assert not solve
        return
    if not full(c, d, k, solve=solve):
        return
    _, q, r, mass, count, rank = data(c, d, partial)
    holes = {i for i, j in enumerate(passive(c, d, partial)) if j < 0}
    a = used(b, holes) + used(mul(d, b), holes)
    assert a >= mass - q + 2
    if solve:
        assert rank == mass - count and a >= count - r + 2
    if count == r and len({len(e) for e in parts(d) if partial[e[0]] < 0}) == 1:
        assert a <= 2 * mass // count and mass - q <= 2 * mass // count - 2


def arbitrary():
    # The two passages through a packet are recorded at the level of individual
    # slots. These sums check the fixed-phase expectation over a full bijection.
    for count, length in [(3, 2), (4, 2), (3, 3)]:
        n = length * count
        d = perm(n, *(list(range(j, j + length)) for j in range(0, n, length)))
        relabel = tuple((i + 1) % n for i in range(n))
        c = mul(relabel, d, inv(relabel))
        vals = []
        for order in permutations(range(count)):
            k = tuple(relabel[length * j + i] for j in order for i in range(length))
            b = passive(c, d, k)
            vals.append(cycles(b) + cycles(mul(d, b)))
        assert sum(vals) <= len(vals) * 2 * length * sum(
            Fraction(1, j) for j in range(1, count + 1)
        )


def eliminate_internal(words, n, protected):
    todo = set(range(1, n + 1)) - protected
    while todo:
        words = [reduce_word(w) for w in words]
        j, w, x = min(
            (
                (j, w, x)
                for j, w in enumerate(words)
                for x in w
                if abs(x) in todo and sum(abs(y) == abs(x) for y in w) == 1
            ),
            key=lambda t: len(t[1]),
        )
        i = w.index(x)
        rest = w[i + 1 :] + w[:i]
        words.pop(j)
        words = [
            [
                s
                for y in v
                for s in (inverse(rest) if y == x else rest if y == -x else [y])
            ]
            for v in words
        ]
        todo.remove(abs(x))
    assert all(not reduce_word(w) for w in words)


def example(length, offset):
    ell = length
    n = 3 * ell
    x = list(range(ell))
    y = list(range(ell, 2 * ell))
    w = list(range(2 * ell, n))
    c = perm(n, x, *zip(y, w))
    t = y.copy()
    t[1] = x[0]
    s = x.copy()
    s[0] = y[1]
    d = perm(n, t, *zip(s, w))
    k = [-1] * n
    for i in range(ell):
        k[s[i]] = w[(i + 1) % ell]
        k[w[i]] = y[(i + 1) % ell]
    k = tuple(k)
    b = list(passive(c, d, k))
    labels, q, r, _, _, rank = data(c, d, k)
    assert q == ell and r == 1 and rank == ell - 1
    eliminate_internal(passive_rows(c, d, k), n, {j + 1 for j in y[1:]})
    for i, j in zip(x, t):
        assert labels[i] == labels[c[j]]
        b[i] = c[j]
    assert cycles(b) + cycles(d) + cycles(mul(d, b)) == n + 2 * ell
    return c, d, k, x, t[offset:] + t[:offset]


def join(ell, orders):
    # The examples have identity transport with the canonical origins. Shift
    # origins to exercise the suffix and the direction of the closing link.
    cap = perm(ell, list(range(ell)))
    suffix = list(orders)
    if sum(orders) % ell:
        off = orders[0]
        for _ in range(ell - 1):
            suffix.append(off)
        for off in orders[1:]:
            suffix.extend([off] * (ell - 1))
    assert sum(suffix) % ell == 0
    records = [(cap, cap, (-1,) * ell, list(range(ell)), list(range(ell)))]
    records.extend(example(ell, off) for off in suffix)
    c, d, k, inputs, outputs = [], [], [], [], []
    for a, b, w, x, t in records:
        v = len(c)
        c.extend(v + i for i in a)
        d.extend(v + i for i in b)
        k.extend(v + i if i >= 0 else -1 for i in w)
        inputs.append([v + i for i in x])
        outputs.append([v + i for i in t])
    partial = tuple(k)
    for j, t in enumerate(outputs):
        x = inputs[(j + 1) % len(records)]
        for i, h in enumerate(t):
            k[h] = x[(i + (j == 0)) % ell]
    c, d, k = tuple(c), tuple(d), tuple(k)
    b = passive(c, d, k)
    holes = {i for x in inputs for i in x}
    assert (used(b, holes), used(mul(d, b), holes)) == (ell, 1)
    completion(c, d, partial, k, solve=True)


def main():
    arbitrary()
    rng = Random(140)
    for n in range(2, 7):
        for _ in range(3):
            c = tuple(rng.sample(range(n), n))
            k = perm(n, list(range(n)))
            d = mul(inv(k), c, k)
            if transitive(mul(c, inv(k)), d):
                full(c, d, k)
    for a, b in [(u, v), build((0, 1))[:2]]:
        m = mul(b, a)
        c = mul(a, inv(m))
        k = mul(inv(mul(m, c)), c)
        d = mul(inv(k), c, k)
        for block in parts(d)[:2]:
            partial = tuple(-1 if i in block else j for i, j in enumerate(k))
            completion(c, d, partial, k)
    join(2, [1])
    join(3, [1])
    join(4, [1, 3])
    print(
        "HNN returns, passive ranks, arbitrary bijections, free differences and cyclic closures checked."
    )


if __name__ == "__main__":
    main()
