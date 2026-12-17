"""Compare the six-word genus formula with the actual four-colour vertex links."""

from itertools import combinations
from math import factorial
from random import Random

def orbit_count(moves):
    sites = set(range(len(moves[0])))
    count = 0
    while sites:
        pending = [sites.pop()]
        while pending:
            i = pending.pop()
            for move in moves:
                j = move[i]
                if j in sites:
                    sites.remove(j)
                    pending.append(j)
        count += 1
    return count


def check(triple):
    from verify_full_wreath_native_doubling import cycles, inverse, triangulation
    from verify_two_block_cubic_six_words import filled_group

    n = len(triple[0])
    colours = (*triple, tuple(range(n)))
    back = [inverse(p) for p in colours]
    differences = {(i,j): tuple(back[j][s] for s in colours[i])
                   for i, j in combinations(range(4), 2)}
    vertices = sum(orbit_count([differences[i,j], differences[i,k]])
                   for i, j, k in combinations(range(4), 3))
    faces = sum(len(list(cycles(p))) for p in differences.values())
    genus = 2*n + vertices - faces
    tri = triangulation(colours)
    assert tri.isValid() and tri.isOrientable() and tri.isConnected()
    assert tri.countVertices() == vertices
    assert sum(2-v.linkEulerChar() for v in tri.vertices()) == 2*genus
    group = filled_group(dict(zip('xyz', triple)), ('x', 'y', 'z', 'xY', 'xZ', 'yZ'))
    group.simplify()
    assert group.abelianisation() == tri.homology()
    if group.countGenerators() == 1 and group.countRelations() == 0 and genus == 1:
        assert tri.isSolidTorus()
        return True
    return False


def main():
    from verify_full_wreath_native_doubling import group_order

    rng = Random(57349)
    for n in (3, 5, 7):
        toric = checked = 0
        sites = list(range(n))
        while checked < 200:
            triple = []
            for _ in range(3):
                row = sites[:]
                for _ in range(rng.randrange(1, n+1)):
                    i, j = rng.sample(sites, 2)
                    row[i], row[j] = row[j], row[i]
                triple.append(tuple(row))
            if group_order(triple) == factorial(n):
                toric += check(triple)
                checked += 1
        print(n, checked, toric, flush=True)


if __name__ == '__main__':
    main()
