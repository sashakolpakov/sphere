"""Recover both independent source orders from the rear-pole chart."""

import argparse

from verify_mirrored_ear_unlink import q, true_edges
from verify_mirrored_clock_disks import sides
from verify_mirrored_ear_unlink import ear_disk, face_index
from verify_source_ear_disk_shores import build_jobs


def rear_reading(first, second):
    p = len(first)
    assert p and sorted(first) == sorted(second) == list(range(p))
    jobs = []
    for i, (a, b) in enumerate(zip(first, second)):
        target = 6 * (2 * p - 1 - i)
        jobs.extend(((3 * a, target), (3 * (p + b), target + 3)))
    tri, names, _ = build_jobs(p, jobs)
    pole = names["t"]
    axis, = true_edges(tri, pole, names["k"])
    rim = [
        emb.simplex().vertex(emb.vertices()[2]).index()
        for emb in axis.embeddings()
    ]
    expected = [names[q(i)] for i in range(12 * p)]
    assert any(
        (cycle * 2)[start : start + len(rim)] == expected
        for cycle in (rim, rim[::-1])
        for start in range(len(rim))
        if cycle[start] == expected[0]
    )
    midpoints = {names[f"h{i}"] for i in range(len(jobs))}
    visits = {}
    for pos in range(0, len(rim), 3):
        guard = expected[pos]
        guard_ray, = true_edges(tri, pole, guard)
        corners = set()
        for emb in guard_ray.embeddings():
            tet, perm = emb.simplex(), emb.vertices()
            t_corner = perm[0] if tet.vertex(perm[0]).index() == pole else perm[1]
            for k in (perm[2], perm[3]):
                ident = tet.vertex(k).index()
                if ident in midpoints:
                    corners.add((ident, tet.edge(t_corner, k).index()))
        (visits[pos],) = corners
    one = face_index(tri)
    for i, (source, target) in enumerate(jobs):
        source_midpoint, source_ray = visits[source]
        target_midpoint, target_ray = visits[target]
        assert source_midpoint == target_midpoint == names[f"h{i}"]
        assert source_ray != target_ray
        faces = {f.index() for f in ear_disk(one, names, i, source)}
        shore = sides(tri, source_midpoint, faces)
        assert len(shore[source_ray]) == len(shore[target_ray]) == 1
        assert shore[source_ray].isdisjoint(shore[target_ray])
    source_by_midpoint = {visits[pos][0]: pos // 3 for pos in range(0, 6 * p, 3)}
    decoded = [
        source_by_midpoint[visits[pos][0]]
        for i in range(p)
        for pos in (6 * (2 * p - 1 - i), 6 * (2 * p - 1 - i) + 3)
    ]
    assert decoded[::2] == first and [x - p for x in decoded[1::2]] == second
    print(f"width={p} pole_degree={tri.vertex(pole).degree()} decoded={decoded}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--first", type=int, nargs="+", default=[2, 0, 3, 1])
    parser.add_argument("--second", type=int, nargs="+", default=[1, 3, 0, 2])
    args = parser.parse_args()
    rear_reading(args.first, args.second)
