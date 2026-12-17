"""Check the one-word cube registration, its marked promotion, and the small census."""

from collections import Counter
from itertools import permutations, product
from math import factorial

from regina import engine as regina
from verify_full_wreath_native_doubling import compose, cycles, triangulation
from verify_removed_exceptional_cycle import orbit_sets


def recover_input(steps, internal_flags):
    a,b,t,s = steps
    def owners(parts):
        return {i:j for j,part in enumerate(parts) for i in part}
    cubes = orbit_sets([a,b,s])
    cube = owners(cubes)
    sides = orbit_sets([a,b])
    side = owners(sides)
    odd,even = owners(orbit_sets([a,s])),owners(orbit_sets([b,s]))
    vertices = [{(0,odd[i]) for i in f} | {(1,even[i]) for i in f} for f in sides]
    internal = {side[i] for i in internal_flags}
    mate = {}
    for j,f in enumerate(sides):
        destinations = {side[t[i]] for i in f}
        assert len(destinations) == 1
        mate[j] = destinations.pop()
    neighbours = {j:set() for j in range(len(cubes))}
    omitted = {}
    for j,flags in enumerate(cubes):
        local = {side[i] for i in flags}
        assert len(local) == 6
        for f in local:
            if f in internal:
                neighbours[j].add(cube[t[next(iter(sides[f]))]])
            else:
                opposite, = [g for g in local if vertices[f].isdisjoint(vertices[g])]
                assert opposite in internal
                omitted[f] = cube[t[next(iter(sides[opposite]))]]
    tetrahedra = sorted({tuple(sorted({j}|others)) for j,others in neighbours.items()})
    tet = owners(tetrahedra)
    assert all(len(c)==4 for c in tetrahedra)
    corner = {j:i for c in tetrahedra for i,j in enumerate(c)}
    faces = {}
    for f,j in omitted.items():
        i = cube[next(iter(sides[f]))]
        g = mate[f]
        receiving = cube[next(iter(sides[g]))]
        key = tet[i],corner[j],tet[receiving]
        images = faces.setdefault(key,{})
        images[corner[i]] = corner[receiving]
        images[corner[j]] = corner[omitted[g]]
    tri = regina.Triangulation3()
    cells = tri.newTetrahedra(len(tetrahedra))
    for (c,j,target),images in faces.items():
        assert len(images)==4 and len(set(images.values()))==4
        if cells[c].adjacentTetrahedron(j) is None:
            cells[c].join(j,cells[target],regina.Perm4(*(images[i] for i in range(4))))
    return tri


def cube_table(source):
    """A flag chooses a corner cube, a square of that cube and a square edge."""
    flags = [(t, i, j, k, h, b) for t in range(source.size())
             for i, j, k in permutations(range(4), 3) for h, b in product(range(2), repeat=2)]
    index = {f: q for q, f in enumerate(flags)}
    steps = [[] for _ in range(4)]
    for t, i, j, k, h, b in flags:
        remaining = 6 - i - j - k
        across_square = (t, j, i, k, 1, b)
        if h == 0:
            tet = source.tetrahedron(t)
            g = tet.adjacentGluing(j)
            across_square = (tet.adjacentTetrahedron(j).index(), g[i], g[j], g[k], 0, b)
        neighbours = [(t, i, j, remaining, h, (h+b) % 2),
                      (t, i, j, remaining, h, (1+h+b) % 2),
                      across_square, (t, i, remaining, k, b, h)]
        for step, neighbour in zip(steps, neighbours):
            step.append(index[neighbour])
    assert recover_input(steps, [i for i,f in enumerate(flags) if f[4]]).isoSig() == source.isoSig()
    shore = {0: 0}
    stack = [0]
    while stack:
        flag = stack.pop()
        for step in steps:
            neighbour = step[flag]
            assert step[neighbour] == flag
            if neighbour not in shore:
                shore[neighbour] = 1 - shore[flag]
                stack.append(neighbour)
            assert shore[neighbour] != shore[flag]
    black = sorted(i for i in shore if shore[i] == 0)
    assert len(black) == 48*source.size()
    number = {flag: i for i, flag in enumerate(black)}
    a, b, t, s = steps
    return tuple(tuple(number[a[other[i]]] for i in black) for other in (b, t, s))


def one_word(u, v, x):
    """Collapse a spanning tree of the graph of cubes and read all vx-circuits."""
    cubes = orbit_sets([u, x])
    owner = {i: c for c, cube in enumerate(cubes) for i in cube}
    assert all(len(cube) == 12 for cube in cubes)
    assert all(len(square) == 4 for square in orbit_sets([u, v]))
    parents = list(range(len(cubes)))
    def root(c):
        while c != parents[c]:
            c = parents[c]
        return c
    labels = [None] * len(u)
    ngens = 0
    for i in range(len(u)):
        if labels[i] is not None:
            continue
        j = v[i]
        assert len({i, u[i], j, u[j]}) == 4 and v[u[i]] == u[j]
        left, right = root(owner[i]), root(owner[j])
        label = 0
        if left != right:
            parents[left] = right
        else:
            ngens += 1
            label = ngens
        labels[i] = labels[u[i]] = label
        labels[j] = labels[u[j]] = -label
    if len({root(c) for c in range(len(cubes))}) != 1:
        return None
    assert ngens == 2*len(cubes)+1
    group = regina.GroupPresentation(ngens)
    for orbit in cycles(compose(v, x)):
        rel = regina.GroupExpression()
        for i in orbit:
            edge = labels[x[i]]
            if edge:
                rel.addTermLast(abs(edge)-1, 1 if edge > 0 else -1)
        group.addRelation(rel)
    group.simplify()
    return group


