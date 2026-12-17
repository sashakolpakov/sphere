"""Test the odd dihedral splitting and a four-cusp finite registration."""

from itertools import combinations

from regina import engine as regina
from verify_mixed_face_port_maps import inverse
from verify_six_sheet_three_page_returns import cycles, path
from verify_two_block_cubic_six_words import SIX, filled_group


def modular_caterpillar():
    leaves = 4
    n = 6*leaves-3
    s = list(range(n))
    r = [i-i % 3+(i+1) % 3 for i in range(n)]

    def pair(i, j):
        s[i], s[j] = j, i

    for j in range(leaves):
        pair(3*j, 3*j+1)
    stems = [3*j+2 for j in range(leaves)]
    for j in range(leaves-1):
        i = 3*(leaves+j)
        pair(stems.pop(0), i)
        pair(stems.pop(0), i+1)
        stems.insert(0, i+2)
    h = path(s, r)
    cusps = list(cycles(h))
    long, = (c for c in cusps if len(c) != 1)
    singles = sorted((c[0] for c in cusps if len(c) == 1), key=lambda i: long.index(s[i]))
    assert len(long) == 17 and len(singles) == 4
    assert len(cusps)+len(list(cycles(s)))+len(list(cycles(r))) == n+2
    return tuple(s), h, singles, long


def registration(s, h, singles, long, phase, quartet, exchange):
    n = len(h)
    p, x = list(range(n)), list(range(n))
    length = len(long)
    for j, i in enumerate(long):
        p[i] = long[(j+(length+1)//2) % length]
        x[i] = long[(phase-j) % length]
    for a, b in exchange:
        x[a], x[b] = b, a
    if quartet:
        a, b, c, d = singles
        p[a], p[b], p[c], p[d] = c, d, a, b
    y, z = path(x, p), path(inverse(p), s)
    assert path(p, p) == h and path(y, y) == tuple(range(n))
    return p, {'x': tuple(x), 'y': y, 'z': z}


def rank_two(group):
    ab = group.abelianisation()
    return ab.rank()+ab.torsionRank(2)


def cusp_quotient(h, s, maps):
    cusps = list(cycles(h))
    face = {i: f for f, c in enumerate(cusps) for i in c}
    names = {}
    rows = {}
    for key in ('x', 'y'):
        v = maps[key]
        letters = []
        for i, j in enumerate(v):
            f, g = face[i], face[j]
            if f == g:
                letters.append(0)
            else:
                edge = (key, min(f, g), max(f, g))
                name = names.setdefault(edge, len(names)+1)
                letters.append(name if f < g else -name)
        rows[key] = letters
    group = regina.GroupPresentation(len(names))

    def add(entries):
        word = regina.GroupExpression()
        for t in entries:
            if t:
                word.addTermLast(abs(t)-1, 1 if t > 0 else -1)
        group.addRelation(word)

    for i in range(len(h)):
        word = []
        for key in 'xyxy':
            word.append(rows[key][i])
            i = maps[key][i]
        add(word)
    for key in ('x', 'y'):
        v = maps[key]
        for cycle in cycles(path(h, v, s, v, s)):
            word = []
            for i in cycle:
                j = h[i]
                k = s[v[j]]
                word.extend((rows[key][j], rows[key][k]))
            add(word)
    return group


def main():
    s, h, singles, long = modular_caterpillar()
    a, b, c, d = singles
    pairs = [(a, b), (c, d)]
    _, maps = registration(s, h, singles, long, 1, True, pairs)
    baseline = ('x', 'y', 'xYz', 'XyZ')
    ranks = [rank_two(filled_group(maps, baseline+extra)) for extra in ((), ('xzXZ',), ('yzYZ',))]
    assert ranks == [4, 2, 2]
    full = filled_group(maps, SIX)
    full.simplify()
    assert full.countGenerators() == 1 and full.abelianisation().str() == 'Z_3'
    assert rank_two(cusp_quotient(h, s, maps)) == 0
    count = 0
    choices = [[], *([pair] for pair in combinations(singles, 2)),
               pairs, [(a, c), (b, d)], [(a, d), (b, c)]]
    for phase in (0, 1, 3, 5, 8):
        for exchange in choices:
            _, maps = registration(s, h, singles, long, phase, False, exchange)
            assert rank_two(filled_group(maps, SIX)) == rank_two(cusp_quotient(h, s, maps))
            count += 1
    print('One C3 quartet with ranks 4, 2, 2, 0;', count, 'odd-cusp mod-two quotients.')


if __name__ == '__main__':
    main()
