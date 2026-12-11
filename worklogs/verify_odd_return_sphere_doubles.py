"""Check odd-return doubles and one-sheet deletion directly on face tables."""

from collections import Counter
from itertools import permutations, product
from math import comb, factorial
from random import Random

from verify_edge_orbit_sphere_registration import regina
from verify_paired_edge_subdivisions import shore_table
from verify_telescopic_sphere_subgroups import (
    compose,
    cycles,
    disk_group,
    inverse,
    matching_pair,
    return_curves,
    transitive,
    triangulation,
)


def rooted_pair(r, g, root):
    # A root determines all names by directed, colour-ordered traversal.
    names = {root: 0}
    queue = [root]
    for vertex in queue:
        for other in (r[vertex], g[vertex]):
            if other not in names:
                names[other] = len(queue)
                queue.append(other)
    return tuple(tuple(names[p[i]] for i in queue) for p in (r, g))


def sphere_double(r, g):
    return triangulation((r, inverse(r), g, inverse(g)))


def bypass(row, vertex):
    def reindex(i):
        return i - (i > vertex)

    return tuple(
        reindex(row[vertex] if y == vertex else y)
        for x, y in enumerate(row)
        if x != vertex
    )


def insert(row, arrow):
    restored = list(row)
    restored.append(row[arrow])
    restored[arrow] = len(row)
    return tuple(restored)


def mixed_labels(r, g):
    d = len(r)
    labels = [[] for _ in range(2 * d)]
    for i, word in enumerate(return_curves(r, g)[len(cycles(r)) + len(cycles(g)) :]):
        for edge in word:
            labels[abs(edge) - 1].append(i)
    assert all(len(cell) == 2 for cell in labels)
    return list(map(tuple, labels))


def bipartite(r, g):
    signs = {0: 1}
    queue = [0]
    for x in queue:
        for y in (r[x], g[x]):
            if y not in signs:
                signs[y] = -signs[x]
                queue.append(y)
            elif signs[y] == signs[x]:
                return False
    return True


def verify_histogram(r, g):
    d = len(r)
    cells = mixed_labels(r, g)
    red, green = ([c for c in cycles(p) if len(c) % 2] for p in (r, g))
    if len(red) != 1 or len(green) != 1:
        return 0
    count = 0
    for a, b in product(red[0], green[0]):
        rr, gg = insert(r, a), insert(g, b)
        matches = cells[a] == cells[d + b]
        assert matches == bipartite(rr, gg)
        if matches:
            assert triangulation(shore_table(rr, gg)).isSphere()
            count += 1
    return count


def census(degree):
    counts = Counter()
    rows = tuple(permutations(range(degree)))
    seen = set()
    for r, g in product(rows, repeat=2):
        if not transitive(r, g):
            continue
        key = min(rooted_pair(r, g, i) for i in range(degree))
        if key in seen:
            continue
        seen.add(key)
        odd = sum(len(c) % 2 for p in (r, g) for c in cycles(p))
        if not odd:
            continue
        words = return_curves(r, g)
        group = disk_group(r, g, [w + w if len(w) % 2 else w for w in words])
        group.simplify()
        # A one-generator presentation with this abelianization is exactly C2.
        certifies_two = group.countGenerators() == 1 and group.abelianisation().isZn(2)
        tri = sphere_double(r, g)
        assert tri.isValid() and tri.isOrientable() and tri.isConnected()
        sphere = tri.isSphere()
        if certifies_two:
            assert sphere
        if sphere:
            assert odd == 2
            overlap = verify_histogram(r, g)
            aut = sum(rooted_pair(r, g, i) == key for i in range(degree))
            counts["successful arrow pairs"] += overlap
            counts["labelled pointed insertions"] += overlap * (
                factorial(degree) // aut
            )
        mixed_counts = (len(cycles(compose(g, r))), len(cycles(compose(inverse(g), r))))
        common = len(cycles(r)) + len(cycles(g)) - degree
        planar = any(common + faces == 2 for faces in mixed_counts)
        if odd == 2 and planar:
            assert certifies_two and sphere
        counts["eligible"] += 1
        counts["sphere"] += sphere
        counts["proved C2"] += certifies_two
        counts["sphere, both ribbon genera positive"] += sphere and not planar
    return dict(counts)


def inaccessible_source():
    r = (0, 2, 1, 4, 3)
    g = (1, 3, 0, 2, 4)
    group = disk_group(r, g, [w * (1 + len(w) % 2) for w in return_curves(r, g)])
    group.simplify()
    assert group.countGenerators() == 1 and group.abelianisation().isZn(2)
    assert sphere_double(r, g).isSphere() and verify_histogram(r, g) == 0
    # The red fixed point 0 anchors the surviving first four seed stations.
    assert (g[0], g[g[0]], r[g[g[0]]]) == (1, 3, 4)
    return r, g


