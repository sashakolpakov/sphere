"""Check the quadrangle moves, their port permutations, and the native group."""
from collections import Counter
from itertools import permutations
from math import factorial, prod

from regina import engine as regina
from verify_incidence_path_splices import cycles
from verify_mixed_face_port_maps import compose, inverse, orbit
from verify_triangle_cactus_transfer import (
    contract,
    face_walks,
    flag_rotations,
    rainbow,
    squares,
)


def cactus_charts(tri):
    rotations, opposite = flag_rotations(tri)
    red, red_owner = squares(len(rotations), opposite, (0, 2))
    blue, blue_owner = squares(len(rotations), opposite, (1, 3))
    forest = rainbow(red, blue_owner, opposite, 0) | rainbow(blue, red_owner, opposite, 0)
    contract(rotations, opposite, forest)
    colours = {h: h % 2 for row in rotations.values() for h in row}
    return rotations, {h: opposite[h] for h in colours}, colours


def positive_corners(face, colours, opposite):
    return [opposite[h] for h, k in zip(face, face[1:] + face[:1])
            if colours[h] == 0 and colours[k] == 1]


def quadrangulate(rotations, opposite, colours):
    owners = {h: v for v, row in rotations.items() for h in row}
    original = {v: row.copy() for v, row in rotations.items()}
    old_faces = face_walks(rotations, opposite)
    old_ports = sum(len(positive_corners(row, colours, opposite)) for row in old_faces)
    splits = pads = 0
    while True:
        for face in face_walks(rotations, opposite):
            corners = positive_corners(face, colours, opposite)
            if len(corners) not in (0, 2):
                break
        else:
            break
        h = max(opposite) + 1
        if len(corners) == 1:
            pads += 1
            insertions = [(corners[0], [h, h+2, h+1, h+3])]
        else:
            splits += 1
            z = max(rotations) + 1
            rotations[z] = [h+1, h+3]
            owners.update({h+1: z, h+3: z})
            insertions = [(corners[0], [h]), (corners[1], [h+2])]
        for corner, darts in insertions:
            v = owners[corner]
            idx = rotations[v].index(corner) + 1
            rotations[v][idx:idx] = darts
            owners.update(dict.fromkeys(darts, v))
        for j in range(4):
            opposite[h+j] = h + (j ^ 1)
            colours[h+j] = j // 2
    old_darts = {h for row in original.values() for h in row}
    assert {v: [h for h in rotations[v] if h in old_darts] for v in original} == original
    assert splits + pads <= old_ports
    return old_ports, splits, pads


def read_ports(rotations, opposite, colours):
    red_marks, blue_starts, sigma = {}, {}, []
    successor = {}
    for row in rotations.values():
        first = len(sigma)
        for h, k in zip(row, row[1:] + row[:1]):
            if colours[h] == 0 and colours[k] == 1:
                red_marks[h] = blue_starts[k] = len(sigma)
                sigma.append(len(sigma)-1)
        assert len(sigma) > first
        sigma[first] = len(sigma)-1
        for colour in (0, 1):
            part = [h for h in row if colours[h] == colour]
            successor.update(zip(part, part[1:] + part[:1]))
    p, b = [None]*len(sigma), [None]*len(sigma)
    for h, i in red_marks.items():
        k = opposite[successor[h]]
        while k not in red_marks:
            k = opposite[successor[k]]
        p[i] = red_marks[k]
    for h, i in blue_starts.items():
        k = successor[opposite[h]]
        while k not in blue_starts:
            k = successor[opposite[k]]
        b[i] = blue_starts[k]
    j = compose(p, sigma, b)
    direct = [None]*len(sigma)
    for face in face_walks(rotations, opposite):
        pair = positive_corners(face, colours, opposite)
        if pair:
            a, c = (red_marks[h] for h in pair)
            direct[a], direct[c] = c, a
    assert tuple(direct) == j
    return tuple(sigma), tuple(p), tuple(b), j


def pair_group(p, rho, j):
    pairs = cycles(j)
    group = regina.GroupPresentation(len(pairs))
    letters = {}
    for n, (i, k) in enumerate(pairs):
        letters[i], letters[k] = (n, 1), (n, -1)
    for cycle in cycles(p) + cycles(rho):
        word = regina.GroupExpression()
        for i in cycle:
            word.addTermLast(*letters[i])
        group.addRelation(word)
    group.simplify()
    return group


