"""Encode a closed face table by a single permutation and reconstruct it."""

from itertools import permutations

from verify_primitive_cyclic_branch_seed import cyclic_lift, native_triangulation, regina


TRIANGLE_MAPS = list(permutations(range(3)))
PARENT, CHILD, INITIAL, TERMINAL = range(4)


def slots(parent):
    start = 0 if parent is None else (parent + 1) % 4
    return [(start + i) % 4 for i in range(4)]


def face_pairs(mates):
    return [(a, mates[a]) for a in sorted(mates) if a < mates[a]]


def contour(roles, children):
    ends = []
    stack = [(0, iter(slots(None)))]
    while stack:
        i, it = stack[-1]
        c = next(it, None)
        if c is None:
            stack.pop()
        elif roles[i][c] == CHILD:
            j = children[i, c]
            stack.append((j, iter(slots(roles[j].index(PARENT)))))
        elif roles[i][c] != PARENT:
            ends.append((i, c))
    return ends


def encode(mesh):
    n = mesh.size()
    mesh = regina.Triangulation3.fromIsoSig(mesh.isoSig())
    order, name, parents, children = [0], {0: 0}, {0: None}, {}
    stack = [(0, iter(slots(None)))]
    while stack:
        u, it = stack[-1]
        c = next(it, None)
        if c is None:
            stack.pop()
            continue
        tet = mesh.tetrahedron(u)
        w = tet.adjacentTetrahedron(c).index()
        if w in name:
            continue
        parents[w] = tet.adjacentFacet(c)
        children[u, c] = w
        name[w] = len(order)
        order.append(w)
        stack.append((w, iter(slots(parents[w]))))
    assert len(order) == n
    roles = [[None] * 4 for _ in order]
    mates, maps = {}, {}
    for i, u in enumerate(order):
        tet = mesh.tetrahedron(u)
        for c in range(4):
            w, f = tet.adjacentTetrahedron(c).index(), tet.adjacentFacet(c)
            mates[i, c] = (name[w], f)
            source = [v for v in range(4) if v != c]
            target = [v for v in range(4) if v != f]
            maps[i, c] = tuple(target.index(tet.adjacentGluing(c)[v]) for v in source)
            if c == parents[u]:
                roles[i][c] = PARENT
            elif (u, c) in children:
                roles[i][c] = CHILD
    tree_children = {(name[u], c): name[w] for (u, c), w in children.items()}
    initials, terminals, seen = [], [], set()
    for end in contour(roles, tree_children):
        i, c = end
        if mates[end] in seen:
            roles[i][c] = TERMINAL
            terminals.append(end)
        else:
            roles[i][c] = INITIAL
            initials.append(end)
        seen.add(end)
    terminal_rank = {s: i for i, s in enumerate(terminals)}
    result = [terminal_rank[mates[s]] for s in initials]
    assert len(result) == n + 1
    fields = [(role, 2) for row in roles for role in row]
    fields.extend((TRIANGLE_MAPS.index(maps[s]), 3) for s, _ in face_pairs(mates))
    for value, width in fields:
        for j in range(width):
            b = (value >> j) & 1
            a = len(result)
            result.extend((a + b, a + 1 - b))
    assert len(result) == 29 * n + 1
    return result


def decode(code):
    n, rem = divmod(len(code) - 1, 29)
    assert n > 0 and rem == 0 and sorted(code[:n + 1]) == list(range(n + 1))
    bits = []
    for k in range(n + 1, len(code), 2):
        b = code[k] - k
        assert b in (0, 1) and code[k + 1] == k + 1 - b
        bits.append(b)
    roles = [[bits[8*i + 2*c] + 2*bits[8*i + 2*c + 1] for c in range(4)] for i in range(n)]
    mates, children = {}, {}

    def pair(a, b):
        assert a != b and a not in mates and b not in mates
        mates[a], mates[b] = b, a

    stack, next_node = [(0, iter(slots(None)))], 1
    while stack:
        i, it = stack[-1]
        c = next(it, None)
        if c is None:
            stack.pop()
        elif roles[i][c] == CHILD:
            j = next_node
            next_node += 1
            f = roles[j].index(PARENT)
            pair((i, c), (j, f))
            children[i, c] = j
            stack.append((j, iter(slots(f))))
    assert next_node == n
    tour = contour(roles, children)
    initials = [s for s in tour if roles[s[0]][s[1]] == INITIAL]
    ends = [s for s in tour if roles[s[0]][s[1]] == TERMINAL]
    for s, j in zip(initials, code[:n + 1], strict=True):
        pair(s, ends[j])
    mesh = regina.Triangulation3()
    tets = [mesh.newTetrahedron() for _ in range(n)]
    for k, ((i, c), (j, f)) in enumerate(face_pairs(mates)):
        offset = 8*n + 3*k
        idx = sum(bits[offset + w] << w for w in range(3))
        small = TRIANGLE_MAPS[idx]
        source = [v for v in range(4) if v != c]
        target = [v for v in range(4) if v != f]
        chart = [f] * 4
        for pos, v in enumerate(source):
            chart[v] = target[small[pos]]
        tets[i].join(c, tets[j], regina.Perm4(*chart))
    return mesh


if __name__ == '__main__':
    meshes = [regina.Example3.threeSphere(), regina.Example3.simplicialSphere()]
    meshes.extend(native_triangulation(cyclic_lift(d)) for d in (1, 2, 3))
    for mesh in meshes:
        code = encode(mesh)
        other = decode(code)
        assert other.isoSig() == mesh.isoSig() and encode(other) == code
        print(f'{mesh.size()} tetrahedra: {len(code)} entries, exact face-table isomorphism signature recovered')
