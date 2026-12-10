"""Build successive bare slits and recover the partition after forgetting cell labels."""

from collections import defaultdict, deque
import json

from verify_disjoint_material_chord_balls import link_graph
from verify_interleaved_two_hub_reset import R, occurrence_split, point
from verify_material_chord_reset import cycle_join


def frames_for_tree(tree, root, table):
    frames = []
    queue = deque([(root, None, 0)])
    while queue:
        v, previous, depth = queue.popleft()
        for w in sorted(tree[v] - {previous}):
            i, f, c, coords, _ = table[frozenset((v, w))]
            a, b = (v, w) if depth % 2 == 0 else (w, v)
            frames.append((i, f, (coords[a], coords[b], c)))
            queue.append((w, v, depth + 1))
    return frames


def select_frames(t, u, site_refs, block, preferred):
    graph, table = link_graph(t, u)
    site_ids = [point(t, *ref) for ref in site_refs]
    names = {}
    u_name = point(t, *u)
    for v in graph:
        e = t.edge(v)
        ends = [e.vertex(i).index() for i in (0, 1)]
        ends.remove(u_name)
        names[v], = ends
    helpers = {v for v in graph if names[v] not in site_ids}
    preferred_name = point(t, *preferred)
    for root in sorted(helpers, key=lambda x: (names[x] != preferred_name, x)):
        parent = {root: None}
        queue = deque([root])
        terminals = {}
        wanted = {site_ids[i] for i in block}
        while queue:
            v = queue.popleft()
            for w in graph[v]:
                if w in helpers and w not in parent:
                    parent[w] = v
                    queue.append(w)
                elif names[w] in wanted and names[w] not in terminals:
                    terminals[names[w]] = w
                    parent[w] = v
        if terminals.keys() != wanted:
            continue
        tree = defaultdict(set)
        for leaf in terminals.values():
            d = leaf
            while parent[d] is not None:
                p = parent[d]
                tree[p].add(d)
                tree[d].add(p)
                d = p
        while root in tree and len(tree[root]) == 1:
            peer, = tree.pop(root)
            tree[peer].remove(root)
            root = peer
        return frames_for_tree(tree, root, table), any(names[v] == preferred_name for v in tree)
    raise AssertionError("no helper tree for the prescribed block")


def cyclic_partition(blocks, m):
    return min(tuple(sorted(tuple(sorted((start + sign*x) % m for x in group))
                            for group in blocks))
               for start in range(m) for sign in (-1, 1))


def candidates(t, m, terminal_degree=False, minimal=False):
    adj = defaultdict(set)
    links = defaultdict(lambda: defaultdict(set))
    for tet in t.tetrahedra():
        corners = [tet.vertex(i).index() for i in range(4)]
        for j, v in enumerate(corners):
            other = corners[:j] + corners[j+1:]
            adj[v].update(other)
            for i, a in enumerate(other):
                links[v][a].update(other[:i] + other[i+1:])
    for v, link in links.items():
        if len(link) != m + 2:
            continue
        poles = {w for w, neighbors in link.items() if len(neighbors) == m}
        if len(poles) != 2:
            continue
        rim = set(link) - poles
        if any(len(link[w] & rim) != 2 for w in rim):
            continue
        order = []
        w = min(rim)
        while w not in order:
            order.append(w)
            options = (link[w] & rim) - set(order)
            if not options:
                break
            w = min(options)
        if len(order) != m or order[0] not in link[order[-1]]:
            continue
        outside = set(adj) - adj[v] - {v}
        if terminal_degree:
            groups = defaultdict(set)
            for edge in t.edges():
                if edge.degree() != 2:
                    continue
                p, q = (edge.vertex(j).index() for j in (0, 1))
                for source, receipt in ((p, q), (q, p)):
                    if source in rim and receipt in outside:
                        groups[receipt].add(order.index(source))
            for u in outside:
                chosen = [groups[q] for q in outside - {u}]
                if all(len(pair) == 2 for pair in chosen):
                    yield cyclic_partition(chosen, m)
        else:
            groups = {frozenset(adj[q] & rim) for q in outside} - {frozenset()}
            if minimal:
                groups = {s for s in groups if not any(other < s for other in groups)}
            yield cyclic_partition([[order.index(s) for s in group] for group in groups
                                    if minimal or len(group) < m], m)


def run(m, groups):
    t = cycle_join(m//2)
    u, preferred = (0, 0), (0, 1)
    refs = [(j, 2) for j in range(m)]
    assert len({point(t, *r) for r in refs}) == m
    sizes = []
    uses = []
    for group in groups:
        frames, uses_preferred = select_frames(t, u, refs, group, preferred)
        preferred = occurrence_split(t, [], u, face_frames=frames)
        sizes.append(len(frames))
        uses.append(uses_preferred)
    assert t.size() == 4*m + 2*sum(sizes) and t.isSphere()
    anonymous = R.Triangulation3.fromIsoSig(t.isoSig())
    assert cyclic_partition(groups, m) in candidates(anonymous, m)
    return dict(sites=m, tree_edges=sizes, tetrahedra=t.size(),
                previous_receipt_used=uses[1:], decoded_from_isoSig=True)


if __name__ == '__main__':
    fixtures = [(10, [(0, 3, 7), (2, 5, 8), (1, 4, 6, 9)]),
                (12, [(0, 3, 7), (1, 4, 8), (2, 5, 10), (6, 9, 11)])]
    outcomes = [run(m, groups) for m, groups in fixtures]
    assert all(any(r['previous_receipt_used']) for r in outcomes)
    print(json.dumps(outcomes, indent=2))
