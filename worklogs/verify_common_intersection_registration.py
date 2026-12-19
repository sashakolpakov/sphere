"""Check registration after passing to joint orbits with the common prefix."""

from random import Random

from verify_cube_identifications import prefix
from verify_flag_origami_realization import flag_matchings, regina
from verify_odd_lists import components
from verify_positive_tree_branch_extension import cycles
from verify_universal_order_three_pin import connect, test_pair


def meet(a, b):
    def restrict(p, q):
        labels = components(q)
        r = list(p)
        for i in range(len(p)):
            while labels[i] != labels[r[i]]:
                r[i] = p[r[i]]
        return tuple(r)

    r = restrict(a, b)
    assert r == restrict(b, a) and prefix(r, a) and prefix(r, b)
    return r


def copy_perms(name, *perms):
    def move(p):
        q = [None] * len(p)
        for i, j in enumerate(p):
            q[name[i]] = name[j]
        return tuple(q)

    return tuple(map(move, perms))


def register(charts, seeds):
    """Only the three separate views and the seed correspondences are supplied."""
    (a, b), (a2, r2, c2), (b3, r3, c3) = charts
    specs = [((a,), (a2,)), ((b,), (b3,)), ((r2, c2), (r3, c3))]
    maps = [{}, {}, {}]
    back = [{}, {}, {}]
    pending = seeds.copy()
    while pending:
        h, i, j = pending.pop()
        if i in maps[h]:
            assert maps[h][i] == j
            continue
        assert j not in back[h]
        maps[h][i] = j
        back[h][j] = i
        for p, q in zip(*specs[h]):
            pending.append((h, p[i], q[j]))

        # The three agreements are AB -> AC -> BC -> AB.
        u, v, w = ((i, j, None), (i, None, j), (None, i, j))[h]
        u = back[0].get(v, back[1].get(w)) if u is None else u
        v = maps[0].get(u, back[2].get(w)) if v is None else v
        w = maps[1].get(u, maps[2].get(v)) if w is None else w
        if None not in (u, v, w):
            pending.extend([(0, u, v), (1, u, w), (2, v, w)])
    return maps


def check(a, b, c, rng):
    n = len(a)
    r = meet(a, b)
    f, g = [rng.sample(range(n), n) for _ in range(2)]
    views = ((a, b), copy_perms(f, a, r, c), copy_perms(g, b, r, c))
    d = components(r, c)
    x = components(a)
    y = components(b)
    sites = [(x[i], y[i], d[i]) for i in range(n)]
    rng.shuffle(sites)
    seen = [set(), set(), set()]
    seeds = []
    for row in sites:
        for j in rng.sample(range(3), 3):
            i = row[j]
            if i in seen[j]:
                continue
            seen[j].add(i)
            seeds.append([(0, i, f[i]), (1, i, g[i]), (2, f[i], g[i])][j])
            more = True
            while more:
                more = False
                for line in sites:
                    missing = [k for k in range(3) if line[k] not in seen[k]]
                    if len(missing) == 1:
                        k = missing[0]
                        seen[k].add(line[k])
                        more = True
    m0, m1, m2 = register(views, seeds)
    assert all((m0[i], m1[i], m2[f[i]]) == (f[i], g[i], g[i]) for i in range(n))
    return len(set(d)), len(cycles(c)), len(seeds)


if __name__ == "__main__":
    rng = Random(641)
    ex = regina.Example3
    for tri in (
        ex.threeSphere(),
        ex.sphereBundle(),
        ex.lens(5, 2),
        ex.threeTorus(),
        ex.simplicialSphere(),
    ):
        triple = connect(*flag_matchings(tri))
        for _ in range(6):
            a, b, c = triple
            check(a, b, c, rng)
            triple = (b, c, a)
    n = 30
    a = tuple(range(1, n)) + (0,)
    c = tuple(n - 1 - i for i in range(n))
    assert test_pair(a, c) == 1
    assert check(a, a, c, rng) == (1, n // 2, 2)
    print("Verified the common prefix and recovery from mixed seeds.")
