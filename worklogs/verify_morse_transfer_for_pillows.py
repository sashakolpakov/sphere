"""Native incidence checks for the proved Morse-compatible pillow rules.

No unrestricted lune-preservation claim is tested.  Every test constructs
the asserted matching, checks every incidence and the full directed Hasse
graph, and compares its critical vector with the original one.
"""
import itertools
import json
from collections import deque

from verify_interleaved_two_hub_reset import R, occurrence_split


def cells(t):
    return [list(t.vertices()), list(t.edges()), list(t.triangles()),
            list(t.tetrahedra())]


def poset(t):
    levels = cells(t)
    down = {}
    for d, level in enumerate(levels):
        for c in level:
            key = (d, c.index())
            if d == 0:
                down[key] = []
            elif d == 1:
                down[key] = [(0, c.vertex(i).index()) for i in range(2)]
            elif d == 2:
                down[key] = [(1, c.edge(i).index()) for i in range(3)]
            else:
                down[key] = [(2, c.triangle(i).index()) for i in range(4)]
    return down


def verify(t, pairs):
    down = poset(t)
    matched = set()
    for low, high in pairs:
        assert high[0] == low[0] + 1 and low in down[high]
        assert low not in matched and high not in matched
        matched.update((low, high))
    paired = set(pairs)
    out = {x: [] for x in down}
    indegree = dict.fromkeys(down, 0)
    for high, lows in down.items():
        for low in lows:
            a, b = (low, high) if (low, high) in paired else (high, low)
            out[a].append(b)
            indegree[b] += 1
    queue = deque(x for x, d in indegree.items() if not d)
    visited = 0
    while queue:
        a = queue.popleft()
        visited += 1
        for b in out[a]:
            indegree[b] -= 1
            if not indegree[b]:
                queue.append(b)
    assert visited == len(down), 'closed gradient path'
    return tuple(sum((d, c.index()) not in matched for c in level)
                 for d, level in enumerate(cells(t)))


def vertex_set(c, d):
    if d == 0:
        return frozenset((c.index(),))
    return frozenset(c.vertex(i).index() for i in range(d+1))


def seed(root):
    t = R.Example3.simplicialSphere()
    by_set = {vertex_set(c, d): (d, c.index())
              for d, level in enumerate(cells(t)) for c in level}
    pairs = []
    for names, low in by_set.items():
        if root not in names and len(names) <= 3:
            pairs.append((low, by_set[names | {root}]))
    assert verify(t, pairs) == (1, 0, 0, 1)
    return t, pairs, by_set


def references(t):
    refs = {}
    for d, level in enumerate(cells(t)):
        for c in level:
            if d == 3:
                refs[(d, c.index())] = (c.index(), tuple(range(4)))
            else:
                e = c.embedding(0)
                corners = ((e.vertex(),) if d == 0
                           else tuple(e.vertices()[i] for i in range(d+1)))
                refs[(d, c.index())] = (e.simplex().index(), corners)
    return refs


def at(t, d, ref):
    tet, corners = ref
    tet = t.tetrahedron(tet)
    if d == 0:
        return (d, tet.vertex(corners[0]).index())
    if d == 1:
        return (d, tet.edge(R.Edge3.faceNumber(*corners)).index())
    if d == 2:
        missing, = set(range(4)) - set(corners)
        return (d, tet.triangle(missing).index())
    return (3, tet.index())


def local(tet, names):
    corners = tuple(i for i in range(4) if tet.vertex(i).index() in names)
    assert len(corners) == len(names)
    return at(tet.triangulation(), len(names)-1, (tet.index(), corners))


def mapped_vertices(t, refs):
    return {i: at(t, 0, r)[1] for (d, i), r in refs.items() if d == 0}


def first_face(t, face):
    emb = t.triangle(face[1]).embedding(0)
    i = emb.simplex().index()
    abc = tuple(emb.vertices()[j] for j in range(3))
    f, = set(range(4)) - set(abc)
    return i, f, abc


def higher_mate(pairs, face):
    return next((high[1] for low, high in pairs if low == face), None)


def adjacent_old(tet, names):
    corner, = {i for i in range(4) if tet.vertex(i).index() not in names}
    return tet.adjacentTetrahedron(corner).index()


