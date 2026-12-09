"""Enumerate planar cubic dessins and oriented one-vertex triangulations realizing them."""
import argparse
from collections import Counter, defaultdict


def rotate(x, offset):
    return x - x % 3 + (x + offset) % 3


def cusp_cycles(t):
    seen, cycles = set(), []
    for x in range(len(t)):
        if x in seen:
            continue
        cycle = []
        while x not in seen:
            seen.add(x)
            cycle.append(x)
            x = rotate(t[x], -1)
        cycles.append(cycle)
    return cycles


def chart(t, root):
    order = [rotate(root, j) for j in range(3)]
    label = [-1] * len(t)
    for i, x in enumerate(order):
        label[x] = i
    for x in order:
        y = t[x]
        if label[y] == -1:
            for j in range(3):
                dart = rotate(y, j)
                label[dart] = len(order)
                order.append(dart)
    if len(order) != len(t):
        raise ValueError("expected a connected link")
    return tuple(label[t[x]] for x in order), order, label


def rooted_maps(n):
    """Canonical exploration: discover a triangle or split a boundary cycle."""
    size = 12 * n
    t = list(range(size))

    def grow(used, start):
        x = next((i for i in range(start, used) if t[i] == i), used)
        if x == used:
            if used == size:
                yield tuple(t)
            return
        # Unpaired slots are temporarily fixed by t. Joining different
        # boundary cycles of a connected partial graph would add genus.
        y = rotate(t[x], -1)
        while y != x:
            if t[y] == y:
                t[x], t[y] = y, x
                yield from grow(used, x + 1)
                t[x], t[y] = x, y
            y = rotate(t[y], -1)
        if used < size:
            t[x], t[used] = used, x
            yield from grow(used + 3, x + 1)
            t[x], t[used] = x, used
    yield from grow(3, 0)


def compatible(u, starts):
    """Every completed orbit of a = u b^{-1} has length exactly three."""
    for x in starts:
        start = rotate(x, 1)
        z = start
        for step in range(1, 4):
            z = u[rotate(z, -1)]
            if z == -1:
                break
            if (z == start) != (step == 3):
                return False
    return True


def completion_counts(t, cycles=None, charts=None):
    """Count realizations on the given labelled link and up to oriented isomorphism."""
    bins = defaultdict(list)
    for cycle in cusp_cycles(t) if cycles is None else cycles:
        bins[len(cycle)].append(cycle)
    if any(len(group) % 2 for group in bins.values()):
        return 0, 0
    if charts is None:
        charts = [chart(t, x) for x in range(len(t))]
    symmetries = [(order, label) for key, order, label in charts
                  if key == charts[0][0]]
    groups = sorted(bins.values(), key=lambda group: (len(group), -len(group[0])))
    u = [-1] * len(t)
    orbits = set()
    labelled = 0

    def search(i, remaining):
        nonlocal labelled
        if not remaining:
            if i + 1 < len(groups):
                search(i + 1, groups[i + 1])
                return
            if compatible(u, range(len(u))):
                labelled += 1
                orbits.add(min(tuple(label[u[x]] for x in order)
                               for order, label in symmetries))
            return
        first, *tail = remaining
        width = len(first)
        for j, other in enumerate(tail):
            for shift in range(width):
                for k, x in enumerate(first):
                    y = other[(shift - k) % width]
                    u[x], u[y] = y, x
                if compatible(u, first + other):
                    search(i, tail[:j] + tail[j + 1:])
                for x in first + other:
                    u[x] = -1
    search(0, groups[0])
    return labelled, len(orbits)


def census(n):
    seen = set()
    totals, histogram = Counter(), Counter()
    profiles = defaultdict(set)
    for t in rooted_maps(n):
        totals["rooted planar links"] += 1
        if t in seen:
            continue
        charts = [chart(t, x) for x in range(len(t))]
        seen.update(key for key, _, _ in charts)
        cycles = cusp_cycles(t)
        assert len(cycles) == 2 * n + 2
        profile = tuple(sorted(map(len, cycles)))
        totals["planar links"] += 1
        if all(m % 2 == 0 for m in Counter(profile).values()):
            totals["even width multiplicities"] += 1
        labelled, count = completion_counts(t, cycles, charts)
        histogram[count] += 1
        totals["realizable links"] += bool(count)
        totals["oriented triangulations"] += count
        profiles[profile].add(bool(count))
        if count:
            aut = sum(key == charts[0][0] for key, _, _ in charts)
            numerator = len(t) * labelled
            assert numerator % aut == 0
            totals["rooted triangulations"] += numerator // aut
    assert len(seen) == totals["rooted planar links"]
    totals["profiles with both outcomes"] = sum(len(p) == 2 for p in profiles.values())
    return dict(totals), dict(sorted(histogram.items()))


def bipyramid(m):
    if m < 3:
        raise ValueError("need at least three ring vertices")
    triangles = [(m, i, (i + 1) % m) for i in range(m)]
    triangles += [(m + 1, (i + 1) % m, i) for i in range(m)]
    t = [-1] * (6 * m)
    slots = {}
    for i, tri in enumerate(triangles):
        for j, x in enumerate(tri):
            y = tri[(j + 1) % 3]
            dart = 3 * i + j
            if (y, x) in slots:
                other = slots.pop((y, x))
                t[dart], t[other] = other, dart
            else:
                slots[(x, y)] = dart
    assert not slots
    return tuple(t)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    choice = parser.add_mutually_exclusive_group(required=True)
    choice.add_argument("--tetrahedra", type=int)
    choice.add_argument("--bipyramid", type=int)
    args = parser.parse_args()
    if args.tetrahedra is not None:
        if args.tetrahedra < 1:
            parser.error("expected a positive tetrahedron count")
        print(*census(args.tetrahedra), sep="\n")
    else:
        print("realizations on labelled link, oriented isomorphism classes:",
              completion_counts(bipyramid(args.bipyramid)))
