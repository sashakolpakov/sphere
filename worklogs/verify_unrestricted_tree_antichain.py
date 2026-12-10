"""Regina check of overlapping, unequal-size records with nonterminal bystanders."""

from collections import defaultdict, deque
import json

from verify_disjoint_material_chord_balls import link_graph
from verify_interleaved_two_hub_reset import R, occurrence_split, point
from verify_material_chord_reset import cycle_join, v_link_table
from verify_unrooted_partition_receipts import candidates, cyclic_partition, frames_for_tree


def directions(t, graph, u):
    return {d: next(t.edge(d).vertex(j).index() for j in (0, 1)
                    if t.edge(d).vertex(j).index() != point(t, *u)) for d in graph}


def trial():
    m = 10
    t = cycle_join(m//2)
    original_u, v_ref = (0, 0), (m, 1)
    reference = v_link_table(t, v_ref, 4*m)
    refs = [(j, 2) for j in range(m)]
    groups = [(0, 3, 5), (1, 3), (0, 2, 4), (2, 5, 7)]
    costs = []
    universal = None
    for j, group in enumerate(groups):
        u = (original_u, universal, (0, 1), original_u)[j]
        sites = [point(t, *ref) for ref in refs]
        graph, table = link_graph(t, u)
        names = directions(t, graph, u)
        root = next(d for d in graph if names[d] == sites[group[0]])
        parent = {root: None}
        queue = deque([root])
        while queue:
            v = queue.popleft()
            for w in graph[v]:
                if w not in parent and names[w] != point(t, *v_ref):
                    parent[w] = v
                    queue.append(w)
        tree = defaultdict(set)
        # Deliberately hit one extra site, forcing a second slit every time.
        for site in (range(m) if j == 0 else (*group, 9)):
            v = next(d for d in parent if names[d] == sites[site])
            while parent[v] is not None:
                w = parent[v]
                tree[v].add(w)
                tree[w].add(v)
                v = w
        first = frames_for_tree(tree, root, table)
        auxiliary = occurrence_split(t, [], u, face_frames=first)
        if j == 0:
            universal = auxiliary
        graph, table = link_graph(t, u)
        names = directions(t, graph, u)
        root, = [d for d in graph if names[d] == point(t, *auxiliary)]
        star = defaultdict(set)
        sites = [point(t, *ref) for ref in refs]
        for site in group:
            leaf = next(d for d in graph[root] if names[d] == sites[site])
            star[root].add(leaf)
            star[leaf].add(root)
        exact = frames_for_tree(star, root, table)
        occurrence_split(t, [], u, face_frames=exact)
        costs.append(2*(len(first)+len(exact)))
    assert t.size() == 4*m + sum(costs) and t.isSphere()
    assert v_link_table(t, v_ref, 4*m) == reference
    anonymous = R.Triangulation3.fromIsoSig(t.isoSig())
    assert cyclic_partition(groups, m) in candidates(anonymous, m, minimal=True)
    assert all(len({cell.vertex(j).index() for j in range(4)}) == 4
               for cell in anonymous.tetrahedra())
    ordinary = R.Triangulation3(anonymous)
    ordinary.subdivide()
    assert ordinary.size() == 24*t.size()
    for dimension, cells in ((1, ordinary.edges()), (2, ordinary.triangles()),
                             (3, ordinary.tetrahedra())):
        seen = set()
        for cell in cells:
            vertices = frozenset(cell.vertex(j).index() for j in range(dimension+1))
            assert len(vertices) == dimension+1 and vertices not in seen
            seen.add(vertices)
    return dict(tetrahedra=t.size(), costs=costs, exact_unmarked_antichain=True,
                different_working_poles=3, indexing_link_preserved=True,
                ordinary_simplicial_tetrahedra=ordinary.size())


if __name__ == '__main__':
    print(json.dumps(trial(), indent=2))
