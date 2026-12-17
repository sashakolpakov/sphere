"""Check the 12n+1 symmetric promotion, coset weights and matching reconstruction."""

from collections import Counter
from math import factorial

from regina import engine as regina

from verify_flag_origami_realization import flag_matchings
from verify_fixed_group_six_return_counts import orbit_count
from verify_full_wreath_native_doubling import compose, cycles, group_order, inverse, triangulation
from verify_prime_block_symmetric_monodromy import centralizer_size, insert_melon, two_colour_return
from verify_two_block_cubic_six_words import filled_group


def table(tri, promote):
    size = 12*tri.size()
    rows = [list(range(size)), *map(list, flag_matchings(tri))]
    if promote:
        insert_melon(rows, 0, 0)
    return tuple(tuple(two_colour_return(rows, c, 2)) for c in (0, 1, 3))


def transport(source, target, start, dest):
    """Extend a single sheet image as an isomorphism on its source orbit."""
    mapping = {start: dest}
    used = {dest}
    pending = [start]
    for i in pending:
        for g, h in zip(source, target):
            j, k = g[i], h[mapping[i]]
            if j in mapping:
                if mapping[j] != k:
                    return None
            else:
                if k in used:
                    return None
                mapping[j] = k
                used.add(k)
                pending.append(j)
    return mapping


def connectors(u, gamma, other):
    """All transitive involutive intertwiners on the named sheets."""
    n = len(u)
    source = (gamma, u, other)
    target = (inverse(gamma), other, u)
    if orbit_count(source) > 2:
        return []
    result = []
    for dest in range(n):
        mapping = transport(source, target, 0, dest)
        if mapping is None:
            continue
        if len(mapping) < n:
            if len(mapping)*2 != n or set(mapping) & set(mapping.values()):
                continue
            mapping.update({b: a for a, b in list(mapping.items())})
        z = tuple(mapping[i] for i in range(n))
        if compose(z, z) != tuple(range(n)):
            continue
        if any(set(c) & {z[i] for i in c} for c in cycles(gamma)):
            continue
        assert compose(z, compose(gamma, z)) == inverse(gamma)
        assert compose(z, compose(u, z)) == other
        result.append(z)
    return result


def unpromoted_check(tri):
    u, v, x = table(tri, False)
    gamma = compose(inverse(u), v)
    z = compose(inverse(u), x)
    unit = tuple(range(len(u)))
    assert compose(u, u) == compose(z, z) == unit
    assert all(len(c) == 3 for c in cycles(gamma))
    assert compose(z, compose(gamma, z)) == inverse(gamma)
    other = compose(z, compose(u, z))
    count = orbit_count((gamma, u, other))
    possible = connectors(u, gamma, other)
    assert count <= 2 and z in possible and len(possible) <= len(u)
    return count, len(possible)


def fixed_pair_check(tri):
    n = tri.size()
    u, v, x = table(tri, True)
    d = len(x)
    unit = tuple(range(d))
    e, = (i for i in unit if v[i] == i)
    assert d == 12*n+1 and x[e] == e
    assert group_order((u, v, x)) == factorial(d)
    assert centralizer_size(u, v) == 12**(n-1)*factorial(n-1)
    big = triangulation((u, v, x, unit))
    assert big.isClosed() and big.isSphere() == tri.isSphere()
    native = filled_group(dict(x=u, y=v, z=x), ('x', 'y', 'z', 'xY', 'xZ', 'yZ'))
    native.simplify()
    assert native.abelianisation() == tri.homology()
    return str(native), (u, v)


def full_coset(tri):
    u, v, x = table(tri, True)
    n = len(x)
    assert n == 25
    moves = (u, v)
    base = 12
    while len(transport(moves, moves, base, base)) != 12:
        base = (base+1) % n
    conjugates = tuple(compose(inverse(x), compose(g, x)) for g in moves)
    counts = Counter()
    for dest in range(n):
        mapping = transport(moves, moves, base, dest)
        if mapping is None:
            continue
        c = tuple(mapping.get(i, i) for i in range(n))
        xx = compose(c, x)
        # c acts on the target of x, so x^-1 c^-1 Y c x is fixed.
        assert tuple(compose(inverse(xx), compose(g, xx)) for g in moves) == conjugates
        assert orbit_count((*moves, xx)) == 1
        output = triangulation((u, v, xx, tuple(range(n))))
        counts['sphere' if output.isSphere() else str(output.homology())] += 1
    assert sum(counts.values()) == centralizer_size(u, v)
    return counts


def half_group(src):
    tri = regina.Triangulation3(src)
    tri.subdivide()
    u, v, x = table(tri, False)
    gamma = compose(inverse(u), v)
    z = compose(inverse(u), x)
    other = compose(z, compose(u, z))
    action = (gamma, u, other)
    part = sorted(transport(action, action, 0, 0))
    assert 2*len(part) == len(x)
    index = {s: i for i, s in enumerate(part)}
    perms = {key: tuple(index[g[s]] for s in part) for key, g in zip("guw", action)}
    # The first five disk families are the defining relations of the two
    # regular finite factors. Only uw supplies an additional peripheral return.
    group = filled_group(perms, ("g", "u", "w", "ug", "wG", "uw"))
    group.simplify()
    assert group.abelianisation() == src.homology()
    return str(group)


def main():
    sphere = regina.Example3.threeSphere()
    lens = regina.Example3.lens(5, 2)
    first, y1 = fixed_pair_check(sphere)
    second, y2 = fixed_pair_check(lens)
    assert y1 == y2
    print('Degree 13, identical retained pair, native groups:', first, second)
    fixtures = (sphere, lens, regina.Example3.sphere(), regina.Example3.s2xs1(),
                regina.Example3.lens(3, 1), regina.Example3.lens(2, 1),
                regina.Example3.simplicialSphere(), regina.Example3.poincare())
    for tri in fixtures:
        orbits, count = unpromoted_check(tri)
        print('Native size, double-cover orbits, literal connectors:', tri.size(), orbits, count)
    count = full_coset(regina.Example3.sphere())
    assert count == {'sphere': 1, '16 Z': 8, '12 Z': 3}
    print('Complete degree-25 coset:', dict(count))
    for src in (sphere, lens, regina.Example3.s2xs1()):
        print('One-shore return group:', src.isoSig(), half_group(src))


if __name__ == '__main__':
    main()
