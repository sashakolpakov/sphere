"""Verify the signed annular compiler and a positive-genus paired-block repair.

PYTHONPATH=/tmp/tetra-regina-runtime python3 -B worklogs/verify_paired_block_annular_normalization.py
"""

from itertools import permutations, product

from verify_alternating_johansson_pairs import compose, cycles, inverse, transitive
from verify_dessin_parity_repairs import rows_from_cycles, sign_double
from verify_edge_orbit_sphere_registration import triangulation
from verify_telescopic_sphere_subgroups import disk_group


def oriented_faces(r, g, signs):
    """Signed edge circuits, oriented with each face on the left."""
    d, rb, gb = len(r), inverse(r), inverse(g)
    step = {}
    for x, s in enumerate(signs):
        germs = [1 + x, 1 + d + x, -(1 + rb[x]), -(1 + d + gb[x])]
        for j, germ in enumerate(germs):
            step[-germ] = germs[(j - s) % 4]
    left = set(step)
    faces = []
    while left:
        cur, face = min(left), []
        while cur in left:
            left.remove(cur)
            face.append(cur)
            cur = step[cur]
        faces.append(face)
    return faces


def compile_diagram(r, g, signs):
    rb, gb = inverse(r), inverse(g)
    sites = list(product(range(len(r)), (-1, 1), (-1, 1)))
    index = {v: i for i, v in enumerate(sites)}
    red, green, positive = [], [], []
    for x, a, b in sites:
        e = signs[x]
        y = (r if a == 1 else rb)[x]
        z = (g if b == 1 else gb)[x]
        red.append(index[x, a, -b] if b == -a * e else index[y, a, -a * signs[y]])
        green.append(index[x, -a, b] if a == b * e else index[z, b * signs[z], b])
        if a * b * e == 1:
            positive.append(index[x, a, b])
    negative = {x: j for j, x in enumerate(sorted(set(index.values()) - set(positive)))}
    perms = (red, inverse(red), green, inverse(green))
    tri = triangulation([tuple(negative[p[x]] for x in positive) for p in perms])
    return red, green, tri


def check_small(d):
    perms = tuple(permutations(range(d)))
    count = spheres = 0
    for r, g in product(perms, repeat=2):
        if not transitive(r, g):
            continue
        for signs in product((-1, 1), repeat=d):
            faces = oriented_faces(r, g, signs)
            old_red = [[1 + x for x in c] for c in cycles(r)]
            old_green = [[1 + d + x for x in c] for c in cycles(g)]
            group = disk_group(r, g, faces + old_red + old_green)
            a, b, tri = compile_diagram(r, g, signs)
            assert len(cycles(a)) == 2 * len(cycles(r))
            assert len(cycles(b)) == 2 * len(cycles(g))
            mixed = len(cycles(compose(b, a))) + len(cycles(compose(inverse(b), a)))
            assert mixed == len(faces) + 3 * d
            assert group.abelianisation() == tri.homology()
            group.simplify()
            if group.countGenerators() == 0:
                assert tri.isSphere()
                spheres += 1
            count += 1
    return count, spheres


def repaired_fixture(*, return_diagram=False):
    k = 5
    r0 = rows_from_cycles([[0, 1, 2, 3, 4]], k)
    g0 = rows_from_cycles([[0, 3, 4, 1, 2]], k)
    r, g = sign_double(r0, g0)
    d = len(r)
    signs = [1 if x % 2 == 0 else -1 for x in range(d)]
    faces = oriented_faces(r, g, signs)
    assert len(faces) == 8  # sign double of the nonorientable genus-three surface

    def project(edge):
        block, tail = divmod(abs(edge) - 1, d)
        return block * k + tail // 2 + 1

    crossing = {}
    for edge in range(1, 2 * d + 1):
        if project(edge) in {1, 5, 8, 10}:
            crossing[edge] = len(signs)
            signs.append(0)
    red, green = {}, {}
    for block, (row, perm) in enumerate(((red, r), (green, g))):
        for x in range(d):
            edge = 1 + block * d + x
            if edge in crossing:
                row[x] = crossing[edge]
                row[crossing[edge]] = perm[x]
            else:
                row[x] = perm[x]
    for face in faces:
        f = {project(e): e for e in face}
        if {1, 5, 8, 10} - set(f):
            continue
        assert len(f) == len(face)
        pts = {x: crossing[abs(f[x])] for x in (1, 5, 8, 10)}
        if len(face) == 10:
            red[pts[8]] = pts[10]
            green[pts[1]] = pts[5]
            starts = (8, 1)
        else:
            assert len(face) == 6
            mid = len(signs)
            rr, gg = (10, 8), (5, 1)
            start = face.index(f[rr[0]])
            between = (face.index(f[gg[0]]) - start) % len(face)
            finish = (face.index(f[rr[1]]) - start) % len(face)
            signs.append(1 if between < finish else -1)
            red[pts[10]], red[mid] = mid, pts[8]
            green[pts[5]], green[mid] = mid, pts[1]
            starts = (10, 5)
        for edge in starts:
            # A departing chord goes to the left of its old directed edge
            # exactly when this oriented face uses the positive edge.
            old_first = 1 if f[edge] > 0 else -1
            signs[pts[edge]] = old_first if edge <= k else -old_first
    assert len(signs) == 20 and all(signs)
    new_r = tuple(red[x] for x in range(len(signs)))
    new_g = tuple(green[x] for x in range(len(signs)))
    assert len(oriented_faces(new_r, new_g, signs)) - len(signs) == -2
    _, _, tri = compile_diagram(new_r, new_g, signs)
    assert tri.size() == 80 and tri.isSphere()
    if return_diagram:
        return new_r, new_g, tuple(signs)
    return tri.size()


if __name__ == "__main__":
    for degree in range(1, 4):
        print(
            "old oriented crossings, diagrams and certified spheres",
            degree,
            check_small(degree),
        )
    print("repaired paired-block sphere tetrahedra", repaired_fixture())
