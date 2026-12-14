"""Compare actual ambient linking of shaved receipts with chronological slot crossings."""

from argparse import ArgumentParser
from collections import Counter

from verify_linking_of_terminal_ear_centres import linking_reduction
from verify_shaved_epoch_disks import (
    archive,
    check_receipts,
    q,
    reset,
    shave,
    true_edges,
    vertices,
)


def receipt_path(tri, roles, epoch, source, time):
    tips = sorted(roles[q(source + 1)])
    assert len(tips) == 2
    cones = roles[f"receipt{epoch}"]
    ends = []
    for tip in tips:
        cone, = (v for v in cones if true_edges(tri, tip, v))
        ends.append((tip, cone))
    assert ends[0][1] != ends[1][1]
    return [*ends[0], time, *reversed(ends[1])]


def edge_walk(tri, word):
    flags = []
    chain = 0
    for a, b in zip(word, word[1:] + word[:1]):
        edge, = true_edges(tri, a, b)
        em = edge.embedding(0)
        tet, perm = em.simplex(), em.vertices()
        first, second = perm[0], perm[1]
        if tet.vertex(first).index() != a:
            first, second = second, first
        assert tet.vertex(second).index() == b
        flags.append((tet.index(), first, second))
        chain ^= 1 << edge.index()
    return chain, flags


def check_birth_disk(tri, roles, epoch, source):
    t, k = (reset.one(roles, tag) for tag in ("t", "k"))
    path = receipt_path(tri, roles, epoch, source, t)
    a, w, _, z, b = path
    assert len({k, *path}) == 6
    faces = []
    for corners in ({t, k, a}, {t, k, b}, {t, a, w}, {t, b, z}):
        face, = (f for f in tri.triangles() if set(vertices(f, 2)) == corners)
        faces.append(face)
    counts = Counter(f.edge(j).index() for f in faces for j in range(3))
    assert sorted(counts.values()) == [1] * 6 + [2] * 3
    expected, _ = edge_walk(tri, [k, *path])
    assert sum(1 << e for e, count in counts.items() if count == 1) == expected


def alternating(left, right):
    a, b = sorted(left)
    c, d = right
    return (a < c < b) != (a < d < b)


def run(width, seed, recognise):
    sites, jobs = reset.independent_orders(width, seed)
    guards = [q(3 * site + d) for site in range(sites) for d in (0, 2)]
    tri, names, _ = reset.ears.chart(sites)
    roles = {k: {v} for k, v in names.items()}
    records = []
    for j, (source, target) in enumerate(jobs):
        hub = f"archived{j - 1}" if j else "H"
        tri, names, record = reset.write(tri, roles, source, target, hub, j)
        reset.normalise(tri, roles, names, record, hub, j)
        check_birth_disk(tri, roles, j, source)
        shave(tri, roles, guards, record)
        records.append(record)
        archive(tri, roles, guards, records, j)
    check_receipts(tri, roles, sites, records)
    if recognise:
        assert tri.isSphere()
    k, v = (reset.one(roles, tag) for tag in ("k", "v"))
    paths = [
        receipt_path(tri, roles, j, source, reset.one(roles, f"archived{j}"))
        for j, (source, _) in enumerate(jobs)
    ]
    assert sum(map(len, paths)) == len({vertex for path in paths for vertex in path})
    assert all(not {k, v}.intersection(path) for path in paths)
    reduce = linking_reduction(tri, [edge_walk(tri, [k, *path])[1] for path in paths])
    print("rows use v, columns use k, entries in F2")
    for i, path in enumerate(paths):
        rest, hits = reduce(edge_walk(tri, [v, *path])[0])
        assert rest == 0
        row = []
        for j, job in enumerate(jobs):
            if i == j:
                row.append(".")
                continue
            value = (hits >> j) & 1
            assert value == (i > j and alternating(jobs[i], job))
            row.append(str(value))
        print(" ".join(row))
    print(f"Checked {len(jobs)} birth disks and {len(jobs) * (len(jobs) - 1)} ordered pairs.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=3)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    run(args.width, args.seed, args.recognise)
