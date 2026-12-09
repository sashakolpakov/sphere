"""Verify terminal diamond slit pairings, station classes and vertex-link Euler characteristics.

Run with Python 3.10+ and Regina 7.4 (e.g. python3 verify_terminal_slit_links.py
--depth 3 --stations 9 --seed 17). Use --bypass-rate 1 for bypasses only.
"""

import argparse
import random
from collections import Counter, defaultdict
from functools import lru_cache
from itertools import combinations, pairwise

import regina


N, S = ("n",), ("s",)


def edge(a, b):
    return tuple(sorted((a, b)))


def project(vertex, period):
    if vertex in (N, S):
        return vertex
    return (vertex[0], vertex[1] % period, *vertex[2:])


class Chart:
    def __init__(self, period, stations):
        self.faces = {}
        self.incident = defaultdict(list)
        self.vertices = set()
        for i in range(period):
            row = [N, *(("u", i, j) for j in range(1, stations + 1)), S]
            for j, (a, b) in enumerate(pairwise(row)):
                for side in (0, 1):
                    key = (i, j, side)
                    face = (("h", (i + side) % period), a, b)
                    self.faces[key] = face
                    self.vertices.update(face)
                    for x, y in combinations(face, 2):
                        self.incident[edge(x, y)].append(key)
        assert all(len(faces) == 2 for faces in self.incident.values())


chart = lru_cache(maxsize=None)(Chart)


def project_face(face, period):
    return face[0] % period, face[1], face[2]


def split_sheets(q, k, choices):
    """Components of the face dual after deleting both lifts of the slit edges."""
    path = [N, ("h", 0)]
    for i, station in enumerate(choices):
        path.extend((("u", i, station), ("h", i + 1)))
    path.append(S)
    cut = {edge(a, b) for a, b in pairwise(path)}
    lifted = chart(2 * q, k)
    adjacent = defaultdict(list)
    for (a, b), (f, g) in lifted.incident.items():
        if edge(project(a, q), project(b, q)) not in cut:
            adjacent[f].append(g)
            adjacent[g].append(f)
    owner = {}
    components = 0
    for first in lifted.faces:
        if first in owner:
            continue
        owner[first] = components
        pending = [first]
        while pending:
            current = pending.pop()
            for other in adjacent[current]:
                if other not in owner:
                    owner[other] = components
                    pending.append(other)
        components += 1
    assert components == 2
    for side in range(2):
        reduced = [project_face(f, q) for f in owner if owner[f] == side]
        assert len(reduced) == len(set(reduced)) == len(chart(q, k).faces)
    return owner