def face_trial(root, names, make_critical):
    t, pairs, by_set = seed(root)
    F = by_set[frozenset(names)]
    if make_critical:
        pairs = [pair for pair in pairs if F not in pair]
    before = verify(t, pairs)
    refs, count = references(t), t.size()
    mate = higher_mate(pairs, F)
    i, f, abc = first_face(t, F)
    wref = occurrence_split(t, [], (i, abc[2]),
                            face_frames=[(i, f, abc)])
    vertices = mapped_vertices(t, refs)
    a, b, c = [vertices[x] for x in names]
    w = t.tetrahedron(wref[0]).vertex(wref[1]).index()
    P, Q = t.tetrahedron(count), t.tetrahedron(count+1)
    if mate is not None and adjacent_old(P, {a, b, c}) != mate:
        P, Q = Q, P
    F0, F1 = local(P, {a, b, c}), local(Q, {a, b, c})
    lift = {key: at(t, key[0], r) for key, r in refs.items()}
    lift[F] = F0
    new = [(lift[a0], lift[b0]) for a0, b0 in pairs]
    new.extend([((0, w), local(P, {w, a})),
                (local(P, {w, b}), local(P, {w, a, b})),
                (local(P, {w, c}), local(P, {w, a, c})),
                (local(P, {w, b, c}), (3, P.index())),
                (F1, (3, Q.index()))])
    assert verify(t, new) == before
    assert t.isValid() and t.isSphere()


def lune_trial(root, ends, other, make_other_critical=False):
    t, pairs, by_set = seed(root)
    u, v = ends
    x, y = root, other
    e = by_set[frozenset((u, v))]
    F = by_set[frozenset((u, v, x))]
    G = by_set[frozenset((u, v, y))]
    assert (e, F) in pairs
    if make_other_critical:
        pairs = [pair for pair in pairs if G not in pair]
    before = verify(t, pairs)
    refs, count = references(t), t.size()
    mate = higher_mate(pairs, G)
    edge = t.edge(e[1])
    word = [emb.simplex().vertex(emb.vertices()[2]).index()
            for emb in edge.embeddings()]
    assert t.zeroTwoMove(edge, word.index(x), word.index(y))
    vertices = mapped_vertices(t, refs)
    u, v, x, y = [vertices[z] for z in (u, v, x, y)]
    P, Q = t.tetrahedron(count), t.tetrahedron(count+1)
    if mate is not None and adjacent_old(P, {u, v, y}) != mate:
        P, Q = Q, P
    F0, F1 = local(P, {u, v, x}), local(Q, {u, v, x})
    G0, G1 = local(P, {u, v, y}), local(Q, {u, v, y})
    lift = {key: at(t, key[0], r) for key, r in refs.items()}
    lift[e], lift[F], lift[G] = local(P, {u, v}), F0, G0
    new = [(lift[a0], lift[b0]) for a0, b0 in pairs]
    new.extend([(local(Q, {u, v}), F1),
                (local(P, {x, y}), local(P, {u, x, y})),
                (local(P, {v, x, y}), (3, P.index())),
                (G1, (3, Q.index()))])
    assert verify(t, new) == before
    assert t.isValid() and t.isSphere()


def header_face_trial(root, ends):
    t, pairs, by_set = seed(root)
    a, b, c = *ends, root
    e, F = by_set[frozenset((a, b))], by_set[frozenset((a, b, c))]
    assert (e, F) in pairs
    refs, count = references(t), t.size()
    i, f, abc = first_face(t, F)
    wref = occurrence_split(t, [], (i, abc[2]), face_frames=[(i, f, abc)])
    vertices = mapped_vertices(t, refs)
    a, b, c = [vertices[x] for x in (a, b, c)]
    w = t.tetrahedron(wref[0]).vertex(wref[1]).index()
    P, Q = t.tetrahedron(count), t.tetrahedron(count+1)
    lift = {key: at(t, key[0], r) for key, r in refs.items()}
    new = [(lift[a0], lift[b0]) for a0, b0 in pairs if (a0, b0) != (e, F)]
    new.extend([((0, w), local(P, {w, c})),
                (local(P, {w, a}), local(P, {w, a, c})),
                (local(P, {w, b}), local(P, {w, b, c})),
                (lift[e], local(P, {w, a, b})),
                (local(P, {a, b, c}), (3, P.index())),
                (local(Q, {a, b, c}), (3, Q.index()))])
    assert verify(t, new) == (1, 0, 0, 1)
    assert t.isValid() and t.isSphere()


