"""Check the parity repair by paired subdivisions at directed edges."""

from itertools import combinations
from math import comb

from verify_telescopic_sphere_subgroups import (
    compose,
    cycles,
    inverse,
    matching_pair,
    transitive,
    triangulation,
)


def subdivide(r, g, pairs):
    """An entry (colour, u, v) selects the directed edges leaving u and v."""
    old = (r, g)
    degree = len(r)
    rows = [list(r), list(g)]
    used = set()
    for colour, u, v in pairs:
        assert u != v and 0 <= u < degree and 0 <= v < degree
        assert (colour, u) not in used and (colour, v) not in used
        used.update(((colour, u), (colour, v)))
        a, b = len(rows[0]), len(rows[0]) + 1
        rows[colour][u], rows[colour][v] = a, b
        rows[colour].extend((old[colour][u], old[colour][v]))
        rows[1 - colour].extend((b, a))
    result = tuple(map(tuple, rows))
    assert all(sorted(row) == list(range(len(row))) for row in result)
    return result


def erase(rows, old_sites):
    old_sites = set(old_sites)
    fresh = set(range(len(rows[0]))) - old_sites
    restored, pairs = [], []
    for colour, row in enumerate(rows):
        mappings = {}
        for u in sorted(old_sites):
            a = row[u]
            if a in fresh:
                b = rows[1 - colour][a]
                assert (
                    b in fresh
                    and a != b
                    and rows[1 - colour][b] == a
                    and row[a] in old_sites
                )
                if a < b:
                    v = row.index(b)
                    assert v in old_sites
                    pairs.append((colour, *sorted((u, v))))
                a = row[a]
            mappings[u] = a
        restored.append(mappings)
    assert len(fresh) == 2 * len(pairs)
    return tuple(restored), sorted(pairs)


def mixed_counts(r, g):
    return len(cycles(compose(g, r))), len(cycles(compose(inverse(g), r)))


def shore_table(r, g):
    d = len(r)
    assert transitive(r, g)
    shore = {0: 0}
    queue = [0]
    for x in queue:
        for y in (r[x], g[x]):
            if y not in shore:
                shore[y] = 1 - shore[x]
                queue.append(y)
            assert shore[x] != shore[y]
    first, second = [sorted(x for x in queue if shore[x] == i) for i in range(2)]
    assert len(first) == len(second) == d // 2
    positions = [{x: i for i, x in enumerate(part)} for part in (first, second)]
    rows = []
    for p in (r, g):
        back = inverse(p)
        rows.append(tuple(positions[1][p[x]] for x in first))
        rows.append(tuple(positions[1][back[x]] for x in first))
    rows = tuple(rows)
    named = first + second
    relabel = {old: new for new, old in enumerate(named)}
    assert matching_pair(rows) == tuple(
        tuple(relabel[p[x]] for x in named) for p in (r, g)
    )
    return rows


def noncrossing(start, stop):
    if start == stop:
        yield []
        return
    for other in range(start + 1, stop, 2):
        for left in noncrossing(start + 1, other):
            for right in noncrossing(other + 1, stop):
                yield [(0, start, other), *left, *right]


def check(r, g, pairs):
    d = len(r)
    new = subdivide(r, g, pairs)
    assert mixed_counts(*new) == tuple(old + len(pairs) for old in mixed_counts(r, g))
    assert all(len(c) % 2 == 0 for p in new for c in cycles(p))
    old, recovered = erase(new, range(d))
    assert old == tuple(dict(enumerate(row)) for row in (r, g))
    assert recovered == sorted((c, *sorted((u, v))) for c, u, v in pairs)
    rows = shore_table(*new)
    tri = triangulation(rows)
    assert (
        tri.size() == len(new[0])
        and tri.isClosed()
        and tri.isValid()
        and tri.isSphere()
    )
    return new, tri


def main():
    for d in range(2, 13, 2):
        r = tuple(range(d))
        g = tuple((i + 1) % d for i in range(d))
        named, unmarked = 0, set()
        mixed, mixed_unmarked = 0, set()
        for pairs in noncrossing(0, d):
            new, tri = check(r, g, pairs)
            if d >= 4:
                # The unique long green cycle gives the old sites without a mark.
                (old_sites,) = [c for c in cycles(new[1]) if len(c) > 2]
                _, recovered = erase(new, old_sites)
                assert recovered == sorted(pairs)
            named += 1
            unmarked.add(tri.isoSig())
            for u, v in combinations(range(d), 2):
                both = [*pairs, (1, u, v)]
                if mixed_counts(*subdivide(r, g, both)) != (1 + len(both),) * 2:
                    continue
                _, augmented = check(r, g, both)
                mixed += 1
                mixed_unmarked.add(augmented.isoSig())
        assert named == comb(d, d // 2) // (d // 2 + 1)
        assert mixed == (2 * comb(d, d // 2 - 2) if d >= 4 else 0)
        print(
            f"old degree {d}: {named} red matchings, {len(unmarked)} unmarked spheres on {2 * d} tetrahedra; "
            f"{mixed} maximal mixed-colour configurations, {len(mixed_unmarked)} unmarked spheres on {2 * d + 2} tetrahedra"
        )


if __name__ == "__main__":
    main()
