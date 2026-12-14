"""Verify the signed red projection of the paired-height curve on the ear interface."""

import sys
from collections import defaultdict
from itertools import pairwise, permutations, product
from math import factorial

from verify_mirrored_clock_disks import cut_mixed_chart, outer_disk
from verify_mirrored_ear_unlink import (
    disk_orientation,
    fixture,
    incident_faces,
    material,
    q,
)


def pairs(items):
    assert len(items) % 2 == 0
    return list(zip(items[::2], items[1::2]))


def alternating_signs(time_pairs, height_pairs):
    """Orient each alternating circuit up at its first unvisited time station."""
    partner = [
        {a: b for edge in edges for a, b in (edge, edge[::-1])}
        for edges in (time_pairs, height_pairs)
    ]
    signs = {}
    cycles = []
    for seed, _ in time_pairs:
        if seed in signs:
            continue
        chain = []
        node = seed
        while node not in signs:
            other = partner[1][node]
            assert other not in signs
            signs[node], signs[other] = 1, -1
            chain.extend((node, other))
            node = partner[0][other]
        assert node == seed
        cycles.append(chain)
    return signs, cycles


def native(permutation):
    tri, names, jobs, lows = fixture(permutation, full_target_runs=True)
    red = {names[f"z{r}C"]: r for r in range(1, len(jobs))}
    disks = {j: outer_disk(tri, names, jobs, j) for j in lows}
    cuts = set.union(*(faces for faces, _ in disks.values()))
    mixed, red_end, blue_end, sector = cut_mixed_chart(tri, red, cuts)
    segments = {
        i: (sector((tet, a)), sector((tet, b)))
        for i, (a, b, tet, _) in mixed.items()
        if i not in cuts
    }

    def labels(point):
        return red_end[point[1]], blue_end[point[1]]

    def from_corner(step, row, blue):
        a, b = step
        if labels(a) == (row, blue):
            return a, b
        assert labels(b) == (row, blue)
        return b, a

    def steps(*tags):
        return [segments[i] for i in incident_faces(tri, names, tags) if i in segments]

    # The z_jC tetrahedron at m,w_j,h_j fixes the target-facing normal.
    scars = {}
    for j, (faces, rim) in disks.items():
        normal = disk_orientation(
            [tri.triangle(i) for i in faces], names[rim[0]], names[rim[1]]
        )
        target_normals = {
            normal[i] * em.simplex().orientation() * em.vertices().sign()
            for i in faces
            if set(material(tri.triangle(i)))
            == {names["m"], names[f"h{j}"], names[f"w{j}"]}
            for em in tri.triangle(i).embeddings()
            if em.simplex().vertex(em.face()).index() == names[f"z{j}C"]
        }
        (target_normal,) = target_normals
        for side in (True, False):
            scars[j, side] = set()
        for i in faces & mixed.keys():
            a, b, _, _ = mixed[i]
            assert {red_end[a], red_end[b]}.isdisjoint(lows)
            for em in tri.triangle(i).embeddings():
                on_target = (
                    normal[i] * em.simplex().orientation() * em.vertices().sign()
                    == target_normal
                )
                t = em.simplex().index()
                scars[j, on_target].update((sector((t, a)), sector((t, b))))

    last, m = len(jobs) - 1, names["m"]
    guard_arms = {}
    for j in lows:
        guard = names[q(jobs[j][1] + 2)]
        (first,) = steps("m", f"z{j - 1}C", f"z{j}C")
        p0, p1 = from_corner(first, j - 1, m)
        arm = [p0, p1]
        for tags in [(f"z{j}C", "m", f"h{j}"), (f"z{j}C", f"h{j}", q(jobs[j][1] + 2))]:
            (other,) = (
                v
                for step in steps(*tags)
                if arm[-1] in step
                for v in step
                if v != arm[-1]
            )
            arm.append(other)
        assert labels(arm[-1]) == (j, guard)
        column = []
        for step in segments.values():
            (r, x), (s, y) = map(labels, step)
            if x == y == guard and min(r, s) >= j:
                column.append((min(r, s), from_corner(step, min(r, s), guard)))
        for _, (a, b) in sorted(column):
            assert arm[-1] == a and labels(b)[0] > labels(a)[0]
            arm.append(b)
        assert labels(arm[-1]) == (last, guard)
        guard_arms[j] = arm

    all_scars = set().union(*scars.values())
    used = set()

    def check_arc(path, touches):
        assert len(path) == len(set(path)) and set(path).isdisjoint(used)
        used.update(path)
        assert set(path[1:-1]).isdisjoint(all_scars)
        for point, label in zip((path[0], path[-1]), touches):
            assert [key for key, scar in scars.items() if point in scar] == [label]

    time_pairs = pairs(lows)
    heights = dict(zip(lows, permutation, strict=True))
    height_pairs = pairs(sorted(lows, key=heights.get))
    for j, k in time_pairs:
        high = j + 2
        ends = defaultdict(set)
        for step in steps(f"z{high}C", "m", f"w{high}"):
            a, b = from_corner(step, high, m)
            ends[b].add(a)
        ((w, poles),) = ends.items()
        (left,) = poles & scars[j, False]
        (right,) = poles & scars[k, False]
        check_arc([left, w, right], [(j, False), (k, False)])

    for j, k in height_pairs:
        # The C roots decrease as heights increase.
        left, right = guard_arms[k], guard_arms[j]
        x, y = jobs[k][1] + 2, jobs[j][1] + 2
        assert y == x + 3
        path = left.copy()
        for s in range(x, y):
            (step,) = steps(f"z{last}C", q(s), q(s + 1))
            a, b = from_corner(step, last, names[q(s)])
            assert a == path[-1]
            path.append(b)
        assert path[-1] == right[-1]
        path.extend(reversed(right[:-1]))
        check_arc(path, [(k, True), (j, True)])

    # Each central oriented red edge is missed by the bounding scar rim,
    # the chronological connector, and the numerical steps of the last bar.
    signs, cycles = alternating_signs(time_pairs, height_pairs)
    digits = {}
    for i in lows:
        coordinate = 0
        for j, arm in guard_arms.items():
            crossings = sum(
                (r == i - 1 and s == i) - (r == i and s == i - 1)
                for r, s in pairwise(labels(v)[0] for v in arm)
            )
            assert crossings == (j == i or (j < i and heights[j] < heights[i]))
            coordinate += signs[j] * crossings
        digits[heights[i]] = coordinate
    return tri.size(), len(used), cycles, digits


