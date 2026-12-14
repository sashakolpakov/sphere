"""Check the monochromatic cells and the disjoint numerical ear disks."""

import argparse
from itertools import pairwise

from verify_mirrored_ear_unlink import (
    confirm_disk,
    ear_disk,
    face_index,
    fixture,
    material,
    q,
    true_edges,
)


def check(permutation, long_source):
    tri, names, jobs, _ = fixture(permutation, full_target_runs=True)
    p = len(jobs) // 2
    if long_source:
        n = 12 * p
        old = names.copy()
        names.update({q(i): old[q(n - 1 - i)] for i in range(n)})
        jobs = [(n - 3 - target, n - 3 - source) for source, target in jobs]
    bank = 0 if long_source else 1
    start = 0 if long_source else 6 * p
    interval = [names[q(i)] for i in range(start, start + 6 * p)]
    red = set(interval)
    assert len(red) == 6 * p
    roots = sorted(job[bank] for job in jobs)
    assert roots == list(range(start, start + 6 * p, 3))
    if long_source:
        lows = [jobs[4 + 4 * k][0] for k in range(len(permutation))]
        assert lows == [3 * (p - 1 + value) for value in permutation]
        assert all(abs(a[1] - b[1]) <= 9 for a, b in pairwise(jobs))
    expected = set()
    pairs = list(pairwise(interval))
    pairs.extend((names[q(i)], names[q(i + 2)]) for i in roots)
    for x, y in pairs:
        (edge,) = true_edges(tri, x, y)
        expected.add(edge.index())
    observed = {
        e.index()
        for e in tri.edges()
        if all(e.vertex(k).index() in red for k in (0, 1))
    }
    assert expected == observed
    assert all(set(material(f)) - red for f in tri.triangles())

    one = face_index(tri)
    previous = set()
    maxima = [0] * 4
    for r, job in enumerate(jobs):
        root = job[bank]
        faces = ear_disk(one, names, r, root)
        rim = {names[q(root + k)] for k in range(3)}
        confirm_disk(tri, faces, rim)
        support = {v for f in faces for v in material(f)}
        blue = [names[tag] for tag in (f"h{r}", f"d0_{r}", f"d1_{r}", f"rear_{r}")]
        assert support == rim | set(blue)
        assert support.isdisjoint(previous)
        previous.update(support)
        degrees = [tri.vertex(v).degree() for v in blue]
        maxima = list(map(max, zip(maxima, degrees)))
        assert all(d <= limit for d, limit in zip(degrees, (28, 6, 6, 8)))
        short_root = job[1 - bank]
        for g in (short_root, short_root + 2):
            assert names[q(g)] not in red
            assert len(true_edges(tri, names[q(g)], blue[0])) == 1

    blue_counts = [tri.countVertices() - len(red)]
    for dimension, faces in enumerate(
        (tri.edges(), tri.triangles(), tri.tetrahedra()), 1
    ):
        blue_counts.append(
            sum(
                all(f.vertex(i).index() not in red for i in range(dimension + 1))
                for f in faces
            )
        )
    print(
        f"rows={len(jobs)} red_vertices={len(red)} red_edges={len(expected)} "
        f"blue_f_vector={blue_counts} blue_support_max_degrees={maxima}"
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("permutation", type=int, nargs="*", default=[2, 3, 1])
    parser.add_argument("--long-source", action="store_true")
    args = parser.parse_args()
    check(args.permutation, args.long_source)
