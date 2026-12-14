"""Check the alternating short arms and the resulting pocket chain on true disk shores."""

from argparse import ArgumentParser
from collections import defaultdict
from itertools import pairwise
from random import Random

from verify_mirrored_ear_unlink import material, q
from verify_printed_rose_exterior_disks import template_disk
from verify_scar_forest_windows import Components, cut_interface
from verify_split_guard_ear_sequence import construct


def schedule(sources, targets):
    p = len(sources)
    assert sorted(sources) == sorted(targets) == list(range(p)) and p >= 2
    source_ends, target_ends = [], []
    for i, (a, b) in enumerate(zip(sources, targets)):
        rising_target = b > targets[i - 1]
        rising_source = sources[(i + 1) % p] > a
        source_ends.append((2 * a + int(not rising_target), 2 * a + int(rising_target)))
        base = 2 * p + 2 * b
        target_ends.append((base + int(not rising_source), base + int(rising_source)))
    jobs = []
    for i, (first, second) in enumerate(source_ends):
        jobs.extend(((3 * first, 3 * target_ends[i - 1][1]), (3 * second, 3 * target_ends[i][0])))
    assert all((x - a) * (y - b) > 0 for (a, b), (x, y) in pairwise(jobs))
    return jobs


def read_static(jobs, width):
    """Recover the cyclic block order from the unlabelled set of numerical matches."""
    source_to_target = dict(jobs)
    target_to_source = {b: a for a, b in jobs}
    at_source = jobs[0][0]
    sources, targets = [], []
    for _ in range(width):
        sources.append(at_source // 6)
        other_source = 3 * (at_source // 3 ^ 1)
        at_target = source_to_target[other_source]
        targets.append(at_target // 6 - width)
        other_target = 3 * (at_target // 3 ^ 1)
        at_source = target_to_source[other_target]
    assert at_source == jobs[0][0]
    return sources, targets


def arm(tri, names, jobs, row, labels, segments, red, source):
    a, b = jobs[row - 1]
    x, y = jobs[row]
    guard = (x if x > a else x + 2) if source else (y if y > b else y + 2)
    center, midpoint = names[f"time{row}"], names[f"h{row}"]
    wanted = {center, midpoint, names[q(guard)]}
    starts, adjacency = [], defaultdict(list)
    for face_id, (u, v) in segments.items():
        corners = set(material(tri.triangle(face_id)))
        if corners & red != {center} or u == v:
            continue
        adjacency[u].append((v, face_id))
        adjacency[v].append((u, face_id))
        if corners == wanted:
            starts.append((u, v, face_id))
    (u, v, face_id), = starts
    if labels.get(u) != row:
        u, v = v, u
    assert labels[u] == row
    start, faces = u, [face_id]
    while v not in labels:
        (w, following), = ((w, fid) for w, fid in adjacency[v] if fid != faces[-1])
        assert following not in faces
        faces.append(following)
        v = w
    assert labels[v] == row - 1
    return start, v, faces


def check(width, seed):
    rng = Random(seed)
    sources, targets = list(range(width)), list(range(width))
    rng.shuffle(sources)
    rng.shuffle(targets)
    jobs = schedule(sources, targets)
    assert read_static(jobs, width) == (sources, targets)
    tri, names, history = construct(None, split=False, sites_jobs=(4 * width, jobs))
    m = len(history)
    red = {names["t"], *(names[f"time{i}"] for i in range(m))}
    disks, points = [], set()
    for i in range(m):
        disk, sites = template_disk(tri, names, history, i, red)
        assert points & sites <= {("v", names["m"])}
        disks.append(disk)
        points.update(sites)
    _, labels, segments = cut_interface(tri, red, disks, with_segments=True)
    used, lengths = set(), []
    caps = {}
    for j in range(1, m):
        arms = [arm(tri, names, jobs, j, labels, segments, red, source) for source in (True, False)]
        assert {p for p, _, _ in arms} == {s for s in labels if labels[s] == j}
        assert {p for _, p, _ in arms} == {s for s in labels if labels[s] == j - 1}
        caps[j] = arms
        u, v, faces = arms[int(j % 2 == 0)]
        assert used.isdisjoint((u, v)) and len(faces) <= 4
        used.update((u, v))
        lengths.append(len(faces))
    for j in range(1, m - 1):
        assert all(caps[j][side][0] == caps[j + 1][side][1] for side in (0, 1))

    # The outer ball and the two-scar pockets, joined on the restored old disks.
    owner = dict.fromkeys(labels, 0)
    for j in range(1, m):
        u, v, _ = caps[j][int(j % 2 == 0)]
        owner[u] = owner[v] = j
    old_handles = [tuple(owner[s] for s in labels if labels[s] == j) for j in range(m)]
    assert all(set(edge) == {j, (j + 1) % m} for j, edge in enumerate(old_handles))
    for root in range(m):
        tree = Components()
        assert all(tree.join(*edge) for j, edge in enumerate(old_handles) if j != root)
        assert len({tree.root(j) for j in range(m)}) == 1
    print(f"{m} rows, {tri.size()} raw sphere tetrahedra, short arms {lengths}, {m}-edge pocket cycle")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=4)
    parser.add_argument("--seed", type=int, default=3)
    args = parser.parse_args()
    if args.width < 2:
        parser.error("width must be at least two")
    check(args.width, args.seed)
