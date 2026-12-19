"""Check the centralizer lift at the level of free words and coset arrows."""

from itertools import permutations
from random import Random

from verify_five_directed_returns import parts
from verify_two_block_five_returns import nullity, relations
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive
from verify_universal_slot_lifts import (
    PAIR,
    advance,
    defect,
    evaluate,
    family,
    substitute,
)

P = [()] * 5 + [(2,)]
R = [(-2, -1), (1, -3), (3,), (-1, -2), (2, 1, -4, -2), (2, 4)]
TEST = [(1, 2), (1, -3), (3,), (1, -4), (4,), (3, -4), (2, 1, -2, -1), (2, 4, -2, -3)]


def symbolic():
    forward = perm(6, tuple(range(6)))
    assert substitute(relations((forward, forward), PAIR[6]), P + R) == family(TEST)
    # Verify the four generators recovered at the distinguished layer.
    arrows = ((8, 9), (6,), (9,), (-6, 12))
    assert [substitute([w], P + R) for w in arrows] == [
        family([(i,)]) for i in range(1, 5)
    ]


def anchors(h, j):
    n = len(h)
    l = perm(n, tuple(range(n)))
    u = inv(h)
    v = mul(l, u)
    x = mul(j, u)
    return x, u, v


def central(n):
    l = perm(n, tuple(range(n)))
    pref = [
        h for h in permutations(range(n)) if cycles(h) + cycles(mul(l, inv(h))) == n + 1
    ]
    for h in pref:
        for j in pref:
            x, u, v = anchors(h, j)
            yield x, u, v


def short(x, t, u, v):
    ids = {i: s for s, o in enumerate(parts(x), 1) for i in o}
    f = mul(inv(t), inv(v), t)
    d = mul(t, x)
    w = [[ids[i] for i in c] for c in parts(d)]
    z = [[j for i in c for j in (ids[i], -ids[f[i]])] for c in parts(mul(u, f))]
    return w, z


def lift(x, t, u, v):
    gens = x, t, u, v
    left, right = ([evaluate(gens, w) for w in row] for row in (P, R))
    assert (
        mul(right[2], right[1]),
        left[5],
        right[2],
        mul(right[5], inv(left[5])),
    ) == gens
    return advance(left), advance(right)


def incidence(x, u, v):
    def ids(p):
        return {i: j for j, c in enumerate(parts(x, p)) for i in c}

    left, right = ids(u), ids(v)
    return len(set(left.values())) + len(set(right.values())), len(parts(x, u, v))


def check(x, t, u, v):
    n, d = len(x), cycles(x)
    f = mul(inv(t), inv(v), t)
    assert incidence(x, u, v) == (d + 1, 1)
    nodes, k = incidence(x, u, f)
    e = d - len(parts(x, t))
    assert nodes == d + 1 and k <= e + 1
    w, z = short(x, t, u, v)
    gens = (x, t, u, v)
    letters = {i: j for j, c in enumerate(parts(x), 1) for i in c}
    table = [()] * n + [(letters[i],) for i in range(n)] + [()] * (2 * n)
    assert substitute(relations(gens, TEST), table) == family(w + z)
    small = (perm(d),)
    rank_z = d - nullity(small, z)
    assert rank_z <= k - 1
    shift_ok = all(len(row) == len(set(row)) for row in w)
    # Remove residual powers to test the exact rank decomposition in all cases.
    reduced = [list(dict.fromkeys(row)) for row in w]
    assert nullity(small, reduced + z) == e - rank_z
    delta = nullity(small, w + z)
    assert delta == defect(gens, TEST)
    full = lift(*gens)
    assert transitive(*full)
    assert delta == defect(full, PAIR[6])
    if shift_ok:
        assert (delta == 0) == (k == e + 1 and rank_z == k - 1)


def main():
    symbolic()
    rng = Random(34423)
    count = 0
    for n in range(1, 6):
        for x, u, v in central(n):
            allowed = [t for t in permutations(range(n)) if mul(t, x) == mul(x, t)]
            if n == 5 and rng.randrange(9):
                continue
            for t in rng.sample(allowed, min(4, len(allowed))):
                check(x, t, u, v)
                count += 1
    print("Signed returns, two trees, shifts, projected ranks and lifts", count)


if __name__ == "__main__":
    main()