def promoted(u, v, x):
    d = len(v)
    z = list(v) + [v[0]]
    z[0] = d
    return u+(d,), tuple(z), x+(d,)


def stock(k):
    elements = [p for p in permutations(range(4))
                if sum(i>j for t,i in enumerate(p) for j in p[t+1:]) % 2 == 0]
    def table(s):
        return tuple(12*block+elements.index(compose(g,s)) for block in range(k) for g in elements)
    u, x = table((1,0,3,2)), table((1,2,0,3))
    ports = list(cycles(u))
    def matches(remaining, partial):
        if not remaining:
            yield bytes(partial)
            return
        a, *others = remaining
        for i, b in enumerate(others):
            for target in (b, b[::-1]):
                for l, r in zip(a,target):
                    partial[l],partial[r] = r,l
                yield from matches(others[:i]+others[i+1:],partial)
    # Left regular generators, and a cube swap at k=2, generate C(u,x).
    gens = []
    for block in range(k):
        for s in ((1,0,3,2), (1,2,0,3)):
            g = list(range(12*k))
            for i,a in enumerate(elements):
                g[12*block+i] = 12*block+elements.index(compose(s,a))
            gens.append(g)
    if k == 2:
        gens.append([(i+12)%24 for i in range(24)])
    return u, x, matches(ports, [0]*len(u)), gens


def census(k):
    u, x, tables, gens = stock(k)
    seen = set()
    counts = Counter()
    successful_conjugates = Counter()
    transitive_conjugates = Counter()
    direct_checks = 0
    for v in tables:
        if v in seen:
            continue
        orbit = {v}
        stack = [v]
        while stack:
            w = stack.pop()
            for g in gens:
                z = bytearray(len(g))
                for i,t in enumerate(g):
                    z[t] = g[w[i]]
                code = bytes(z)
                if code not in orbit:
                    orbit.add(code)
                    stack.append(code)
        seen.update(orbit)
        group = one_word(u,v,x)
        if group is None:
            continue
        counts['connected'] += len(orbit)
        if group.countGenerators() == 0:
            sphere = True
        elif not group.abelianisation().isTrivial():
            sphere = False
        else:
            sphere = triangulation((tuple(range(len(u))),u,v,x)).isSphere()
        if k == 1 or direct_checks < 40:
            tri = triangulation((tuple(range(len(u))),u,v,x))
            assert tri.isSphere() == sphere
            direct_checks += 1
        conjugate_orbit = set()
        for w in orbit:
            y = bytes(w[x[w[j]]] for j in range(len(w)))
            if sphere:
                conjugate_orbit.add(y)
            transitive_conjugates[y] += 1
            if sphere:
                successful_conjugates[y] += 1
        if sphere:
            if len(conjugate_orbit) == 12**k * factorial(k) and len(orbit_sets((u,x,y))) == 1:
                assert len(orbit) == len(conjugate_orbit)
                counts['rigid_named_conjugates'] += len(orbit)
            counts['spheres'] += len(orbit)
            counts['unmarked_tables'] += 1
    assert max(transitive_conjugates.values()) <= len(u)
    by_transitive_size = Counter()
    for y,s in successful_conjugates.items():
        by_transitive_size[transitive_conjugates[y]] += s
    print(f"successful named involutions by all-transitive multiplicity {dict(sorted(by_transitive_size.items()))}", flush=True)
    assert len(seen) == factorial(6*k)//factorial(3*k)
    named = counts['spheres']*12*k
    divisor = 12**k * factorial(k)
    assert named % divisor == 0
    counts['marked_symmetric'] = named//divisor
    fibres = Counter(successful_conjugates.values())
    assert sum(weight*number for weight,number in fibres.items()) == counts['spheres']
    assert max(fibres) <= len(u)
    print(f"positive named cubic conjugates by successful multiplicity {dict(sorted(fibres.items()))}",flush=True)
    print(f"k={k}, named pool {len(seen)}, {dict(counts)}",flush=True)


if __name__ == '__main__':
    for src in (regina.Example3.threeSphere(), regina.Example3.sphere(),
                regina.Example3.lens(5,2), regina.Example3.s2xs1(),
                regina.Example3.poincare()):
        u,v,x = cube_table(src)
        group = one_word(u,v,x)
        small = group.abelianisation()
        assert small == src.homology()
        assert (group.countGenerators()==0) == src.isSphere()
        if src.isSphere() or not small.isTrivial():
            for rows in ((u,v,x), promoted(u,v,x)):
                tri = triangulation((tuple(range(len(rows[0]))), *rows))
                assert tri.isValid() and tri.isClosed() and tri.homology() == small
                if src.size() == 1:
                    assert tri.isSphere() == src.isSphere()
        print(f"source {src.isoSig()}, degree {len(u)}, peripheral profile "
              f"{dict(sorted(Counter(map(len,cycles(compose(v,x)))).items()))}",flush=True)
    for k in (1,2):
        census(k)
