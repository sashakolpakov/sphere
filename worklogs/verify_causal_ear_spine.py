"""Check the chronological edges made by shortening the preceding source arm."""

from argparse import ArgumentParser
from collections import Counter
from functools import partial
from itertools import product

from verify_mirrored_ear_unlink import material, q
from verify_on_demand_numerical_clock import red_rank
from verify_printed_rose_exterior_disks import independent_orders, template_disk
from verify_split_guard_ear_sequence import (
    R,
    carry,
    chart,
    choose_row,
    circular_equal,
    fill,
    local_move,
    prepare_ear,
    rail,
    routes_with_pole,
    sides,
    switch_ears,
    true_edges,
)


def spaced_orders(width, seed, near_targets):
    _, standard = independent_orders(width, seed)
    jobs = []
    for i, (source, target) in enumerate(standard):
        # Two unused triples separate adjacent blocks. The second guard of
        # the first spacer is not an immediate neighbour of any source guard.
        x = source + 6 * (source // (3 * width))
        y = target + 6 * (target // (3 * width))
        if near_targets:
            y = 3 * (2 * width + 4 + (i ^ 1))
        jobs.append((x, y))
    return 4 * width + 6, q(3 * width + 2), jobs


def inner_guard(jobs, row):
    return q(jobs[row][0] + 2 * (row % 2))


def shorten(word, pivot, guard):
    first, last = word.index(pivot), word.index(guard)
    assert first < last
    return word[: first + 1] + word[last:]


def post(tri, names, centre, pivot, guard):
    corners, spokes = rail(tri, names, "t", "k")
    live = {}
    for tag in (pivot, guard):
        (live[tag],) = {s for x, s in zip(corners, spokes) if x == names[tag]}
    for edge in true_edges(tri, names["t"], names[centre]):
        indices = {tag: [] for tag in live}
        for j, em in enumerate(edge.embeddings()):
            tet, perm = em.simplex(), em.vertices()
            tip = perm[0] if tet.vertex(perm[0]).index() == names["t"] else perm[1]
            direction = tet.edge(tip, perm[2]).index()
            for tag, choices in indices.items():
                if tet.vertex(perm[2]).index() == names[tag] and direction == live[tag]:
                    choices.append(j)
        for left, right in product(indices[pivot], indices[guard]):
            out = R.Triangulation3(tri)
            if out.move02(out.edge(edge.index()), left, right):
                new = carry(tri, out, names)
                (receipt,) = true_edges(out, new[pivot], new[guard])
                assert receipt.degree() == 2
                return out, new
    raise ValueError("No common numerical sheet at both posting corners")


def exchange(tri, names, older, newer, pivot, guard):
    (edge,) = true_edges(tri, names[pivot], names[guard])
    cell = [em.simplex().vertex(em.vertices()[2]).index() for em in edge.embeddings()]
    assert Counter(cell) == Counter(names[t] for t in ("t", older, "t", newer))
    for axis in range(2):
        out = R.Triangulation3(tri)
        new = local_move(out, names, partial(out.move44, out.edge(edge.index()), axis))
        if new is None:
            continue
        rungs = true_edges(out, new[older], new[newer])
        if not rungs:
            continue
        (rung,) = rungs
        rot = [
            em.simplex().vertex(em.vertices()[2]).index() for em in rung.embeddings()
        ]
        assert circular_equal(rot, [new["t"], new[pivot], new["t"], new[guard]])
        return out, new
    raise ValueError("No 4–4 exchange to the two cap centres")


def construct(width, seed, near_targets=False, *, sites_pivots_jobs=None):
    if sites_pivots_jobs is None:
        sites, pivot, jobs = spaced_orders(width, seed, near_targets)
        pivots = [pivot] * len(jobs)
    else:
        sites, pivots, jobs = sites_pivots_jobs
        pivot = pivots
    tri, names, _ = chart(sites)
    used, inserts, history = set(), {}, []
    numerical = [q(i) for i in range(3 * sites)]
    for row, (x, y) in enumerate(jobs):
        start = tri.size()
        for root in (x, y):
            names = prepare_ear(tri, names, tuple(q(root + j) for j in range(3)))
        tri, names = switch_ears(tri, names, q(x + 1), q(y + 1))
        front = next(routes_with_pole(tri, names, "m", ("middle", q(x + 1))))
        names, _ = fill(tri, names, front, direct=False)
        names[f"h{row}"] = names["middle"]
        rewrite = None
        if row >= 2:
            rewrite = partial(
                shorten, pivot=pivots[row - 1], guard=inner_guard(jobs, row - 1)
            )
        tri, names, inserts, source, printed, length = choose_row(
            tri, names, jobs, row, used, inserts, False, rewrite_word=rewrite
        )
        if row >= 2:
            tri, names = exchange(
                tri,
                names,
                f"time{row - 1}",
                f"time{row}",
                pivots[row - 1],
                inner_guard(jobs, row - 1),
            )
        posting = 1 <= row < len(jobs) - 1
        if posting:
            tri, names = post(
                tri, names, f"time{row}", pivots[row], inner_guard(jobs, row)
            )
        numerical.insert(numerical.index(source) + (source == q(x)), printed)
        assert circular_equal(
            rail(tri, names, "v", "u")[0], [names[k] for k in numerical]
        )
        assert tri.size() == start + 24 + 2 * length + 2 * posting
        assert tri.isValid() and tri.isClosed() and tri.homology().rank() == 0
        used.update((x + 1, y + 1))
        history.append((x, y, source, printed))
    return tri, names, history, pivot


def verify(tri, names, history, pivot):
    m = len(history)
    red = {names["t"], *(names[f"time{i}"] for i in range(m))}
    assert red_rank(tri, red) == m
    all_red = {f.index() for f in tri.triangles() if set(material(f)) <= red}
    assert len(all_red) == 2 * (m - 2)
    assert all(
        len({f.vertex(i).index() for i in range(4)} & red) < 4 for f in tri.tetrahedra()
    )
    disks, boundaries, occupied = [], [], set()
    for i in range(m):
        fs, points = template_disk(tri, names, history, i, red, allow_spare_spokes=True)
        assert len(fs) == (10 if i == m - 1 else 12)
        assert not (points & occupied) - {("v", names["m"])}
        occupied.update(points)
        disks.append({f.index() for f in fs})
        uses = Counter(f.edge(j).index() for f in fs for j in range(3))
        boundaries.append(sum(1 << e for e, k in uses.items() if k == 1))
    # These boundaries represent independent classes in the full red complex.
    from verify_linking_of_crossed_ear_hubs import reduce_boundary

    basis = {}
    for f in sorted(all_red):
        tri_face = tri.triangle(f)
        chain = 0
        for j in range(3):
            chain ^= 1 << tri_face.edge(j).index()
        chain = reduce_boundary(chain, basis)
        if chain:
            basis[chain.bit_length() - 1] = chain
    for d in boundaries:
        new = reduce_boundary(d, basis)
        assert new
        basis[new.bit_length() - 1] = new
    marked = all_red | set.union(*disks)
    jobs = [(x, y) for x, y, _, _ in history]
    for i in range(2, m - 1):
        z = names[f"time{i}"]
        chambers = sides(tri, z, marked)

        def at(tag, vertex=z, sectors=chambers):
            (edge,) = true_edges(tri, vertex, names[tag])
            return sectors[edge.index()]

        now, old = at(inner_guard(jobs, i)), at(inner_guard(jobs, i - 1))
        assert len(now) == len(old) == 1 and now.isdisjoint(old)
        assert at(pivot) == now
        assert at(f"time{i + 1}") == now
        assert at(f"time{i - 1}") == old | now
    return [len(row) for row in disks]


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=3)
    parser.add_argument("--seed", type=int, default=3)
    parser.add_argument("--near-targets", action="store_true")
    parser.add_argument("--recognise", action="store_true")
    args = parser.parse_args()
    t, labels, rows, a = construct(args.width, args.seed, args.near_targets)
    counts = verify(t, labels, rows, a)
    if args.recognise:
        assert t.isSphere()
    print(
        f"{len(rows)} writes, {len(rows) - 2} degree-four chronological edges, "
        f"red rank {len(rows)}, {t.size()} tetrahedra; clipped faces {counts}"
    )
