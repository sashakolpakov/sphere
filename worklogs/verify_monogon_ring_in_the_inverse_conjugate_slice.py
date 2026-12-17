"""Verify the literal ordinary sphere family and its exact unmarked orbit count."""

from itertools import product
from math import gcd

from regina import engine as regina

from verify_flag_origami_realization import flag_matchings
from verify_full_wreath_native_doubling import cycles


def bracelet_count(n):
    total = 0
    for i in range(n):
        g = gcd(n, i)
        total += 3**g + (3**g if n//g % 2 == 0 else 1)
    for i in range(n):
        fixed = sum((i-j) % n == j for j in range(n))
        pairs = (n-fixed)//2
        total += 3**(fixed+pairs) + 3**pairs
    assert total % (4*n) == 0
    return total//(4*n)


def ring(word):
    t = regina.Triangulation3()
    vertices = t.newTetrahedra(len(word))
    bridge = regina.Perm4(0, 1)
    loop = regina.Perm4(2, 3)
    spin = regina.Perm4(2, 1, 3, 0)
    options = (bridge, bridge * spin, bridge * spin * spin)
    for i, (tetra, symbol) in enumerate(zip(vertices, word)):
        tetra.join(2, tetra, loop)
        tetra.join(1, vertices[(i+1) % len(word)], options[symbol])
    return t


def check_local():
    v, u, _ = flag_matchings(regina.Example3.threeSphere())
    left, right, m, n = list(cycles(v))
    i, j = next((i,j) for i, p in enumerate(m) for j, q in enumerate(n) if u[p] == q)
    x = {p: n[(i+j-h) % 3] for h, p in enumerate(m)}
    x.update({q: p for p, q in list(x.items())})
    through = 0
    for p in left:
        q = u[p]
        while q in x:
            q = u[x[q]]
        through += q in right
    assert through == 1


if __name__ == "__main__":
    check_local()
    for n in range(3, 8):
        signatures = set()
        for word in product(range(3), repeat=n):
            t = ring(word)
            assert t.isValid() and t.isClosed() and t.isOrientable()
            signatures.add(t.isoSig())
        assert len(signatures) == bracelet_count(n)
        assert all(regina.Triangulation3.fromIsoSig(s).isSphere() for s in signatures)
        print(n, len(signatures))
