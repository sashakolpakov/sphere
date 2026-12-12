"""Check the two-circle sphere donors, their marked decoder and radix sorting."""

from itertools import permutations

from verify_stellar_slit_words import Perm4, Triangulation3


def circles(q, selection):
    selected = [i for i in range(q) if selection & (1 << i)]
    rest = [i for i in range(q) if not selection & (1 << i)]
    forward = [v for i in selected for v in (2 * i + 1, 2 * i + 2)]
    backward = [v for i in reversed(rest) for v in (2 * i + 2, 2 * i + 1)]
    return list(range(2 * q + 2)), [0, *forward, 2 * q + 1, *backward]


def donor(q, selection):
    tri = Triangulation3()
    tets = [tri.newTetrahedron() for _ in range(2 * q + 2)]
    for base, circle in zip((0, 2), circles(q, selection), strict=True):
        for i, u in enumerate(circle):
            v = circle[(i + 1) % len(circle)]
            tets[u].join(base + i % 2, tets[v], Perm4())
    return tri


def read_circle(tri, base):
    walk = []
    current = tri.tetrahedron(0)
    for i in range(tri.size()):
        walk.append(current.index())
        current = current.adjacentTetrahedron(base + i % 2)
    assert current.index() == 0 and len(set(walk)) == tri.size()
    return walk


def decode(tri):
    alpha = read_circle(tri, 0)
    beta = read_circle(tri, 2)
    cut = beta.index(alpha[-1])
    first_run = set(beta[1:cut])
    return sum(1 << i for i, v in enumerate(alpha[1:-1:2]) if v in first_run)


def key_order(h):
    ordered = [0]
    for bit in range(h):
        ordered += [k + (1 << bit) for k in reversed(ordered)]
    return ordered


def route(target):
    q = len(target)
    h = (q - 1).bit_length()
    keys = dict(zip(target, key_order(h)[:q], strict=True))
    current = list(range(q))
    for bit in range(h):
        selection = sum(1 << i for i, v in enumerate(current) if not keys[v] & (1 << bit))
        _, beta = circles(q, selection)
        # Consecutive input crossing pairs encode packets in either orientation.
        stages = [x for x in beta if x != 0 and x != 2 * q + 1]
        current = [current[(v - 1) // 2] for v in stages[::2]]
    return tuple(current)


if __name__ == "__main__":
    for q in range(1, 8):
        signatures = set()
        for selection in range(1 << q):
            tri = donor(q, selection)
            assert tri.isValid() and tri.isSphere() and tri.countVertices() == 4
            for axis in (0, 5):
                edges = {tet.edge(axis).index() for tet in tri.tetrahedra()}
                assert len(edges) == 1 and tri.edge(next(iter(edges))).degree() == tri.size()
            assert decode(tri) == selection
            signatures.add(tri.isoSig())
        checked = 0
        for target in permutations(range(q)):
            assert route(target) == target
            checked += 1
        print(f"{q} packets: {1 << q} spheres and decodings verified, "
              f"{len(signatures)} unmarked signatures, {checked} permutations routed")
