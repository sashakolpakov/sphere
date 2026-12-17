"""Check the positive triples, literal sphere cover, and reconstruction from two rings."""

from itertools import permutations
from regina import engine as regina


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cycle_count(p):
    seen = set()
    total = 0
    for i in range(len(p)):
        if i in seen:
            continue
        total += 1
        while i not in seen:
            seen.add(i)
            i = p[i]
    return total


def matching_data(p):
    n = len(p)
    bank = [(i+1) % n for i in p]
    eta = [p[p[i]] for i in bank]
    return bank, eta


def triangle_classes(p, bank):
    n = len(p)
    back = inverse(bank)
    rows = [(back[i], i, p[i]) for i in range(n)]
    labels = list(range(n))
    while True:
        parent = list(range(n))

        def root(i):
            while parent[i] != i:
                parent[i] = parent[parent[i]]
                i = parent[i]
            return i

        thirds = {}
        for row in rows:
            a, b, c = (labels[i] for i in row)
            for x, y, z in ((a, b, c), (b, c, a), (c, a, b)):
                if (x, y) in thirds:
                    parent[root(z)] = root(thirds[x, y])
                else:
                    thirds[x, y] = z
        merged = [root(i) for i in labels]
        if merged == labels:
            return len(set(labels))
        labels = merged


def triangulation(p, degree):
    n = len(p)
    _, eta = matching_data(p)
    tri = regina.Triangulation3()
    tetra = [[tri.newTetrahedron() for _ in range(2*n)] for _ in range(degree)]
    for k in range(degree):
        for i in range(2*n):
            tetra[k][i].join(1, tetra[k][(i+1) % (2*n)], regina.Perm4(0, 1))
        for i in range(n):
            tetra[k][2*i].join(2, tetra[(k+1) % degree][2*p[i]+1], regina.Perm4(1, 3))
            tetra[k][2*i].join(3, tetra[k][2*eta[i]+1], regina.Perm4(0, 1))
    return tri


def decode(tri, n):
    def ring(start):
        sites = []
        tet = start
        for _ in range(2*n):
            sites.append(tet.index())
            tet = tet.adjacentTetrahedron(1)
        assert tet.index() == start.index() and len(set(sites)) == 2*n
        return sites

    first = ring(tri.tetrahedron(0))
    second = ring(tri.tetrahedron(2*n))
    hits = [tri.tetrahedron(tet).adjacentTetrahedron(2).index() for tet in first[::2]]
    positions = [second.index(tet) for tet in hits]
    assert all(pos % 2 == 1 for pos in positions)
    return tuple(pos // 2 for pos in positions)


def relabelled_full_cycle_count(n):
    if n % 3 == 0:
        return 0
    total = 0
    for a in permutations(range(n)):
        if cycle_count(a) + cycle_count([(i+3) % n for i in a]) != n+1:
            continue
        ab = [a[(a[(i+1) % n]+2) % n] for i in range(n)]
        total += cycle_count(ab) == 1
    return total


if __name__ == '__main__':
    expected = [(1, 1), (2, 2), (3, 0), (6, 6), (22, 17), (60, 0), (177, 93), (542, 270)]
    for n, target in enumerate(expected, start=1):
        planar = passed = 0
        for p in permutations(range(n)):
            bank, eta = matching_data(p)
            if cycle_count(eta) + cycle_count([(i+1) % n for i in eta]) != n+1:
                continue
            planar += 1
            back = inverse(eta)
            exact = n % 3 != 0 and cycle_count([back[i] for i in p]) == 1
            folded = triangle_classes(p, bank) == 1
            assert exact == folded  # Agreement on the tested finite range.
            if not exact:
                continue
            passed += 1
            if n <= 7:
                base = triangulation(p, 1)
                assert base.isValid() and not base.isIdeal() and str(base.homology()) == 'Z_3'
                cover = triangulation(p, 3)
                assert cover.isSphere() and cover.size() == 6*n and decode(cover, n) == p
        assert (planar, passed) == target and passed == relabelled_full_cycle_count(n)
        print(n, planar, passed)
