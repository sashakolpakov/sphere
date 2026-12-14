"""Check an adjacent-reference surface, its directional intersections and its clipped junctions."""

from collections import defaultdict

from verify_directional_linking_of_shaved_ear_receipts import (
    check_birth_disk,
    edge_walk,
    receipt_path,
)
from verify_linking_of_terminal_ear_centres import dual_push_off
from verify_shaved_epoch_disks import (
    archive,
    check_receipts,
    guard_materials,
    q,
    reset,
    shave,
    true_edges,
    vertices,
)


def input_chart():
    source_sites = [0, 3, 5, 4, 1, 2]
    target_sites = [6, 10, 9, 11, 7, 8]
    jobs = [(3 * a, 3 * b) for a, b in zip(source_sites, target_sites)]
    sites = 2 * len(jobs)
    guards = [q(3 * i + d) for i in range(sites) for d in (0, 2)]
    tri, names, _ = reset.ears.chart(sites)
    roles = {key: {v} for key, v in names.items()}
    records = []
    for i, (a, b) in enumerate(jobs):
        hub = f"archived{i - 1}" if i else "H"
        tri, names, record = reset.write(tri, roles, a, b, hub, i)
        reset.normalise(tri, roles, names, record, hub, i)
        check_birth_disk(tri, roles, i, a)
        shave(tri, roles, guards, record)
        records.append(record)
        archive(tri, roles, guards, records, i)
    check_receipts(tri, roles, sites, records)
    return tri, roles, records, guards


def boundary(tri, faces):
    chain = 0
    for index in faces:
        face = tri.triangle(index)
        for i in range(3):
            chain ^= 1 << face.edge(i).index()
    return chain


def run():
    tri, roles, records, guard_names = input_chart()
    faces = defaultdict(list)
    for f in tri.triangles():
        faces[frozenset(vertices(f, 2))].append(f.index())

    def one_face(a, b, c):
        f, = faces[frozenset((a, b, c))]
        return f

    ordered = guard_materials(tri, roles, guard_names)
    belt = dict(zip(guard_names, ordered))
    poles = [reset.one(roles, f"archived{i}") for i in range(len(records))]
    k, v = (reset.one(roles, name) for name in ("k", "v"))
    paths = [receipt_path(tri, roles, i, row[0], poles[i]) for i, row in enumerate(records)]
    start, end = 0, 4
    chain = set()
    protected = set(ordered)
    blocked_junctions = 0

    for bank in (0, 1):
        end_guards = []
        for j in (start, end):
            root = records[j][bank]
            g = belt[q(root + 2)]
            end_guards.append(g)
            candidates = []
            for p, w in ((paths[j][0], paths[j][1]), (paths[j][-1], paths[j][-2])):
                for a in faces[frozenset((k, p, g))]:
                    for b in faces[frozenset((poles[j], p, g))]:
                        cap = [a, b, one_face(poles[j], p, w)]
                        if boundary(tri, cap) == edge_walk(tri, [k, p, w, poles[j], g])[0]:
                            candidates.append(cap)
            cap, = candidates
            chain.symmetric_difference_update(cap)

        g, h = end_guards
        for i in range(start, end):
            chain.symmetric_difference_update([one_face(poles[i], poles[i + 1], g)])
        for i in range(start + 1, end, 2):
            axle, = true_edges(tri, poles[i], g)
            ring = [em.simplex().vertex(em.vertices()[2]).index() for em in axle.embeddings()]
            assert ring.count(poles[i - 1]) == ring.count(poles[i + 1]) == 1
            at = ring.index(poles[i - 1])
            ring = ring[at:] + ring[:at]
            stop = ring.index(poles[i + 1])
            assert protected.intersection(ring[1:stop]) and protected.intersection(ring[stop + 1:])
            blocked_junctions += 1

        left, right = ordered.index(g), ordered.index(h)
        assert right == left + 2
        for x, y in zip(ordered[left:right], ordered[left + 1:right + 1]):
            pairs = []
            for a in faces[frozenset((k, x, y))]:
                for b in faces[frozenset((poles[end], x, y))]:
                    edges = [{tri.triangle(f).edge(i).index() for i in range(3)} for f in (a, b)]
                    if len(edges[0] & edges[1]) == 1:
                        pairs.append((a, b))
            pair, = pairs
            chain.symmetric_difference_update(pair)

    assert boundary(tri, chain) == (
        edge_walk(tri, [k, *paths[start]])[0] ^ edge_walk(tri, [k, *paths[end]])[0]
    )
    hits = {}
    for i, path in enumerate(paths):
        if i not in (start, end):
            flags = edge_walk(tri, [v, *path])[1]
            hits[i] = len(dual_push_off(tri, flags) & chain) % 2
            assert hits[i] == (start < i < end)
    assert len(chain) == 28 and blocked_junctions == 4
    print(f"{len(chain)} true faces, correct two-loop boundary, intersections {hits}.")
    print(f"Both edge-link routes meet red guard directions at {blocked_junctions} clipped junctions.")


if __name__ == "__main__":
    run()