def directory_seed(A, G, H, M):
    t = R.Example3.simplicialSphere()
    by_set = {vertex_set(c, d): (d, c.index())
              for d, level in enumerate(cells(t)) for c in level}
    Z, = set(range(5)) - {A, G, H, M}
    parent = {A: M, G: M, H: G, Z: M}
    known = {frozenset((v, p)) for v, p in parent.items()}
    pairs = [(by_set[frozenset((v,))], by_set[frozenset((v, p))])
             for v, p in parent.items()]
    used = set()

    def add(edge, triangle):
        assert edge not in known
        sides = {frozenset(z) for z in itertools.combinations(triangle, 2)}
        assert sides - known == {edge} and triangle not in used
        pairs.append((by_set[edge], by_set[triangle]))
        known.add(edge)
        used.add(triangle)

    add(frozenset((A, G)), frozenset((A, G, M)))
    add(frozenset((A, H)), frozenset((A, G, H)))
    triangles = [names for names in by_set if len(names) == 3]
    while len(known) < 10:
        for triangle in triangles:
            missing = {frozenset(z) for z in itertools.combinations(triangle, 2)} - known
            if len(missing) == 1 and triangle not in used:
                add(next(iter(missing)), triangle)
                break
        else:
            raise AssertionError('triangle closure stopped')
    adj = {i: [] for i in range(t.size())}
    for triangle in t.triangles():
        if vertex_set(triangle, 2) not in used:
            a, b = [e.simplex().index() for e in triangle.embeddings()]
            adj[a].append((b, triangle.index()))
            adj[b].append((a, triangle.index()))
    seen, queue = {0}, deque((0,))
    while queue:
        for b, face in adj[queue.popleft()]:
            if b not in seen:
                seen.add(b)
                queue.append(b)
                pairs.append(((2, face), (3, b)))
    assert len(seen) == t.size() and verify(t, pairs) == (1, 0, 0, 1)
    return t, pairs, by_set


def transport_trial(A, G, H, M):
    t, pairs, by_set = directory_seed(A, G, H, M)
    e, d = by_set[frozenset((A, G))], by_set[frozenset((A, H))]
    F, J = by_set[frozenset((A, G, M))], by_set[frozenset((A, G, H))]
    assert (e, F) in pairs and (d, J) in pairs
    refs, count = references(t), t.size()
    edge = t.edge(e[1])
    word = [emb.simplex().vertex(emb.vertices()[2]).index()
            for emb in edge.embeddings()]
    assert t.zeroTwoMove(edge, word.index(M), word.index(H))
    vertices = mapped_vertices(t, refs)
    A, G, H, M = [vertices[z] for z in (A, G, H, M)]
    P, Q = t.tetrahedron(count), t.tetrahedron(count+1)
    lift = {key: at(t, key[0], r) for key, r in refs.items()}
    new = [(lift[a0], lift[b0]) for a0, b0 in pairs
           if (a0, b0) not in ((e, F), (d, J))]
    new.extend([(local(P, {A, G}), local(P, {A, G, M})),
                (local(Q, {A, G}), local(Q, {A, G, M})),
                (lift[d], local(P, {A, H, M})),
                (local(P, {H, M}), local(P, {G, H, M})),
                (local(P, {A, G, H}), (3, P.index())),
                (local(Q, {A, G, H}), (3, Q.index()))])
    assert verify(t, new) == (1, 0, 0, 1)
    assert t.isValid() and t.isSphere()


if __name__ == '__main__':
    face_count = lune_count = header_count = transport_count = 0
    for root in range(5):
        for names in itertools.combinations(range(5), 3):
            for critical in (False, True):
                face_trial(root, names, critical)
                face_count += 1
        for ends in itertools.combinations(set(range(5)) - {root}, 2):
            header_face_trial(root, ends)
            header_count += 1
            for other in set(range(5)) - {root, *ends}:
                for critical in (False, True):
                    lune_trial(root, ends, other, critical)
                    lune_count += 1
    for roles in itertools.permutations(range(5), 4):
        transport_trial(*roles)
        transport_count += 1
    print(json.dumps(dict(single_face_cases=face_count,
                          matched_lune_cases=lune_count,
                          new_header_face_cases=header_count,
                          directory_header_transport_cases=transport_count,
                          every_incidence_checked=True,
                          full_hasse_dag_checked=True,
                          unchanged_critical_vectors=True,
                          native_sphere_checks=True,
                          unrestricted_lunes_tested=False), indent=2))