def decode(digits, n):
    """Recover the labels of positive stations from digits keyed by their heights."""
    high = []
    for r in range(2 * n, n, -1):
        high.insert(1 - digits[2 * r - 1], r)
    low = []
    for r in range(1, n + 1):
        low.insert(len(low) - (1 - digits[2 * r - 1]), r)
    return tuple(high + low)


def check_decoder(n):
    k = 2 * n
    count = 0
    for upper, lower in product(
        permutations(range(n + 1, k + 1)), permutations(range(1, n + 1))
    ):
        pi = upper + lower
        height = [h for a, r in enumerate(pi, 1) for h in (2 * r - 1, 2 * a)]
        signs, circuits = alternating_signs(
            pairs(range(2 * k)), pairs(sorted(range(2 * k), key=height.__getitem__))
        )
        if len(circuits) != 1:
            continue
        assert all(signs[j] == (-1) ** j for j in range(2 * k))
        digits = {
            h: signs[i] + sum(signs[j] for j in range(i) if height[j] < h)
            for i, h in enumerate(height)
        }
        assert decode(digits, n) == pi
        count += 1
    assert count == factorial(n) * factorial(n - 1)
    return count


if __name__ == "__main__":
    print(
        "Single-cycle schedules decoded for n=1..4",
        [check_decoder(n) for n in range(1, 5)],
    )
    heights = list(map(int, sys.argv[1:])) or [2, 4, 1, 3]
    assert len(heights) % 2 == 0
    volume, vertices, circuits, digits = native(heights)
    print("Rows", heights, "tetrahedra", volume, "distinct band vertices", vertices)
    print(
        "Alternating circuits",
        circuits,
        "signed digits by increasing height",
        [digits[h] for h in sorted(digits)],
    )
