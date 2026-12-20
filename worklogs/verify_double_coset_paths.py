"""Check path words, double cosets and transposition interpolation in the free mother."""

from collections import Counter
from functools import cache
from itertools import pairwise, permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import ONE, S3
from verify_shift_four_plane_pairs import count, cycles, orbits, rank
from verify_simultaneous_chain import chain
from verify_two_factorizations_five_layers import labels, pins
from verify_uniform_eight_cycle import inv, mul, perm


def clock(n):
    return perm(n, list(range(n)))


def g(a):
    return (len(a) + 1 - count(a) - count(mul(clock(len(a)), a))) // 2


def jump(a, b):
    h = clock(len(a))
    t = mul(inv(b), a)
    l, r = list(orbits(a, b)), list(orbits(mul(h, a), mul(h, b)))
    diff = 0
    for x, y, v in [(a, b, l), (mul(h, a), mul(h, b), r)]:
        delta = len(a) + 2 * len(v) - count(x) - count(y) - count(t)
        assert delta >= 0 and delta % 2 == 0
        diff += delta // 2
    assert g(a) + g(b) - diff == count(t) - len(l) - len(r) + 1
    return t, l, r, diff


def words(states):
    n = len(states[0])
    h = clock(n)
    rows = []
    for j, a in enumerate(states):
        for p in [a, mul(h, a)]:
            rows.extend([[1 + j * n + i for i in c] for c in cycles(p)])
        if j:
            rows.extend(
                [
                    [w for i in c for w in (-1 - j * n - i, 1 + (j - 1) * n + i)]
                    for c in cycles(mul(inv(a), states[j - 1]))
                ]
            )
    return n * len(states), rows


def validate(states, stats):
    n = len(states[0])
    h = clock(n)
    m, w = words(states)
    loss = sum(jump(a, b)[-1] for a, b in pairwise(states))
    assert m - rank(w) >= loss
    group = invariants(m, w)
    assert group[0] >= loss
    if loss:
        stats["rank deficit"] += 1
        return
    shift = perm(n)
    layers = []
    for j, a in enumerate(states, 1):
        if j % 2:
            nxt = mul(h, shift)
            layers.append(mul(shift, inv(a), inv(nxt)))
            shift = nxt
        else:
            layers.append(mul(shift, a, inv(shift)))
    assert chain(h, layers) == group
    stats["chain"] += 1


def valid(p, x):
    for c in cycles(p):
        if mul(*(x[i] for i in c)) != ONE:
            return False
    return True


@cache
def assignments(a):
    b = mul(clock(len(a)), a)
    return [x for x in product(S3, repeat=len(a)) if valid(a, x) and valid(b, x)]


def mixed(t, x, y):
    return valid(t, [mul(inv(v), u) for u, v in zip(x, y)])


def possible(states):
    unit = (ONE,) * len(states[0])
    current = {(unit, False)}
    for a, b in pairwise(states):
        t = mul(inv(b), a)
        current = {
            (y, on or y != unit)
            for x, on in current
            for y in assignments(b)
            if mixed(t, x, y)
        }
    return (unit, True) in current


def normalized(s, left, right):
    # Apply l_i s_i r_i^-1 and then factor out common conjugation.
    u, v = labels(left), labels(right)
    l, r = {0: ONE}, {}
    while len(l) + len(r) < len(left) + len(right):
        before = len(l) + len(r)
        for i, t in enumerate(s):
            if u[i] in l and v[i] not in r:
                r[v[i]] = mul(l[u[i]], t)
            if v[i] in r and u[i] not in l:
                l[u[i]] = mul(r[v[i]], inv(t))
        assert before < len(l) + len(r)
    a = [mul(l[u[i]], t, inv(r[v[i]])) for i, t in enumerate(s)]
    return min(tuple(mul(d, x, inv(d)) for x in a) for d in S3)


@cache
def relation(a, b):
    h = clock(len(a))
    t, left, right, diff = jump(a, b)
    assert not diff
    fixed = {r[0] - 1 for r in pins(left, right)}
    groups = list(cycles(t))
    d = sum(not fixed.intersection(c) for c in groups)
    assert d == g(a) + g(b)
    results = set()
    for free in product(S3, repeat=d):
        it = iter(free)
        s = [ONE] * len(a)
        for c in groups:
            if not fixed.intersection(c):
                x = next(it)
                for i in c:
                    s[i] = x
        src, dst = (
            normalized(s, list(cycles(p)), list(cycles(mul(h, p)))) for p in (a, b)
        )
        results.add((src, dst, any(i != ONE for i in s)))
    return results


def compose(states):
    unit = (ONE,) * len(states[0])
    current = {(unit, False)}
    for a, b in pairwise(states):
        current = {
            (v, on or step)
            for w, on in current
            for u, v, step in relation(a, b)
            if w == u
        }
    return (unit, True) in current


def interpolate(a, c, b, stats):
    ab, ac, cb = (jump(u, v) for u, v in [(a, b), (a, c), (c, b)])
    assert all(j[-1] == 0 for j in [ab, ac, cb])
    assert count(ac[0]) + count(cb[0]) == len(a) + count(ab[0])
    for x, y in product(assignments(a), assignments(b)):
        solutions = [
            z
            for z in product(S3, repeat=len(a))
            if mixed(ac[0], x, z) and mixed(cb[0], z, y)
        ]
        assert len(solutions) == int(mixed(ab[0], x, y))
        assert all(z in assignments(c) for z in solutions)
        stats["interpolation"] += 1


def main():
    rng = Random(700451)
    stats = Counter()
    for n in range(2, 9):
        h = clock(n)
        for _ in range(18):
            states = [
                perm(n),
                tuple(rng.sample(range(n), n)),
                tuple(rng.sample(range(n), n)),
                inv(h),
            ]
            validate(states, stats)
            states = [perm(n)]
            for _ in range(n):
                states.append(mul(states[-1], perm(n, rng.sample(range(n), 2))))
            validate(states + states[-2::-1], stats)
    for n in [3, 4]:
        ps = list(permutations(range(n)))
        ends = [p for p in ps if not g(p)]
        nbrs = {a: [b for b in ps if not jump(a, b)[-1]] for a in ps}
        for i in range(60):
            path = [rng.choice(ends)]
            for _ in range(rng.randrange(1, 6)):
                path.append(rng.choice(nbrs[path[-1]]))
            path += path[-2::-1]
            for j in range(len(path) - 2, 0, -1):
                path[j] = rng.choice(
                    [a for a in nbrs[path[j - 1]] if a in nbrs[path[j + 1]]]
                )
            validate(path, stats)
            nontrivial = possible(path)
            assert nontrivial == compose(path)
            stats["nonidentity" if nontrivial else "identity"] += 1
        triples = [
            (a, c, b)
            for a in ps
            for b in nbrs[a]
            for c in ps
            if a != c != b
            and count(mul(inv(c), a)) + count(mul(inv(b), c))
            == n + count(mul(inv(b), a))
        ]
        rng.shuffle(triples)
        for a, c, b in triples[:10]:
            interpolate(a, c, b, stats)
    assert len(stats) == 5
    print("Path checks", dict(stats))


if __name__ == "__main__":
    main()
