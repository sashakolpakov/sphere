"""Check compact turns, anonymous recovery and noncommuting substitutions."""

from itertools import permutations, product
from random import Random

from verify_all_commuting_registers import invariants
from verify_five_directed_returns import parts, plane
from verify_single_group_walks import single, tables
from verify_uniform_eight_cycle import cycles, inv, mul, perm, transitive


def connected_plane(f, g):
    return transitive(f, g) and plane(f, g)


def compact(a, b, u, v, o):
    """The slot order at a loop is by role, not by row index."""
    assert mul(u, a) == mul(b, v)
    assert connected_plane(a, b) and connected_plane(u, v)
    m = len(a)
    words = [[i + 1, -a[i] - 1, b[v[i]] + 1, -v[i] - 1] for i in range(m)] + [[o + 1]]
    uses = [[] for _ in a]
    for row in words:
        for role, x in enumerate(row):
            uses[abs(x) - 1].append(role if len(row) == 4 else -1)
    orders = [[seq.index(k) for k in sorted(seq)] for seq in uses]
    assert all(
        sorted(seq) == list(range(-int(i == o), 4)) for i, seq in enumerate(uses)
    )
    return words, single(words, orders)


def recover(t, p, q, root):
    """After subdivision p pairs turns and q pairs opposite occurrence ends."""
    assert {i for i in p if p[i] == q[i]} == {root, q[root]}
    assert mul(q, t, q) == inv(t)
    nxt = tuple(t[x] if x in (root, q[root]) else x for x in t)
    owner, role = {}, {}
    queue = [t[root]]
    for first in queue:
        if first in owner:
            assert role[first] == 0
            continue
        name = len(owner) // 4
        x = first
        for k in range(4):
            assert x not in owner
            owner[x], role[x] = name, k
            y = p[x]
            # The partner has role 3-k. Advance to its A.
            for _ in range((k + 1) % 4):
                y = nxt[y]
            queue.append(y)
            x = nxt[x]
        assert x == first
    assert len(t) == 2 * (len(owner) + 1)
    assert set(owner).isdisjoint(q[x] for x in owner)
    moves = [[None] * (len(owner) // 4) for _ in range(4)]
    a, b, u, v = moves
    for x, i in owner.items():
        j, y, k = p[x], q[p[q[x]]], role[x]
        assert role[j] == 3 - k and role[y] == (k ^ 1)
        if k == 0:
            v[i], a[i] = owner[j], owner[y]
        if k == 1:
            u[i] = owner[j]
        if k == 3:
            b[i] = owner[y]
    return tuple(map(tuple, moves))


def rooted(moves, root):
    order = [root]
    for i in order:
        for g in moves:
            if g[i] not in order:
                order.append(g[i])
    assert len(order) == len(moves[0])
    return tuple(tuple(order.index(g[i]) for i in order) for g in moves)


# Permutation labels in S3, using index 0 for identity.
GROUP = list(permutations(range(3)))
M = [[GROUP.index(mul(x, y)) for y in GROUP] for x in GROUP]
I = [GROUP.index(inv(x)) for x in GROUP]


def div(x, y):
    return M[I[x]][y]


def assignments(blocks, o):
    n = sum(map(len, blocks))
    free = [c for c in blocks if o not in c]
    for vals in product(range(6), repeat=len(free)):
        x = [0] * n
        for c, y in zip(free, vals, strict=True):
            for i in c:
                x[i] = y
        yield tuple(x)


def products_one(g, x):
    for c in parts(g):
        w = 0
        for i in c:
            w = M[w][x[i]]
        if w:
            return False
    return True


def original(a, b, u, v, o, x):
    return not x[o] and all(
        M[x[i]][I[x[a[i]]]] == M[x[v[i]]][I[x[b[v[i]]]]] for i in range(len(a))
    )


def coefficients(a, b, u, v, o, direct):
    d, r, j = mul(inv(v), u), mul(inv(a), u, a), mul(inv(a), b)
    assert j == mul(r, inv(v))
    if (
        cycles(d) != cycles(j)
        or not connected_plane(v, r)
        or not connected_plane(a, mul(d, a))
    ):
        # A binary character embeds into S3 using one transposition.
        assert any(set(x) == {0, 1} for x in direct)
        return
    zz = {tuple(div(x[i], x[v[i]]) for i in range(len(a))) for x in direct}
    assert len(zz) == len(direct)
    reduced = []
    ai = inv(a)
    for h in assignments(parts(j), o):
        y = [M[h[ai[i]]][I[h[i]]] for i in range(len(a))]
        if products_one(d, [div(y[i], y[u[i]]) for i in range(len(a))]):
            reduced.append(tuple(div(h[i], h[v[i]]) for i in range(len(a))))
    assert len(zz) == len(reduced) and zz == set(reduced)


def integrate(a, b, u, v, o, ell, t):
    d = mul(inv(v), u)
    assert all(t[a[i]] == M[t[i]][ell[a[i]]] for i in range(len(a)))
    q = {inv(v)[o]: 0}
    queue = list(q)
    for i in queue:
        base = M[q[i]][I[ell[i]]]
        for j, val in [(d[i], base), (u[i], M[base][t[u[i]]])]:
            if j not in q:
                queue.append(j)
                q[j] = val
            assert q[j] == val
    x = tuple(q[i] for i in inv(v))
    assert original(a, b, u, v, o, x)
    assert all(div(q[d[i]], q[i]) == ell[i] for i in range(len(a)))
    assert all(div(x[i], q[i]) == t[i] for i in range(len(a)))
    return x


def positive(a, b, u, v, o, direct):
    assert cycles(v) == cycles(b) == 1 and cycles(a) == cycles(u)
    results = []
    for t in assignments(parts(a), None):
        if products_one(u, t):
            results.append(integrate(a, b, u, v, o, [0] * len(a), t))
    assert set(results) == direct and len(results) == len(direct)


def paths(a, u):
    assert mul(a, a) == mul(u, u) == perm(len(a))
    result = []
    for component in parts(a, u):
        ends = [i for i in component if i == u[i]]
        assert len(ends) == 2
        path = [ends[0]]
        while path[-1] != ends[1]:
            path.append((a if len(path) % 2 else u)[path[-1]])
        assert sorted(path) == sorted(component)
        result.append(path)
    return result


def path_test(a, b, u, v, o, direct, ab):
    d = mul(inv(v), u)
    assert connected_plane(d, a) and cycles(v) == 1
    zparts = parts(mul(a, d))
    lines = paths(a, u)
    assert len(zparts) == len(lines) + 1 == cycles(u) - len(a) // 2 + 1
    num = {i: j for j, c in enumerate(zparts, 1) for i in c}
    reduced = [[num[o]]]
    for line in lines:
        word = []
        for i in line[:-2:2]:
            # r_{j+1} = ell_j^(-1) r_j^(-1).
            word = [-num[a[i]], num[i]] + [-x for x in reversed(word)]
        reduced.append([-num[line[-2]], num[line[-1]]] + word)
    assert invariants(len(zparts), reduced) == ab

    def solve(z, reverse):
        ell = [div(z[i], z[a[i]]) for i in range(len(a))]
        t = [None] * len(a)
        for line in lines:
            r = 0
            order = line[::-1] if reverse else line
            for i in order[:-2:2]:
                t[a[i]], t[i] = r, M[r][ell[i]]
                r = M[I[ell[i]]][I[r]]
            i = order[-2]
            if M[ell[i]][r]:
                return None
            t[a[i]], t[i] = r, 0
        return integrate(a, b, u, v, o, ell, t)

    solutions = []
    for z in assignments(zparts, o):
        x = solve(z, False)
        assert x == solve(z, True)
        if x is not None:
            solutions.append(x)
    assert len(solutions) == len(set(solutions))
    if direct is not None:
        assert set(solutions) == direct


def trial(a, u, v, o=0, *, path=False, pos=False, based=False):
    b = mul(u, a, inv(v))
    moves = a, b, u, v
    words, (t, p, q) = compact(*moves, o)
    ab = invariants(len(a), words)
    assert len(t) == 8 * len(a) + 2
    if based:
        assert invariants(3 * len(t), tables(t, p, q)[0]) == ab
    rename = tuple(Random(192 + o).sample(range(len(t)), len(t)))
    rec = recover(*(mul(rename, g, inv(rename)) for g in (t, p, q)), rename[len(t) - 2])
    assert rooted(moves, o) == rooted(rec, 0)
    direct = None
    if len(a) <= 6:
        direct = {
            x for x in assignments(parts(perm(len(a))), o) if original(*moves, o, x)
        }
        coefficients(*moves, o, direct)
    if pos:
        positive(*moves, o, direct)
    if path:
        path_test(*moves, o, direct, ab)
    return direct


def main():
    trial((0,), (0,), (0,), pos=True, based=True)
    trial((0, 1, 3, 2), (0, 2, 1, 3), (1, 3, 0, 2), 2, pos=True, based=True)
    trial((0, 1, 3, 2), (0, 1, 3, 2), (1, 2, 3, 0), pos=True)
    trial((0, 1, 3, 2), (0, 2, 3, 1), (1, 2, 3, 0))
    trial((0, 1, 3, 2), (1, 2, 0, 3), (3, 0, 2, 1))
    direct = trial((4, 1, 2, 0, 5, 3), (4, 2, 0, 3, 1, 5), (0, 5, 3, 4, 1, 2))
    assert any(M[i][j] != M[j][i] for x in direct for i in x for j in x)
    for a, u in [
        ((1, 0), (0, 1)),
        ((1, 0, 5, 4, 3, 2), (0, 1, 4, 3, 2, 5)),
        ((4, 3, 9, 1, 0, 6, 5, 8, 7, 2), (0, 9, 7, 3, 4, 5, 6, 2, 8, 1)),
        (
            (10, 7, 11, 6, 9, 8, 3, 1, 5, 4, 0, 2),
            (7, 4, 2, 3, 1, 5, 6, 0, 8, 11, 10, 9),
        ),
    ]:
        trial(a, u, perm(len(a), list(range(len(a)))), 1, path=True, based=len(a) == 6)
    print("Compact turns, recovery, based returns and the three reductions verified.")


if __name__ == "__main__":
    main()
