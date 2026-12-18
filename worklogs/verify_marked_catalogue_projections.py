"""Check the marked partition ranks and direction projection on rank flags of a join."""
from itertools import combinations, permutations
from random import Random

from verify_crossing_comparison_pairing import rank
from verify_marked_return_submap import induced, orbits
from verify_two_rail_involution_path import after, cycles, inverse


def flags(w, h):
    chambers = [(x, y, p) for x in range(w) for y in range(h) for p in permutations(range(4))]
    ids = {p: i for i, p in enumerate(chambers)}
    moves = [[] for _ in range(4)]
    for x, y, order in chambers:
        for r in range(3):
            p = list(order)
            p[r], p[r+1] = p[r+1], p[r]
            moves[r].append(ids[x, y, tuple(p)])
        missing = order[-1]
        dx, dy = [(1, 0), (-1, 0), (0, 1), (0, -1)][missing]
        other = tuple(j ^ int(j // 2 == missing // 2) for j in order)
        moves[3].append(ids[(x+dx) % w, (y+dy) % h, other])
    black = [i for i, (_, _, p) in enumerate(chambers) if sum(a > b for a, b in combinations(p, 2)) % 2 == 0]
    names = {v: i for i, v in enumerate(black)}
    def pair(d, e):
        return tuple(names[moves[e][moves[d][i]]] for i in black)
    points = []
    for i in black:
        x, y, order = chambers[i]
        vertices = (x, (x+1) % w, w+y, w+(y+1) % h)
        points.append(tuple(vertices[j] for j in order[:2]))
    return pair, points


def check(rows, marks, points, w, d):
    n = len(marks)
    f = [induced(p, marks) for p in rows]
    b = rank([sum(1 << i for i in z) for p in f for z in cycles(p)])
    pairs = list(combinations(f, 2))
    diffs = [after(inverse(i), j) for i, j in pairs]
    z = orbits(*f).count()
    r = orbits(*diffs).count()
    assert b == n-r+z
    chi = n-sum(len(cycles(i)) for i in f)+sum(orbits(i, j).count() for i, j in pairs)
    beta = z+n-b-chi
    assert 2*beta == n+2*r-sum(len(cycles(i)) for i in diffs)
    if d < 2:
        assert max(len(c) for p in f for c in cycles(p)) <= 3
        return beta
    vertex = [points[i][0] for i in marks]
    edge = [tuple(sorted(points[i])) for i in marks]
    kind = [0 if b < w else 1 if a >= w else 2 for a, b in edge]
    alpha, gamma, t = f
    assert all(edge[i] == edge[j] for i, j in enumerate(alpha))
    assert all(vertex[i] == vertex[j] for i, j in enumerate(gamma))
    assert all(points[marks[i]] == points[marks[j]] for i, j in enumerate(t))
    for u in (alpha, gamma):
        for cyc in cycles(after(inverse(u), t)):
            used = {kind[i] for i in cyc}
            assert 0 not in used or 1 not in used
    common = tuple(j if kind[i] == 2 else i for i, j in enumerate(t))
    left = tuple(j if kind[i] != 1 else i for i, j in enumerate(t))
    right = tuple(j if kind[i] != 0 else i for i, j in enumerate(t))
    incidence = orbits(alpha, gamma, common).count()-orbits(alpha, gamma, left).count()-orbits(alpha, gamma, right).count()+z
    if not beta:
        assert not incidence
    return beta


if __name__ == '__main__':
    rng = Random(20471)
    count = nonplanar = 0
    for w, h in [(3, 4), (5, 7)]:
        pair, points = flags(w, h)
        for d in range(4):
            rows = [pair(d, e) for e in range(4) if e != d]
            for _ in range(55):
                marks = sorted(rng.sample(range(len(points)), rng.randrange(1, len(points)+1)))
                nonplanar += check(rows, marks, points, w, d) > 0
                count += 1
    assert nonplanar
    print(f'Checked {count} flag selections across all four ranks, including {nonplanar} positive-genus interfaces.')
