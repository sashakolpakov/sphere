"""Recognise sphere domains of signed four-way trades and check the rooted benchmark."""

from collections import defaultdict
from itertools import combinations, permutations, product

from regina import engine as regina

DIM = range(4)
ROOT = (0, 0, 0, 0)


def projections(rows):
    buckets = defaultdict(lambda: ([], []))
    for i, (word, sign) in enumerate(rows):
        if len(word) != 4 or sign not in (-1, 1):
            raise ValueError(
                "Each signed tetrahedron needs one label per colour and sign ±1"
            )
        for c in DIM:
            key = c, word[:c] + word[c + 1 :]
            buckets[key][sign == -1].append(i)
    return buckets


def is_simplicial(mesh):
    for faces, size in (
        (mesh.edges(), 2),
        (mesh.triangles(), 3),
        (mesh.tetrahedra(), 4),
    ):
        cells = [frozenset(f.vertex(j).index() for j in range(size)) for f in faces]
        if len(set(cells)) != len(cells) or any(len(c) != size for c in cells):
            return False
    return True


def sphere_domains(signed, root=ROOT):
    """Enumerate legal pairings for one signed support, returning a mesh per sphere lift."""
    rows = list(signed)
    words = {word for word, _ in rows}
    if root not in words or len(words) != len(rows):
        raise ValueError(
            "The distinguished tetrahedron and distinct supports are required"
        )
    fixed, switches = [], []
    for (c, _), (plus, minus) in projections(rows).items():
        if len(plus) != len(minus):
            return
        if len(plus) == 1:
            fixed.append((c, plus[0], minus[0]))
        else:
            switches.append((c, plus, minus))

    def candidates(depth):
        if depth == len(switches):
            mesh = regina.Triangulation3()
            cells = mesh.newTetrahedra(len(rows))
            for c, i, j in fixed:
                cells[i].join(c, cells[j], regina.Perm4())
            if (
                mesh.isValid()
                and mesh.isClosed()
                and mesh.isConnected()
                and is_simplicial(mesh)
                and mesh.isSphere()
            ):
                yield mesh
            return
        c, plus, minus = switches[depth]
        for order in permutations(minus):
            fixed.extend((c, i, j) for i, j in zip(plus, order, strict=True))
            yield from candidates(depth + 1)
            del fixed[-len(plus) :]

    yield from candidates(0)


def signed_cube(left, right, orientation=1):
    return {
        tuple((left, right)[bits[c]][c] for c in DIM): orientation * (-1) ** sum(bits)
        for bits in product((0, 1), repeat=4)
    }


def two_cubes(seam):
    first = signed_cube(ROOT, (1,) * 4)
    second = signed_cube(seam, (2,) * 4, -first.pop(seam))
    del second[seam]
    assert set(first).isdisjoint(second)
    return first, second


def verify():
    signatures, supports = set(), set()
    for seam in set(product((0, 1), repeat=4)) - {ROOT}:
        first, second = two_cubes(seam)
        support = first | second
        (mesh,) = sphere_domains(support.items())
        assert mesh.countVertices() == 12 and mesh.size() == 30
        signatures.add(mesh.isoSig())
        supports.add(frozenset(support))
        for size in range(1, 5):
            for chosen in combinations(DIM, size):
                # Required samples incident to the new opposite vertices.
                for cells, label in ((first.keys() - {ROOT}, 1), (second.keys(), 2)):
                    count = sum(any(t[c] == label for c in chosen) for t in cells)
                    assert 2 * count >= 7 * size
    assert len(signatures) == 1 and len(supports) == 15
    # The two-colour hexagon suspended twice gives defect two.
    cycle = [(0, 0), (1, 0), (1, 1), (2, 1), (2, 2), (0, 2)]
    signed = [
        ((*edge, a, b), (-1) ** (i + a + b))
        for i, edge in enumerate(cycle)
        for a, b in product((0, 1), repeat=2)
    ]
    (mesh,) = sphere_domains(signed)
    assert (mesh.size(), mesh.countVertices()) == (24, 10)
    assert not list(sphere_domains(signed[:-1]))
    print(
        "15 rooted two-summand supports, one 30-tetrahedron sphere type; all overlap bounds verified."
    )
    print(
        "Recovered the 24-tetrahedron sphere of defect 2 and rejected its incomplete trade."
    )


if __name__ == "__main__":
    verify()