def graft(seed, seed_site, rows, vertex):
    kept = [v for v in range(len(rows[0])) if v != vertex]
    hosts = {v: i + len(seed[0]) for i, v in enumerate(kept)}
    names = [v for v in range(len(seed[0])) if v != seed_site] + list(hosts.values())
    index = {v: i for i, v in enumerate(names)}
    result = []
    for small, row in zip(seed, rows, strict=True):
        arrows = {i: v for i, v in enumerate(small) if i != seed_site}
        for i in kept:
            arrows[hosts[i]] = hosts[row[i]] if row[i] != vertex else small[seed_site]
        arrows[small.index(seed_site)] = hosts[row[vertex]]
        result.append(tuple(index[arrows[v]] for v in names))
    return tuple(result)


def recapping(result, old):
    body = sorted(set(range(len(result[0]))) - old)
    body_names = {v: i for i, v in enumerate(body)}
    restored = []
    for p in result:
        (entrance,) = (p[v] for v in old if p[v] not in old)
        restored.append(
            tuple(body_names[p[v]] if p[v] not in old else len(body) for v in body)
            + (body_names[entrance],)
        )
    return restored


def check_recapping(result, old, source_rows, vertex):
    restored = recapping(result, old)
    assert rooted_pair(*restored, len(restored[0]) - 1) == rooted_pair(
        *source_rows, vertex
    )


def graft_at_inaccessible_seed(seed, rows, vertex):
    rr, gg = graft(seed, 2, rows, vertex)
    (red_anchor,) = (i for i, v in enumerate(rr) if i == v)
    first = gg[red_anchor]
    third = gg[first]
    fourth = rr[third]
    old = {red_anchor, first, third, fourth}
    assert len(old) == 4
    check_recapping((rr, gg), old, rows, vertex)
    assert verify_histogram(rr, gg) == 0
    return sphere_double(rr, gg)


def stretch(rows, colour, start):
    p, other = (list(rows[c]) for c in (colour, 1 - colour))
    a = len(p)
    end = p[start]
    p[start] = a
    p.extend((a + 1, end))
    other.extend((a + 1, a))
    return (p, other) if colour == 0 else (other, p)


def rectangular_check():
    total = 0
    body = matching_pair(((0, 1), (1, 0), (0, 1), (1, 0)))
    for i, j in product(range(1, 5), range(4)):
        rows = ((0,), (0,))
        for colour, count in enumerate((i, j)):
            for _ in range(count):
                rows = stretch(rows, colour, 0)
        site = len(rows[0])
        rows = stretch(rows, 1, rows[0][0])
        for t in range(len(body[0])):
            rr, gg = graft(rows, site, body, t)
            assert sphere_double(rr, gg).isSphere()
            assert verify_histogram(rr, gg) == (i + 1) * (j + 1)
            red, green = (
                next(set(c) for c in cycles(p) if len(c) % 2) for p in (rr, gg)
            )
            (origin,) = red & green
            extra = inverse(gg)[rr[rr[origin]]]
            check_recapping((rr, gg), red | green | {extra}, body, t)
            total += 1
    return total


def sockets(r, g):
    odd = [next(set(c) for c in cycles(p) if len(c) % 2) for p in (r, g)]
    (origin,) = odd[0] & odd[1]
    slots = []
    for colour, row in enumerate((r, g)):
        a = row[origin]
        while a != origin:
            b = row[a]
            slots.extend(((1 - colour, a, b), (1 - colour, b, a)))
            a = row[b]
    return odd[0] | odd[1], slots


def socket_check():
    bodies = (
        matching_pair(((0,),) * 4),
        matching_pair(((0, 1), (1, 0), (0, 1), (1, 0))),
    )
    rng = Random(621)
    total = 0
    for i, j in ((0, 0), (0, 2), (1, 1), (2, 1)):
        base = ((0,), (0,))
        for colour, count in enumerate((i, j)):
            for _ in range(count):
                base = stretch(base, colour, 0)
        _, slots = sockets(*base)
        for mask in range(1 << len(slots)):
            rows = base
            pending, expected = [], {}
            for pos, (colour, a, _) in enumerate(slots):
                if mask >> pos & 1:
                    body = bodies[(pos + mask) % len(bodies)]
                    root = pos % len(body[0])
                    pending.append((len(rows[0]), body, root))
                    expected[pos] = rooted_pair(*body, root)
                    rows = stretch(rows, colour, a)
            for site, body, root in reversed(pending):
                rows = graft(rows, site, body, root)
            # Complete a permitted arrow pair, relabel, and delete only the output mark.
            d = len(rows[0])
            red, green = (next(c for c in cycles(p) if len(c) % 2) for p in rows)
            cells = mixed_labels(*rows)
            joins = [(a, b) for a, b in product(red, green) if cells[a] == cells[d + b]]
            assert len(joins) == (i + 1) * (j + 1)
            chosen = rng.choice(joins)
            completed = [insert(p, a) for p, a in zip(rows, chosen, strict=True)]
            assert triangulation(shore_table(*completed)).isSphere()
            names = list(range(d + 1))
            rng.shuffle(names)
            back = inverse(names)
            enlarged = [tuple(names[p[t]] for t in back) for p in completed]
            rr, gg = (bypass(p, names[d]) for p in enlarged)
            old, actual_slots = sockets(rr, gg)
            exits = {}
            for pos, (colour, a, b) in enumerate(actual_slots):
                p = (rr, gg)[colour]
                extra = inverse(p)[b]
                if extra != a:
                    old.add(extra)
                    exits[pos] = p[a]
            assert exits.keys() == expected.keys()
            covered = set(old)
            for pos, entry in exits.items():
                component = {entry}
                queue = [entry]
                for x in queue:
                    for p in (rr, gg, inverse(rr), inverse(gg)):
                        if p[x] not in old and p[x] not in component:
                            component.add(p[x])
                            queue.append(p[x])
                assert not covered & component
                covered |= component
                outside = set(range(d)) - component
                restored = recapping((rr, gg), outside)
                assert rooted_pair(*restored, len(component)) == expected[pos]
            assert len(covered) == d
            total += 1
    return total


