"""Check the two-cactus transfer on native Regina flags, including nontrivial groups."""

from collections import deque
from itertools import permutations

from regina import engine as regina

FLAGS = tuple(permutations(range(4)))


def flag_rotations(tri):
    number = {f: i for i, f in enumerate(FLAGS)}
    opposite = {}
    for t in range(tri.size()):
        tetrahedron = tri.tetrahedron(t)
        for j, f in enumerate(FLAGS):
            u = 24 * t + j
            for colour in range(4):
                if colour < 3:
                    g = list(f)
                    g[colour], g[colour + 1] = g[colour + 1], g[colour]
                    v = 24 * t + number[tuple(g)]
                else:
                    gluing = tetrahedron.adjacentGluing(f[3])
                    t_next = tetrahedron.adjacentTetrahedron(f[3]).index()
                    v = 24 * t_next + number[tuple(gluing[i] for i in f)]
                opposite[4 * u + colour] = 4 * v + colour
    parity = {0: 0}
    queue = deque(parity)
    while queue:
        u = queue.popleft()
        for colour in range(4):
            v = opposite[4 * u + colour] // 4
            if v not in parity:
                parity[v] = 1 - parity[u]
                queue.append(v)
            assert parity[v] != parity[u]
    rotations = {
        u: [4 * u + i for i in ((0, 3, 2, 1) if sign else range(4))]
        for u, sign in parity.items()
    }
    assert len(rotations) == 24 * tri.size()
    return rotations, opposite


def squares(n, opposite, colours):
    owner, result = {}, []
    for start in range(n):
        if start in owner:
            continue
        v, edges, corners = start, [], []
        for c in colours * 2:
            assert v not in owner
            owner[v] = len(result)
            corners.append(v)
            h = 4 * v + c
            edges.append(min(h, opposite[h]))
            v = opposite[h] // 4
        assert v == start
        result.append((corners, edges))
    return result, owner


def rainbow(donors, target, opposite, omit):
    """Augment a different-colour forest to a spanning tree."""
    choices = {
        h: (colour, target[h // 4], target[opposite[h] // 4])
        for colour, (_, edges) in enumerate(donors) if colour != omit
        for h in edges
    }
    n = len(donors)
    selected = set()
    while len(selected) < n - 1:
        adjacency = [[] for _ in range(n)]
        used = set()
        for h in selected:
            colour, u, v = choices[h]
            assert colour not in used
            used.add(colour)
            adjacency[u].append((v, h))
            adjacency[v].append((u, h))
        parent = {h: None for h, (colour, _, _) in choices.items() if colour not in used}
        queue = deque(parent)
        while queue:
            h = queue.popleft()
            colour, u, v = choices[h]
            if h in selected:
                following = [j for j in choices if choices[j][0] == colour and j not in selected]
            else:
                tree = {u: None}
                todo = [u]
                for p in todo:
                    for q, step in adjacency[p]:
                        if q not in tree:
                            todo.append(q)
                            tree[q] = p, step
                if v not in tree:
                    path = {h}
                    while parent[h] is not None:
                        h = parent[h]
                        path.add(h)
                    selected ^= path
                    break
                following = []
                while v != u:
                    v, step = tree[v]
                    following.append(step)
            for j in following:
                if j not in parent:
                    parent[j] = h
                    queue.append(j)
        else:
            raise AssertionError("No independent representative")
    assert len({choices[h][0] for h in selected}) == n - 1
    return selected


def face_walks(rotations, opposite):
    successor = {}
    for darts in rotations.values():
        for i, dart in enumerate(darts):
            successor[opposite[dart]] = darts[(i + 1) % len(darts)]
    words, seen = [], set()
    for start in successor:
        if start in seen:
            continue
        word = []
        dart = start
        while dart not in seen:
            seen.add(dart)
            word.append(dart)
            dart = successor[dart]
        assert dart == start
        words.append(word)
    return words


def canonical_word(word):
    i = word.index(min(word))
    return tuple(word[i:] + word[:i])


def contract(rotations, opposite, forest):
    owner = {dart: v for v, row in rotations.items() for dart in row}
    records = {v: {v} for v in rotations}
    for h in sorted(forest):
        g = opposite[h]
        u, v = owner[h], owner[g]
        assert u != v
        left, right = rotations[u], rotations.pop(v)
        i, j = left.index(h), right.index(g)
        row = left[i + 1 :] + left[:i] + right[j + 1 :] + right[:j]
        rotations[u] = row
        owner.update(dict.fromkeys(row, u))
        records[u].update(records.pop(v))
    return {x: v for v, sites in records.items() for x in sites}


def check(tri, roots):
    rotations, opposite = flag_rotations(tri)
    n = len(rotations)
    red, red_ids = squares(n, opposite, (0, 2))
    blue, blue_ids = squares(n, opposite, (1, 3))
    r = len(red)
    assert r == len(blue) == 6 * tri.size()
    dr = rainbow(red, blue_ids, opposite, roots[0] % r)
    db = rainbow(blue, red_ids, opposite, roots[1] % r)
    remove = dr | db
    old = face_walks(rotations, opposite)
    assert all(len({h % 4 for h in row}) == 2 for row in old)
    projected = [[h for h in row if min(h, opposite[h]) not in remove] for row in old]
    old_to_new = contract(rotations, opposite, remove)
    for bank in (red, blue):
        polygon_sizes = [len({old_to_new[x] for x in sites}) for sites, _ in bank]
        assert sorted(polygon_sizes) == [3] * (r - 1) + [4]
    assert len(rotations) == 2 * r + 2
    walks = face_walks(rotations, opposite)
    assert sorted(map(canonical_word, walks)) == sorted(map(canonical_word, projected))
    for parity in (0, 1):
        bank = {v: [h for h in row if h % 2 == parity] for v, row in rotations.items()}
        assert all(bank.values())
        assert len(face_walks(bank, opposite)) == r + 1
    owner = {dart: v for v, row in rotations.items() for dart in row}
    names = {v: i for i, v in enumerate(rotations)}  # Root vertex is zero.
    group = regina.GroupPresentation(len(names) - 1)
    for face in walks:
        word = regina.GroupExpression()
        for h in face:
            if h % 2:
                for letter, exponent in ((names[owner[h]], 1), (names[owner[opposite[h]]], -1)):
                    if letter:
                        word.addTermLast(letter - 1, exponent)
        group.addRelation(word)
    group.simplify()
    assert group.abelianisation() == tri.homology()
    return group


def main():
    for label, tri in (
        ("one-tetrahedron sphere", regina.Example3.threeSphere()),
        ("two-tetrahedron sphere", regina.Example3.sphere()),
        ("lens space", regina.Example3.lens(5, 2)),
        ("three-torus", regina.Example3.threeTorus()),
        ("Poincare sphere", regina.Example3.poincare()),
    ):
        for roots in ((0, 0), (2, 3), (7, 1)):
            group = check(tri, roots)
            if tri.isSphere():
                assert group.countGenerators() == 0
            if label == "Poincare sphere":
                native = tri.group()
                assert len(group.enumerateCovers(5)) == len(native.enumerateCovers(5)) > 0
        print(label, tri.size(), group.abelianisation(), group.countGenerators())


if __name__ == "__main__":
    main()
