"""Finite local certificates for the width-nine partners of the arch link."""

from collections import defaultdict
from itertools import combinations

from face_pairing_census import link_perms
from verify_branched_base import lift
from verify_vertex_merge import insert_arch


def rotated(dart, step):
    component, kind, sheet, vertex, end = dart
    others = [i for i in range(4) if i != vertex]
    index = others.index(end)
    return component, kind, sheet, vertex, others[(index + (-step if vertex % 2 else step)) % 3]


# Relative sheets, base corner, oriented other end, in positive cusp order.
X = (("A", 0, 0, 2), ("B", 0, 0, 2), ("C", 1, 3, 0),
     ("C", 1, 2, 0), ("B", 0, 1, 2), ("A", 0, 0, 3),
     ("A", -1, 1, 3), ("B", -1, 3, 2), ("A", -1, 1, 2))
Y = (("A", 0, 2, 0), ("A", -1, 2, 1), ("B", -1, 2, 3),
     ("A", -1, 3, 1), ("A", 0, 3, 0), ("B", 0, 2, 1),
     ("C", 1, 0, 2), ("C", 1, 0, 3), ("B", 0, 2, 0))

# The four symbols are 1,5,9 and G. Width d+14 is merged into 9.
WEIGHTS = dict(A=(5, 9, 9, 9, 9, 9), B=("G", 9, 5, 9, 5, 9),
               C=(1, 9, 9, 5, 5, "G"))
EDGES = list(combinations(range(4), 2))


def coarse_weight(dart):
    return WEIGHTS[dart[1]][EDGES.index(tuple(sorted(dart[-2:])))]


def induced_pairs(partial, triangle, turn):
    """Embed each connected part in an oriented tetrahedron; output forced pairs."""
    children = defaultdict(list)
    for x, y in partial.items():
        children[triangle(x)].append((x, y))
    inferred = []
    done = set()
    for root in children:
        if root in done:
            continue
        x = children[root][0][0]
        # Images are directed edges in a model oriented tetrahedron.
        label = {x: (0, 1), turn(x, 1): (0, 2), turn(x, -1): (0, 3)}
        used = {0: root}
        stack = [root]
        while stack:
            corner = stack.pop()
            done.add(corner)
            for x, y in children[corner]:
                i, j = label[x]
                next_end = label[turn(x, 1)][1]
                prev_end = label[turn(x, -1)][1]
                new = {y: (j, i), turn(y, 1): (j, prev_end), turn(y, -1): (j, next_end)}
                other = triangle(y)
                if j in used or other in used.values():
                    if used.get(j) != other or any(label.get(u) != value for u, value in new.items()):
                        return None
                else:
                    used[j] = other
                    label.update(new)
                    stack.append(other)
        opposite = {value: u for u, value in label.items()}
        for u, (i, j) in label.items():
            if (j, i) in opposite:
                inferred.append((u, opposite[j, i]))
    return inferred


def generic_offsets(target):
    source = [(0, *x) for x in X]
    dest = [(1, *x) for x in target]
    survivors = []
    for offset in range(9):
        partial = {}
        for i, x in enumerate(source):
            y = dest[(offset-i) % 9]
            partial[x], partial[y] = y, x
        pairs = induced_pairs(partial, lambda x: x[:-1], rotated)
        if pairs is not None and all(coarse_weight(u) == coarse_weight(v) for u, v in pairs):
            survivors.append(offset)
    return survivors


def inverse(p):
    result = list(p)
    for i, v in enumerate(p):
        result[v] = i
    return result


def collision_offsets():
    """At d=14 test the H end based at A_0,1->2 against the two G ends."""
    d = 14
    x = tuple((i+1) % d for i in range(d))
    pairing = insert_arch(lift(x, x)[0], 0, 0, 1, 2)
    b, t = link_perms(pairing)
    bi = inverse(b)
    p = [bi[y] for y in t]
    dart = [(tet, v, f) for tet in range(3*d+1) for v in range(4)
            for f in range(4) if f != v]
    # A physical dart (tet,v,face) points from v to the face-number of b^-1(dart).
    based = {(tet, v, dart[bi[z]][2]): z for z, (tet, v, f) in enumerate(dart)}
    orbit, by_dart = [], {}
    for z in range(len(p)):
        if z in by_dart:
            continue
        row = []
        cursor = z
        while cursor not in by_dart:
            by_dart[cursor] = len(orbit)
            row.append(cursor)
            cursor = p[cursor]
        orbit.append(row)

    def local_check(a, z):
        source = orbit[by_dart[a]]
        target = orbit[by_dart[z]]
        n = len(source)
        i, j = source.index(a), target.index(z)
        partial = {}
        for k in range(n):
            u, v = source[(i+k) % n], target[(j-k) % n]
            partial[u], partial[v] = v, u
        forced = induced_pairs(partial, lambda w: w//3,
                               lambda w, step: b[w] if step == 1 else bi[w])
        if forced is None:
            return False
        return all(by_dart[u] != by_dart[v] and
                   len(orbit[by_dart[u]]) == len(orbit[by_dart[v]]) and
                   partial.get(u, v) == v and partial.get(v, u) == u
                   for u, v in forced)

    a = based[0, 1, 2]
    others = [based[0, 2, 1], based[1, 0, 1], based[1, 1, 0]]
    assert len({by_dart[w] for w in [a, *others]}) == 4
    assert all(len(orbit[by_dart[w]]) == 28 for w in [a, *others])
    return [sum(local_check(a, z) for z in orbit[by_dart[w]]) for w in others]


if __name__ == '__main__':
    for target, expected in ((X, []), (Y, [0])):
        result = generic_offsets(target)
        assert result == expected
        print("U-U" if target == X else "U-V", result)
    collision = collision_offsets()
    assert collision == [1, 0, 0]
    print("d=14, admissible offsets for H-to-H, H-to-G+, H-to-G-", collision)
