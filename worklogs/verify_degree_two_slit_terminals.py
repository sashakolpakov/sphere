"""Decode matched terminals after slits with bystander sites and guarded spokes."""

from collections import deque
import json

from verify_disjoint_material_chord_balls import link_graph
from verify_interleaved_two_hub_reset import R, occurrence_split, point
from verify_material_chord_reset import cycle_join
from verify_unrooted_partition_receipts import candidates, cyclic_partition


def trial():
    m = 12
    t = cycle_join(m//2)
    u = (0, 0)
    refs = [(j, 2) for j in range(m)]
    pairs = [(0, 3), (4, 5), (1, 8), (2, 9), (6, 10), (7, 11)]
    receipts = []
    lengths = []
    for step, (a, b) in enumerate(pairs):
        graph, table = link_graph(t, u)
        u_id = point(t, *u)
        names = {d: next(t.edge(d).vertex(j).index() for j in (0, 1)
                         if t.edge(d).vertex(j).index() != u_id) for d in graph}
        sites = [point(t, *ref) for ref in refs]
        blocked = {frozenset((point(t, *w),sites[x]))
                   for w, old_pair in receipts for x in old_pair}
        if step == 0:
            # Two named sites are internal bystanders.
            path = [next(d for d in graph if names[d] == sites[j]) for j in range(4)]
        else:
            previous = {d: None for d in graph if names[d] == sites[a]}
            queue = deque(previous)
            while queue:
                v = queue.popleft()
                if names[v] == sites[b]:
                    break
                for q in graph[v]:
                    if q not in previous and frozenset((names[q], names[v])) not in blocked:
                        previous[q] = v
                        queue.append(q)
            assert names[v] == sites[b]
            path = []
            while v is not None:
                path.append(v)
                v = previous[v]
            path.reverse()
        frames = []
        for j, (d, e) in enumerate(zip(path, path[1:])):
            i, f, c, coords, _ = table[frozenset((d, e))]
            if j % 2:
                d, e = e, d
            frames.append((i, f, (coords[d], coords[e], c)))
        w = occurrence_split(t, [], u, face_frames=frames)
        receipts.append((w, (a, b)))
        lengths.append(len(frames))
    assert lengths[:2] == [3, 1] and t.size() == 4*m+2*sum(lengths)
    assert t.isSphere()
    anonymous = R.Triangulation3.fromIsoSig(t.isoSig())
    assert cyclic_partition(pairs, m) in candidates(anonymous, m, terminal_degree=True)
    return dict(tetrahedra=t.size(), lengths=lengths, bystanders_in_first_write=2,
                decoded_after_forgetting_all_labels=True)


if __name__ == '__main__':
    print(json.dumps(trial(), indent=2))
