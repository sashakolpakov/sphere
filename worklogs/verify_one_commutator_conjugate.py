"""Check the commutator mother using its twenty local slots."""

from random import Random

from verify_all_commuting_registers import invariants
from verify_commuting_tree_slope import S3
from verify_double_coset_paths import *
from verify_shift_four_plane_pairs import count, cycles, orbits, rank
from verify_uniform_eight_cycle import inv, mul, perm, transitive

# k t^-1 k^-1 t j t^-1 j^-1. plus monogons k,t,j
word = [1, -3, -1, 3, 2, -3, -2, 1, 2, 3]
pairs = [(i, (i + 1) % 7) for i in range(7)] + [(j, j) for j in range(7, 10)]
# incoming at 2i (sign according to occurrence), departure 2i+1
turn = perm(20, *[(2 * i, 2 * j + 1) for i, j in pairs])


def local():
    rotations = []
    for order in ((0, 2, 7), (6, 4, 8), (1, 3, 5, 9)):
        row = [2 * i + int(word[i] < 0) for i in order]
        rotations.extend([row, [x ^ 1 for x in row[::-1]]])
    rot = perm(20, *rotations)
    assert transitive(rot, turn)
    assert list(cycles(mul(rot, turn))) == [
        [0, 6, 12, 15],
        [1, 17, 13, 7],
        [2, 14, 4],
        [3, 5, 19],
        [8, 18, 10],
        [9, 11, 16],
    ]
    return rot


def table(t, k, j, rng):
    n = len(t)
    assert transitive(t, k, j)
    rot = local()
    acts = [None, k, j, t]
    link = [None] * (20 * n)
    for r, letter in enumerate(word):
        p = acts[abs(letter)]
        if letter < 0:
            p = inv(p)
        for i, d in enumerate(p):
            u, v = 20 * i + 2 * r + 1, 20 * d + 2 * r
            link[u], link[v] = v, u
    moves = [tuple(20 * i + y for i in range(n) for y in a) for a in (rot, turn)] + [
        tuple(link)
    ]
    assert transitive(*moves)
    assert mul(moves[0], link, moves[0]) == tuple(link)
    assert len(list(orbits(turn, rot))) == 1
    assert sorted(len(c) for c in orbits(moves[1], link)) == sorted(
        [14] * n + [2 * len(c) for a in acts[1:] for c in cycles(a)]
    )
    shuffle = tuple(rng.sample(range(20 * n), 20 * n))
    r, u, w = [mul(shuffle, g, inv(shuffle)) for g in moves]
    slots = {shuffle[0]: 0}
    queue = [shuffle[0]]
    for s in queue:
        name = slots[s]
        for dest, value in [(r[s], rot[name]), (u[s], turn[name]), (w[s], name ^ 1)]:
            if dest not in slots:
                slots[dest] = value
                queue.append(dest)
            assert slots[dest] == value
    assert all(slots[y] == i % 20 for i, y in enumerate(shuffle))


def intertwine(a, b):
    (c,), (d,) = cycles(a), cycles(b)
    for k in range(len(a)):
        vals = d[k:] + d[:k]
        f = dict(zip(c, vals))
        yield tuple(f[i] for i in range(len(a)))


def group(n, p, q, k, j):
    rows = [[i + 1 for i in c] for r in (inv(k),) for c in cycles(r)]
    rows += [[n + i + 1 for i in c] for r in (inv(j),) for c in cycles(r)]
    rows += [[-i - 1, 1 + p[i], -n - 1 - q[i], n + 1 + i] for i in range(n)]
    return rows


def check(t, k, j, rng):
    n = len(t)
    q = mul(inv(j), t, j)
    p = mul(inv(k), inv(t), k)
    assert q == mul(t, p)
    w = mul(inv(j), k)
    x = mul(p, w)
    d = mul(inv(w), inv(w), inv(j), w, w)
    assert all(mul(y, y) == mul(k, y, d) for y in [x, w])
    assert j == mul(k, inv(w)) and t == mul(w, w, inv(x), inv(x))
    assert q == mul(w, w, inv(x), inv(w))
    table(t, k, j, rng)
    if count(t) != 1:
        return
    rows = group(n, p, q, k, j)
    for _ in range(8):
        s, b = [[rng.choice(S3) for _ in t] for _ in range(2)]
        z = [b[inv(w)[inv(w)[i]]] for i in range(n)]
        for i in t:
            h = w[i]
            left = mul(inv(s[h]), s[p[h]]) == mul(inv(z[h]), z[q[h]])
            right = mul(s[x[i]], inv(b[inv(x)[i]])) == mul(s[w[i]], inv(b[inv(w)[i]]))
            assert left == right
    a = invariants(2 * n, rows)
    if not a[0]:
        assert count(k) * 2 == count(j) * 2 == n + 1
    if count(k) * 2 != n + 1 or count(j) * 2 != n + 1:
        return
    assert count(mul(inv(k), q)) + count(k) == count(mul(inv(j), p)) + count(j) == n + 1
    right = (
        len(list(orbits(k, d))) + 1 - len(list(orbits(k, x))) - len(list(orbits(k, w)))
    )
    assert a[0] >= right >= 0
    matrices = []
    for y in [x, w]:
        mat = [[i + 1, inv(y)[i] + 1, 1 + inv(y)[k[i]]] for i in t]
        assert n - rank(mat) >= len(list(orbits(k, d))) - len(list(orbits(k, y)))
        matrices.extend(mat)
    assert 2 * n - rank(rows) >= n - rank(matrices) >= right
    return True


if __name__ == "__main__":
    rng = Random(176125)
    assert check(perm(5, [0, 1, 2, 3, 4]), perm(5, [1, 2, 4]), perm(5, [1, 4, 3]), rng)
    good = 0
    for n in (3, 5, 7, 9, 11):
        t = perm(n, list(range(n)))
        check(perm(n), t, t, rng)
        for _ in range(30):
            p = perm(n, [0] + rng.sample(range(1, n), n - 1))
            q = mul(t, p)
            if count(q) != 1:
                continue
            ks = list(intertwine(p, inv(t)))
            js = list(intertwine(q, t))
            for k, j in [
                (rng.choice(ks), rng.choice(js)),
                (max(ks, key=count), max(js, key=count)),
            ]:
                good += bool(check(t, k, j, rng))
    assert good > 5
    print(
        "Verified local circuits, reverse readings, root formulas and rank bounds.",
        good,
    )