def flag_rows(tri):
    chambers = list(product(range(tri.size()), permutations(range(4))))
    adjacent = {}
    for i, flag in chambers:
        neighbours = []
        for colour in range(3):
            other = list(flag)
            other[colour], other[colour + 1] = other[colour + 1], other[colour]
            neighbours.append((i, tuple(other)))
        tet = tri.tetrahedron(i)
        p = tet.adjacentGluing(flag[-1])
        neighbours.append(
            (tet.adjacentTetrahedron(flag[-1]).index(), tuple(p[c] for c in flag))
        )
        adjacent[i, flag] = neighbours
    shore = {chambers[0]: 0}
    queue = [chambers[0]]
    for t in queue:
        for u in adjacent[t]:
            if u not in shore:
                shore[u] = 1 - shore[t]
                queue.append(u)
            assert shore[u] != shore[t]
    first, second = ([c for c in chambers if shore[c] == s] for s in (0, 1))
    positions = {x: i for i, x in enumerate(second)}
    return tuple(tuple(positions[adjacent[c][f]] for c in first) for f in range(4))


def lens_check():
    lens = regina.Example3.lens(3, 1)
    r, g = matching_pair(flag_rows(lens))
    rr, gg = (bypass(p, 0) for p in (r, g))
    table = sphere_double(rr, gg)
    expected = regina.AbelianGroup(lens.homology())
    expected.addGroup(lens.homology())
    assert table.isClosed() and table.homology() == expected and not table.isSphere()
    words = [w * (1 + len(w) % 2) for w in return_curves(rr, gg)]
    assert disk_group(rr, gg, words).abelianisation().isZn(6)
    return table.size()


def deletion_check(masses):
    total = Counter()
    seed = inaccessible_source()
    for m in range(1, 4):
        identity = tuple(range(m))
        normalized_spheres = 0
        for tail in product(permutations(identity), repeat=3):
            rows = (identity,) + tail
            r, g = matching_pair(rows)
            if not transitive(r, g):
                continue
            tri = triangulation(rows)
            if not tri.isClosed():
                continue
            old_sphere = tri.isSphere()
            normalized_spheres += old_sphere
            for vertex in range(2 * m):
                rr, gg = (bypass(p, vertex) for p in (r, g))
                assert transitive(rr, gg)
                assert all(sum(len(c) % 2 for c in cycles(p)) == 1 for p in (rr, gg))
                new = sphere_double(rr, gg)
                assert new.isClosed() and new.isSphere() == old_sphere
                homology = regina.AbelianGroup(tri.homology())
                homology.addGroup(tri.homology())
                assert new.homology() == homology
                predecessors = (inverse(p)[vertex] for p in (r, g))
                recovery = tuple(
                    insert(p, a - (a > vertex))
                    for p, a in zip((rr, gg), predecessors, strict=True)
                )
                assert rooted_pair(*recovery, 2 * m - 1) == rooted_pair(r, g, vertex)
                total["sphere" if old_sphere else "other closed manifold"] += 1
                if old_sphere:
                    assert graft_at_inaccessible_seed(seed, (r, g), vertex).isSphere()
                    total["recovered from zero-overlap source"] += 1
        assert (
            masses[2 * m - 1] == comb(2 * m, m) * factorial(m) * normalized_spheres // 2
        )
    return dict(total)


if __name__ == "__main__":
    inaccessible_source()
    masses = {}
    for d in range(1, 6):
        result = census(d)
        masses[d] = result["labelled pointed insertions"]
        print(f"degree {d}: {result}")
    print("Recovered deleted chambers:", deletion_check(masses))
    print("Lens space double checked on", lens_check(), "tetrahedra")
    print("Recovered exact rectangular overlaps:", rectangular_check())
    print("Recovered simultaneous directed socket configurations:", socket_check())
