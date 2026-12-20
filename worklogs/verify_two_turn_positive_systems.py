"""Two prescribed K4 changes, including readback without supplying either change."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_alternating_paired_products import literal
from verify_positive_three_letter_return import (
    cycles,
    inv,
    mul,
    orbits,
    perm,
    transitive,
)
from verify_sheet_tree_splits import cyclic, trace
from verify_single_group_walks import single

WORDS = [[1], [2], [1, 2, -1, -2]]
ORDERS = [[0, 2, 4], [1, 5, 3]]


def cotree(v, c, rng):
    n = len(v)
    parent = list(range(2 * n))
    stars = []
    for p in v, c:
        stars.append({i: z[0] for z in orbits(p) for i in z})
    keep = []
    for i in rng.sample(range(n), n):
        a, b = parent[stars[0][i]], parent[n + stars[1][i]]
        if a == b:
            keep.append(i)
        else:
            parent = [a if x == b else x for x in parent]
    assert len(keep) == n + 1 - 2 * cycles(v)
    return keep


def emit(u, v, a, d):
    q = len(u)
    _, before, _ = trace(WORDS, (u, v), {})
    _, paths, labels = trace(WORDS, (u, v), {0: inv(a), 3: d})
    assert len(paths) - len(before) == (q - cycles(a)) + q - 1
    rows = [[labels[i] for i in path] for path in paths]
    pure_x = [[1 + i for i in z] for z in orbits(mul(inv(a), u))]
    pure_y = [[q + 1 + i for i in z] for z in orbits(v)]
    assert rows[:-q] == pure_x + pure_y
    # The positive x at the start of every commutator cycle is at site i.
    assert rows[-q:] == [[i + 1, q + u[i] + 1, -v[i] - 1, -q - i - 1] for i in range(q)]
    where = {}
    for path in paths:
        for i in path:
            where[i // q, (abs(labels[i]) - 1) % q] = len(where)
    assert len(where) == 6 * q
    local = []
    for z in ORDERS:
        for i in range(q):
            indices = sorted(where[j, i] for j in z)
            local.append([indices.index(where[j, i]) for j in z])
    t, p, h = single(rows, local)
    assert transitive(t, p) and cycles(mul(t, p)) == 2 * q + 2
    return rows, (t, p, h), [2 * where[0, i] for i in range(q)]


def decode(rotations, root):
    t, p, h = rotations
    base_t, base_p, base_h = single(WORDS, [[0, 1, 2], [0, 2, 1]])
    proj = {root: 0}
    queue = [root]
    for i in queue:
        for j, k in ((t[i], base_t[proj[i]]), (p[i], base_p[proj[i]])):
            if j not in proj:
                proj[j] = k
                queue.append(j)
            assert proj[j] == k
    assert len(proj) == len(t)
    assert all(proj[h[i]] == base_h[j] for i, j in proj.items())
    # From a pure x source cross the last commutator turn to a pure y source.
    f = {i: t[t[p[t[i]]]] for i in queue if proj[i] == 0}
    assert set(f.values()) == {i for i in queue if proj[i] == 2}
    back = {j: i for i, j in f.items()}
    x = {i: p[h[i]] for i in f}
    v = {i: back[p[h[j]]] for i, j in f.items()}
    return x, v


def check(oldx, oldv, rng):
    n = len(oldv)
    oldc = mul(oldx, oldv, inv(oldx))
    assert transitive(oldv, oldc)
    assert 2 * cycles(oldv) + cycles(mul(oldc, inv(oldv))) == n + 2
    cuts = cotree(oldv, oldc, rng)
    r = len(cuts)
    q = n + r
    x, v = (w + tuple(range(n, q)) for w in (oldx, oldv))
    a = perm(q, *((i, j) for j, i in enumerate(cuts, n)))
    u = mul(a, x)
    b = mul(u, v, inv(u))
    d = mul(b, inv(v))
    assert cycles(b) + cycles(v) == q + 1 and transitive(b, v)
    assert cycles(d) == 1 and cycles(mul(inv(a), d)) == r + 1
    assert cycles(mul(inv(v), inv(u), v, u)) == 1
    assert mul(inv(v), inv(u), d, v, u) == perm(q)
    match = [perm(q), perm(q), mul(inv(d), a), a]
    diffs = [mul(inv(y), z) for z, y in zip(match, match[1:] + match[:1], strict=True)]
    assert [q - cycles(p) for p in diffs] == [0, q - 1 - r, q - 1, r]
    rows, output, actual = emit(u, v, a, d)
    readx, readv = decode(output, rng.choice(actual))
    for i, key in enumerate(actual):
        assert readx[key] == actual[x[i]]
        assert readv[key] == actual[v[i]]
        if q > 1:
            assert (readx[key] == readv[key] == key) == (i >= n)
    # Products of the left-hand v terms in (6), taken along V, are B-products.
    vcycles = list(orbits(v))
    derived = [[rows[-q + i][1] for i in z] for z in vcycles]
    assert cyclic(derived) == cyclic([[q + i + 1 for i in z] for z in orbits(b)])
    equations = [set(z) for z in vcycles] + [{j - q - 1 for j in w} for w in derived]
    left = set(range(q))
    while left:
        leaf = next(w & left for w in equations if len(w & left) == 1)
        left.remove(leaf.pop())
    # Compare the original and recovered presentations, retaining integer torsion.
    names = {i: k for k, z in enumerate(orbits(oldv), 1) for i in z}
    oldrows = [[names[i] for i in z] for z in orbits(oldx)]
    assert invariants(cycles(oldv), oldrows) == invariants(2 * q, rows)
    for _ in range(5):
        letters = [rng.randrange(6) for _ in range(cycles(oldv))]
        values = [letters[names[i] - 1] for i in range(n)] + [0] * (r + q)
        assert literal(oldrows, letters) == literal(rows, values)


def ring(widths, twist):
    # One site a_j and a nonempty parallel bundle b_j per source star.
    k = len(widths)
    stars = []
    nxt = k
    for j, w in enumerate(widths):
        stars.append([j] + list(range(nxt, nxt + w)))
        nxt += w
    x = list(range(nxt))
    for j, z in enumerate(stars):
        target = [(j - 1) % k] + z[1:]
        for i, t in enumerate(z):
            x[t] = target[(i + twist) % len(z)]
    return tuple(x), perm(nxt, *stars)


def main():
    rng = Random(73319)
    check((0,), (0,), rng)
    check(perm(3, (0, 2)), perm(3, (0, 1)), rng)
    for widths in (
        [1],
        [2],
        [1, 2],
        [2, 2, 2],
        [1, 2, 3],
        [2, 3, 1, 2],
        [1, 1, 2, 1, 3],
    ):
        for t in range(3):
            check(*ring(widths, t), rng)
    print(
        "Verified full commutators, two splitting turns, plane lifts, group reduction and unmarked projection."
    )


if __name__ == "__main__":
    main()
