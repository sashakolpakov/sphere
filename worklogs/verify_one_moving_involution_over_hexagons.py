"""Check one planar marginal and the three-letter relators for a free hexagon action."""

from collections import Counter
from random import Random

from regina import engine as regina
from verify_forest_enrichment_of_return_orders import matchings
from verify_full_wreath_native_doubling import triangulation
from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse, orbit
from verify_triangle_cactus_transfer import flag_rotations


def orbits(*perms):
    unvisited = set(range(len(perms[0])))
    while unvisited:
        seed = min(unvisited)
        component = [seed]
        unvisited.remove(seed)
        for i in component:
            for p in perms:
                if p[i] in unvisited:
                    unvisited.remove(p[i])
                    component.append(p[i])
        yield component


def on_flags(tri):
    rows, opposite = flag_rotations(tri)
    black = sorted(v for v, row in rows.items() if row[1] % 4 == 1)
    white = {v: i for i, v in enumerate(sorted(set(rows)-set(black)))}
    table = [tuple(white[opposite[4*v+c]//4] for v in black) for c in range(4)]
    return tuple(compose(inverse(table[i]), table[j]) for i, j in ((0, 2), (0, 3), (3, 1)))


def triangular(r, t, v):
    n = len(r)
    tr, theta = compose(t, r), compose(v, t)
    blue = list(orbits(v, tr))
    ends = {i: k for k, comp in enumerate(blue) for i in comp}
    faces = cycles(v) + cycles(tr) + cycles(compose(v, tr))
    planar = all(sum(ends[f[0]] == k for f in faces) == len(comp)+2
                 for k, comp in enumerate(blue))
    if not planar:
        return None
    parent = list(range(len(blue)))

    def root(x):
        while x != parent[x]:
            x = parent[x]
        return x

    directed = {}
    rank = 0
    for polygon in orbits(r, t):
        i = polygon[0]
        u, w = root(ends[i]), root(ends[t[i]])
        name = 0
        if u == w:
            rank += 1
            name = rank
        else:
            parent[u] = w
        j = i
        while j not in directed:
            directed[j], directed[t[j]] = name, -name
            j = tr[j]
    assert len({root(i) for i in range(len(blue))}) == 1
    assert len(directed) == n
    group = regina.GroupPresentation(rank)
    short = True
    for hexagon in orbits(t, v):
        assert len(hexagon) == 6
        i = hexagon[0]
        row = [directed[j] for j in (i, theta[i], theta[theta[i]]) if directed[j]]
        short &= len(set(map(abs, row))) <= 2
        word = regina.GroupExpression()
        for letter in row:
            word.addTermLast(abs(letter)-1, 1 if letter > 0 else -1)
        group.addRelation(word)
    return group, short


def check(r, t, v, old=None):
    n = len(r)
    if orbit(r, t, v) != n:
        return "disconnected"
    native = triangulation((tuple(range(n)), v, t, compose(t, r)))
    result = triangular(r, t, v)
    if not result:
        assert not native.isSphere()
        return "nonplanar"
    group, short = result
    native.simplify()
    h = group.abelianisation()
    assert h == native.homology()
    group.simplify()
    if old is not None:
        assert h == old.homology()
    if short:
        assert h.isTrivial() == native.isSphere()
    if native.isSphere():
        assert group.countGenerators() == 0
    return "sphere" if native.isSphere() else "other planar"


def hexagons(n):
    v = tuple(i ^ 1 for i in range(n))
    t = tuple(6*(i//6)+(i+(1 if i % 2 else -1)) % 6 for i in range(n))
    return t, v


def main():
    counts = Counter()
    for n in (6, 12):
        t, v = hexagons(n)
        for pairs in matchings(list(range(n))):
            r = dict(pairs)
            r.update((b, a) for a, b in pairs)
            counts[check(tuple(map(r.__getitem__, range(n))), t, v)] += 1
    rng = Random(107)
    for n in (18, 24):
        t, v = hexagons(n)
        for _ in range(400):
            labels = rng.sample(range(n), n)
            r = dict(zip(labels[::2], labels[1::2]))
            r.update((b, a) for a, b in list(r.items()))
            counts[check(tuple(map(r.__getitem__, range(n))), t, v)] += 1
    print("Moving involutions", dict(counts))
    for tri in (regina.Example3.threeSphere(), regina.Example3.lens(5, 2),
                regina.Example3.poincare(), regina.Example3.threeTorus()):
        r, t, v = on_flags(tri)
        assert all(len(row) == 3 for row in cycles(compose(v, t)))
        group, _ = triangular(r, t, v)
        assert group.abelianisation() == tri.homology()
        assert check(r, t, v, tri) == ("sphere" if tri.isSphere() else "other planar")
        if not tri.isSphere() and tri.homology().isTrivial():
            group.simplify()
            assert len(group.enumerateCovers(5)) == len(tri.group().enumerateCovers(5)) > 0
        print(len(r), "flags:", tri.homology())


if __name__ == "__main__":
    main()