def history(p0, k, depth, rng, bypass_rate, synchronized=False, prescribed=None):
    """Return face owners and predicted marks, independently of any 3D face pairing."""
    if prescribed is not None:
        if not synchronized or set(prescribed) != set(range(1, 2**depth)):
            raise ValueError("give synchronized choices for every heap node numbered 1 through 2^depth-1")
    def build(height, first_leaf):
        if height == 0:
            return dict.fromkeys(chart(p0, k).faces, first_leaf), set(), Counter()
        half = 2 ** (height - 1)
        q = p0 * half
        children = [build(height - 1, first_leaf + side * half) for side in range(2)]
        occupied = {v for _, pairs, _ in children for pair in pairs for v in pair}
        choices = []
        stats = children[0][2] + children[1][2]
        width = p0 if synchronized else 1
        node_id = 2 ** (depth - height) + first_leaf // (2**height)
        if prescribed is not None and len(prescribed[node_id]) != half:
            raise ValueError(f"node {node_id} needs {half} station choices")
        for first in range(0, q - 1, width):
            group = range(first, min(first + width, q - 1))
            fresh = [j for j in range(depth + 1, k + 1)
                     if all(("u", i, j) not in occupied for i in group)]
            if prescribed is not None:
                j = prescribed[node_id][first // width]
                if not 1 <= j <= k or any(("u", i, j) in occupied for i in group):
                    raise ValueError(f"node {node_id}, group {first // width}: station {j} is unavailable")
                stats["prescribed"] += len(group)
            elif not fresh or rng.random() < bypass_rate:
                j = height
                stats["bypass"] += len(group)
            else:
                j = rng.choice(fresh)
                stats["ordinary"] += len(group)
            assert all(("u", i, j) not in occupied for i in group)
            choices.extend([j] * len(group))
        owner = split_sheets(q, k, choices)
        lifted = chart(2 * q, k)
        faces = {f: children[side][0][project_face(f, q)] for f, side in owner.items()}
        preimages = defaultdict(set)
        for f, side in owner.items():
            for vertex in lifted.faces[f]:
                if vertex[0] == "u":
                    preimages[side, project(vertex, q)].add(vertex)
        marked = {edge(("u", i, j), ("u", i + q, j)) for i, j in enumerate(choices)}
        for side, (_, old_pairs, _) in enumerate(children):
            for a, b in old_pairs:
                above_a, above_b = preimages[side, a], preimages[side, b]
                assert len(above_a) == len(above_b) == 1
                marked.add(edge(next(iter(above_a)), next(iter(above_b))))
        assert len(marked) == sum(stats.values())
        return faces, marked, stats

    return build(depth, 0)


class Classes:
    def __init__(self):
        self.parent = {}

    def find(self, x):
        root = self.parent.setdefault(x, x)
        while self.parent[root] != root:
            root = self.parent[root]
        while x != root:
            parent = self.parent[x]
            self.parent[x] = root
            x = parent
        return root

    def merge(self, x, y):
        self.parent[self.find(x)] = self.find(y)


def build_pairing(p0, k, depth, owners):
    top = chart(p0 * 2**depth, k)
    seed = chart(p0, k)
    tri = regina.Triangulation3()
    layers = [top] + [seed] * 2**depth
    blocks = []
    for surf in layers:
        tets = {f: tri.newTetrahedron() for f in surf.faces}
        for endpoints, (a, b) in surf.incident.items():
            fa, fb = surf.faces[a], surf.faces[b]
            omit_a = next(i for i, x in enumerate(fa) if x not in endpoints)
            omit_b = next(i for i, x in enumerate(fb) if x not in endpoints)
            perm = [omit_b if i == omit_a else fb.index(x) for i, x in enumerate(fa)]
            tets[a].join(omit_a, tets[b], regina.Perm4(*perm, 3))
        blocks.append(tets)
    for f, leaf in owners.items():
        g = project_face(f, p0)
        perm = [seed.faces[g].index(project(x, p0)) for x in top.faces[f]]
        blocks[0][f].join(3, blocks[leaf + 1][g], regina.Perm4(*perm, 3))
    actual = {}
    for layer, (surf, tets) in enumerate(zip(layers, blocks)):
        for f, vertices in surf.faces.items():
            for i, v in enumerate((*vertices, ("apex",))):
                idx = tets[f].vertex(i).index()
                assert actual.setdefault((layer, v), idx) == idx
    return tri, actual


def predicted_links(p0, k, depth, owners):
    """Compute chi from cone disks, equator intervals, and alternating edge cycles."""
    sheets = 2**depth
    top, seed = chart(p0 * sheets, k), chart(p0, k)
    inverse = {(leaf, project_face(f, p0)): f for f, leaf in owners.items()}
    assert len(inverse) == len(owners) == len(seed.faces) * sheets
    classes = Classes()
    for f, leaf in owners.items():
        for v in top.faces[f]:
            classes.merge((0, v), (leaf + 1, project(v, p0)))
    disks = Counter(classes.find(x) for x in classes.parent)
    intervals = Counter(classes.find((0, v)) for f in owners for v in top.faces[f])
    germs = Counter()
    by_base = defaultdict(set)
    for ab in top.incident:
        by_base[edge(*(project(v, p0) for v in ab))].add(ab)
    for base_edge, lifts in by_base.items():
        f0, f1 = seed.incident[base_edge]
        transition = {}
        for ab in lifts:
            # Cross the first face into its seed cone, follow the same seed
            # edge to the other face, then return to its unique upper lift.
            f = next(t for t in top.incident[ab] if project_face(t, p0) == f0)
            g = inverse[owners[f], f1]
            transition[ab] = edge(*(v for v in top.faces[g] if project(v, p0) in base_edge))
        assert set(transition.values()) == lifts
        unseen = lifts.copy()
        while unseen:
            first = ab = next(iter(unseen))
            for v in first:
                germs[classes.find((0, v))] += 1
            while ab in unseen:
                unseen.remove(ab)
                ab = transition[ab]
            assert ab == first
    return classes, {c: disks[c] - intervals[c] + germs[c] for c in disks}


def verify(p0, k, depth, seed_number, bypass_rate):
    owners, expected, stats = history(p0, k, depth, random.Random(seed_number), bypass_rate)
    tri, actual = build_pairing(p0, k, depth, owners)
    classes, euler = predicted_links(p0, k, depth, owners)
    assert tri.size() == 4 * p0 * 2**depth * (k + 1)
    assert tri.isOrientable() and tri.isConnected() and not tri.hasBoundaryTriangles()
    assert all(e.isValid() for e in tri.edges())
    regina_ids = {}
    top_stations = defaultdict(list)
    kind = {}
    for (layer, v), idx in actual.items():
        assert kind.setdefault(idx, v[0]) == v[0]
        if v[0] != "apex":
            cls = classes.find((layer, v))
            assert regina_ids.setdefault(cls, idx) == idx
        if layer == 0 and v[0] == "u":
            top_stations[idx].append(v)
    assert len(regina_ids) == len(set(regina_ids.values()))
    assert len(set(actual.values())) == tri.countVertices()
    assert sum(t == "apex" for t in kind.values()) == 2**depth + 1
    decoded = {tuple(sorted(register)) for register in top_stations.values() if len(register) > 1}
    assert all(len(pair) == 2 for pair in decoded) and decoded == expected
    by_index = {idx: euler[cls] for cls, idx in regina_ids.items()}
    hub_genera = Counter()
    for v in tri.vertices():
        idx = v.index()
        link = v.buildLink()
        assert link.isValid() and link.isClosed() and link.isConnected() and link.isOrientable()
        chi = link.eulerChar()
        assert chi == by_index.get(idx, 2)
        if kind[idx] == "h":
            hub_genera[(2 - chi) // 2] += 1
        else:
            assert chi == 2, (kind[idx], chi)
    sheets = 2**depth
    expected_genus = 1 - sheets + depth * sheets // 2
    assert hub_genera == Counter({expected_genus: p0}), hub_genera
    if depth == 1:
        assert tri.isValid() and tri.isSphere()
    print(f"depth={depth} seed={seed_number} tetrahedra={tri.size()} "
          f"ordinary={stats['ordinary']} bypass={stats['bypass']} "
          f"decoded_pairs={len(decoded)} hub_genera={dict(sorted(hub_genera.items()))}"
          + (" Regina=S3" if depth == 1 else ""))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--period", type=int, default=3)
    parser.add_argument("--stations", type=int, default=9)
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--seed", type=int, default=17)
    parser.add_argument("--bypass-rate", type=float, default=0.25)
    args = parser.parse_args()
    if args.period < 3 or not 1 <= args.depth <= args.stations or not 0 <= args.bypass_rate <= 1:
        parser.error("use period >= 3, 1 <= depth <= stations, and 0 <= bypass-rate <= 1")
    verify(args.period, args.stations, args.depth, args.seed, args.bypass_rate)
