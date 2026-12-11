"""Count the physical outputs of all internal splice histories on two Schreier paths."""

from collections import Counter

from verify_nested_chamber_replacement import canonical, graph, native
from verify_punctured_schreier_sphere_cores import punctured_strong


def splice(rows, site):
    """Replace a sheet by x--Q--z--P--y. Keep x on its old numerical label."""
    x, z, y = site, len(rows[0]), len(rows[0]) + 1
    updated = []
    for i, row in enumerate(rows[1:]):
        assert row[site] != site
        take = y if i == 2 else x
        other = x if i == 2 else y
        image = list(row) + [None, None]
        for source, target in enumerate(row):
            image[take if source == site else source] = (
                take if target == site else target
            )
        image[other], image[z] = z, other
        assert set(image) == set(range(y + 1))
        updated.append(tuple(image))
    return (tuple(range(y + 1)), *updated)


def paths(rows):
    ident, a, b, d = rows
    neighbours = {i: [] for i in ident}
    for i in ident:
        if a[i] != i and a[i] == b[i] and a[a[i]] == b[a[i]] == i:
            neighbours[i].append(a[i])
        if d[i] != i and d[d[i]] == i:
            neighbours[i].append(d[i])
    visited = set()
    result = []
    for start in ident:
        if len(neighbours[start]) >= 2 or start in visited:
            continue
        path = [start]
        visited.add(start)
        for v in path:
            for w in neighbours[v]:
                if w not in visited:
                    visited.add(w)
                    path.append(w)
        result.append(path)
    assert len(visited) == len(ident)  # The test host has only paths.
    return result


def main():
    ident = tuple(range(4))
    invol = (1, 0, 3, 2)
    donor = (ident, invol, invol, (2, 3, 0, 1))
    assert punctured_strong(donor)
    assert native(graph(donor)) == "iLLzQPcceefgghhhaaaaaaaaa"

    seed = (ident, (0, 2, 3, 1), invol, (2, 3, 0, 1))
    seed = splice(splice(seed, 2), 1)
    assert sorted(map(len, paths(seed))) == [4, 4]
    root = 0
    level = [seed]
    for depth in range(5):
        counts = Counter()
        following = {}
        for rows in level:
            assert punctured_strong(rows)
            physical = graph(rows)
            native(physical)
            key = canonical(physical, root)
            assert key not in counts
            counts[key] = 1
            for path in paths(rows):
                assert root not in path[1:-1]
                expected = None
                for site in path[1:-1]:
                    child = splice(rows, site)
                    key = canonical(graph(child), root)
                    if expected is not None:
                        assert key == expected
                    expected = key
                    following[key] = child
        assert len(counts) == depth + 1
        print(
            f"{depth} splices on two paths: {len(counts)} rooted prime sphere outputs"
        )
        level = list(following.values())


if __name__ == "__main__":
    main()
