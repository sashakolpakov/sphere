"""Check the exact native rank and optimized distance for incidence-forest rewirings."""

from itertools import permutations

from verify_face_tree_conjugate_packets import interval, representatives
from verify_growing_common_power_roots import (
    compose, connected, cycles, native_table, orbit_names, relative,
)


def parts(items):
    if not items:
        yield ()
        return
    first, *rest = items
    for tail in parts(rest):
        yield ((first,),) + tail
        for j, block in enumerate(tail):
            yield tail[:j] + ((first,) + block,) + tail[j+1:]


def component_count(p, q):
    return len(set(orbit_names(p, q).values()))


def is_plane(p, q):
    return (len(cycles(p)) + len(cycles(q)) + len(cycles(relative(p, q)))
            == len(p) + 2*component_count(p, q))


def check_distances(n, c, perms):
    ident = tuple(range(n))
    face = {s: i for i, block in enumerate(cycles(c)) for s in block}
    nc = len(cycles(c))
    seeds = [p for p in perms if interval(ident, c, p)]
    forest = {t for t in perms if n - nc - len(cycles(t)) + component_count(c, t) == 0}
    near = {compose(p, t) for p in seeds for t in forest} if n <= 4 else set()
    checked = 0
    for y in perms:
        if not is_plane(c, y):
            continue
        orbits = component_count(c, y)
        vertices = cycles(y)
        touches = [set(face[s] for s in z) for z in vertices]
        optimum = min(sum(len(set().union(*(touches[i] for i in block))) - 2 for block in partition)
                      for partition in parts(list(range(len(vertices)))))
        formula = len(vertices) - nc + orbits + optimum
        geodesic = min(n - nc - len(cycles(relative(p, y))) + orbits for p in seeds)
        assert formula == geodesic
        simple_rank = sum(map(len, touches)) - len(vertices) - nc + orbits
        assert (formula == 0) == (simple_rank == 0)
        if n <= 4:
            assert formula == min(n-len(cycles(relative(y, z))) for z in near)
        checked += 1
    return checked, seeds, forest


def binary_rank(rows):
    pivots = {}
    for p in rows:
        for z in cycles(p):
            mask = sum(1 << s for s in z)
            while mask:
                bit = mask.bit_length()
                if bit not in pivots:
                    pivots[bit] = mask
                    break
                mask ^= pivots[bit]
    return len(pivots)


def check_groups(c, seeds, forest, perms):
    n = len(c)
    checked = recognized = 0
    for a in perms:
        b = compose(a, c)
        if not connected(a, b) or not is_plane(a, b):
            continue
        catalog = {}
        for seed in seeds:
            g = compose(a, seed)
            for tau in forest:
                x = compose(g, tau)
                y = relative(a, x)
                old_rows = (x, y, relative(b, x))
                rank = n - binary_rank(old_rows)
                expected = n - len(cycles(tau)) - len(cycles(x)) + component_count(g, tau)
                assert rank == expected == n - binary_rank((x, tau))
                ok = rank == 0
                assert ok == (len(cycles(x)) == len(cycles(g)) + n-len(cycles(tau)))
                if x not in catalog:
                    catalog[x] = native_table(a, relative(x, b), x).isSphere()
                    recognized += 1
                assert ok == catalog[x]
                checked += 1
    return checked, recognized


if __name__ == "__main__":
    for n in range(1, 7):
        perms = list(permutations(range(n)))
        distances = groups = recognized = 0
        for c in representatives(n):
            count, seeds, forest = check_distances(n, c, perms)
            distances += count
            if n <= 4:
                count, calls = check_groups(c, seeds, forest, perms)
                groups += count
                recognized += calls
        print(f"d={n} distances={distances} native ranks={groups} recognitions={recognized}", flush=True)