def native_table(sigma, rho, b):
    s = len(b)
    tri = regina.Triangulation3()
    tetra = tri.newTetrahedra(2*s)
    for colour, perm in enumerate((range(s), inverse(sigma), inverse(rho), b)):
        for i, k in enumerate(perm):
            tetra[i].join(colour, tetra[s+k], regina.Perm4())
    return tri


def check_input(label, tri):
    rows, opposite, colours = cactus_charts(tri)
    old, splits, pads = quadrangulate(rows, opposite, colours)
    sigma, p, b, j = read_ports(rows, opposite, colours)
    rho = compose(p, sigma)
    s = len(j)
    assert s == old + splits + pads
    for q in (p, b):
        assert orbit(sigma, q) == s
        assert sum(len(cycles(a)) for a in (sigma, q, compose(sigma, q))) == s+2
    group = pair_group(p, rho, j)
    assert group.abelianisation() == tri.homology()
    native = native_table(sigma, rho, b)
    assert native.size() == 2*s
    # The full native dual spine computes the truncated group even for singular links.
    assert native.group().abelianisation() == tri.homology()
    if label == "Poincare":
        assert len(group.enumerateCovers(5)) == len(tri.group().enumerateCovers(5)) > 0
    if tri.isSphere():
        assert group.countGenerators() == 0
        assert matching_from_types(p, rho, cycle_partition(compose(sigma, b)), cycle_partition(b)) == j
        native.simplify()
        assert native.isSphere()
    print(label, "ports", old, "splits", splits, "pads", pads, "native tetrahedra", 2*s)


def cycle_partition(perm):
    labels = [None]*len(perm)
    for row in cycles(perm):
        for i in row:
            labels[i] = min(row)
    return tuple(labels)


def matching_from_types(p, rho, alpha, beta):
    u = list(zip(alpha, beta))
    v = [(alpha[i], beta[j]) for i, j in zip(inverse(p), inverse(rho))]
    lookup = {key: i for i, key in enumerate(zip(u, v))}
    assert len(lookup) == len(p) and all(a != b for a, b in zip(u, v))
    return tuple(lookup[b, a] for a, b in zip(u, v))


def partitions(n):
    """Set partitions with each part named by its least member."""
    def extend(labels):
        if len(labels) == n:
            yield labels
            return
        for value in sorted(set(labels) | {len(labels)}):
            yield from extend(labels + (value,))
    yield from extend(())


def count_types(p, rho, sigma):
    m = len(p) // 2
    grouped = {}
    for part in partitions(2*m):
        grouped.setdefault(len(set(part)), []).append(part)
    k = 2*m + 2 - len(cycles(sigma))
    ip, ir = inverse(p), inverse(rho)
    count = 0
    for a, alphas in grouped.items():
        for alpha in alphas:
            for beta in grouped.get(k-a, []):
                types = [((alpha[i], beta[i]), (alpha[ip[i]], beta[ir[i]]))
                         for i in range(2*m)]
                left = Counter(types[:m])
                right = Counter((v, u) for u, v in types[m:])
                if left == right:
                    weight = prod(factorial(n) for n in left.values())
                    assert weight == 1
                    matching_from_types(p, rho, alpha, beta)
                    count += weight
    return count


def loop_family(m):
    # A directed m-cycle with a clockwise monogon on the same side at every site.
    # The red face permutations on arcs 0..m-1 and their loops m..2m-1.
    p = tuple((i+1) % m for i in range(m)) + tuple(range(m, 2*m))
    rho = tuple(m+i for i in range(m)) + tuple((i+1) % m for i in range(m))
    sigma = compose(inverse(p), rho)
    total = 0
    for bijection in permutations(range(m)):
        j = tuple(m+i for i in bijection) + inverse(bijection)
        b = compose(inverse(rho), j)
        assert orbit(sigma, b) == 2*m
        assert pair_group(p, rho, j).countGenerators() == 0
        if len(cycles(sigma)) + len(cycles(b)) + len(cycles(compose(sigma, b))) != 2*m+2:
            continue
        assert matching_from_types(p, rho, cycle_partition(compose(sigma, b)), cycle_partition(b)) == j
        tri = native_table(sigma, rho, b)
        tri.simplify()
        assert tri.isSphere()
        total += 1
    if m <= 3:
        assert count_types(p, rho, sigma) == total
    return total


if __name__ == "__main__":
    for label, tri in (("sphere", regina.Example3.threeSphere()),
                       ("lens(5,2)", regina.Example3.lens(5, 2)),
                       ("Poincare", regina.Example3.poincare())):
        check_input(label, tri)
    print("loop-to-arc matchings", [loop_family(m) for m in range(1, 7)])
