"""Verify the four switches' circuit signatures, spheres and archive decoder.

python3 worklogs/verify_reusable_three_arm_reset.py 4 '[[2,0,1],[0,3,0],[1,2,3],[3,1,2]]'
Indices in each input triple range from 0 through L-1.
"""

import argparse
import json



def inverse(row):
    back = [0] * len(row)
    for i, j in enumerate(row):
        back[j] = i
    return back


def same_cycle(row, x, y):
    z = row[x]
    while z != x and z != y:
        z = row[z]
    return z == y


def joint(rows, c, x, y):
    mask = set()
    for k, row in enumerate(rows):
        if k == c:
            continue
        back = inverse(row)
        if same_cycle([back[j] for j in rows[c]], x, y):
            mask.add(k)
    return mask


def fresh(rows):
    v = len(rows[0])
    for row in rows:
        row.append(v)
    return v


def switch(rows, c, x, y):
    rows[c][x], rows[c][y] = rows[c][y], rows[c][x]


def components(rows):
    n = len(rows[0])
    neighbours = [[] for _ in range(2*n)]
    for row in rows[:3]:
        for x, y in enumerate(row):
            neighbours[x].append(y+n)
            neighbours[y+n].append(x)
    ids = {}
    pieces = []
    for x in range(2*n):
        if x in ids:
            continue
        k = len(pieces)
        ids[x] = k
        component = []
        stack = [x]
        while stack:
            z = stack.pop()
            component.append(z)
            for w in neighbours[z]:
                if w not in ids:
                    ids[w] = k
                    stack.append(w)
        pieces.append(component)
    return pieces, ids


def decode(rows, oriented=False):
    n = len(rows[0])
    pieces, ids = components(rows)
    main = max(range(len(pieces)), key=lambda k: len(pieces[k]))
    beads = {k for k, component in enumerate(pieces) if len(component) == 4}
    archives = {k for k in range(len(pieces)) if k not in beads and k != main}
    back_d = inverse(rows[3])

    # Reconstruct matching D through every two-point word and read each bead
    # in the direction from an original black site to an original white site.
    names = {}
    stripped_d = {}
    for start in range(n):
        if ids[start] in beads:
            continue
        white = rows[3][start]
        digits = []
        while (k := ids[n + white]) in beads:
            blacks = [b for b in pieces[k] if b < n]
            odd_to_other = [c for c in range(3) if all(rows[(c+1)%3][b] == rows[(c+2)%3][b] != rows[c][b] for b in blacks)]
            colour, = odd_to_other
            digits.append(colour-1)
            exit_black, = [b for b in blacks if ids[n+rows[3][b]] != k]
            assert ids[back_d[white]] != k
            white = rows[3][exit_black]
        stripped_d[start] = white
        if digits:
            assert set(digits) <= {0, 1}
            if oriented:
                assert digits[:2] == [0, 0] and digits[-2:] == [1, 1]
                encoded = digits[2:-2]
                assert all(a+b == 1 for a, b in zip(encoded[::2], encoded[1::2]))
                digits = encoded[::2]
            names[start] = int(''.join(map(str, digits)), 2)

    # Within any theta piece, its two hubs lack parallel edges. Each old
    # arm site carries a parallel pair in the complementary colours.
    white_to_black = {}
    arm0_archives = {}
    archive_names = {}
    for k in archives | {main}:
        blacks = [b for b in pieces[k] if b < n]
        whites = {w-n for w in pieces[k] if w >= n}
        arms = {c: [b for b in blacks if rows[(c+1)%3][b] == rows[(c+2)%3][b]] for c in range(3)}
        sites = {b for entries in arms.values() for b in entries}
        hub, = set(blacks) - sites
        for c, entries in arms.items():
            for b in entries:
                white = rows[(c+1)%3][b]
                whites.remove(white)
                if c == 0:
                    white_to_black[white] = b
        if k == main:
            white_hub, = whites
            start = hub
            white_to_black[white_hub] = hub
        else:
            assert len(pieces[k]) == 8
            b0, = arms[0]
            arm0_archives[b0] = k
            archive_names[k] = [names[arms[c][0]] for c in (1, 2)]
    triples = []
    j = 0
    x = white_to_black[stripped_d[start]]
    while x != start:
        j += 1
        if x in arm0_archives:
            assert j % 2 == 0
            triples.append([j // 2 - 1] + archive_names[arm0_archives[x]])
        x = white_to_black[stripped_d[x]]
    assert len(triples) == len(archives)
    return triples


def sphere(rows, populations=None):
    import regina

    n = len(rows[0])
    tri = regina.Triangulation3()
    tetrahedra = [tri.newTetrahedron() for _ in range(2*n)]
    for c, row in enumerate(rows):
        assert sorted(row) == list(range(n))
        for b, w in enumerate(row):
            tetrahedra[b].join(c, tetrahedra[n+w], regina.Perm4())
    assert tri.isSphere()
    if populations is not None:
        assert [len({t.vertex(c).index() for t in tetrahedra}) for c in range(4)] == populations


def check(length, triples, check_sphere, oriented=False):
    if length < 1 or any(len(t) != 3 or any(type(j) is not int or not 0 <= j < length for j in t) for t in triples):
        raise ValueError('each write requires three zero-based addresses within the bank')
    if any(len(set(col)) != len(triples) for col in zip(*triples)):
        raise ValueError('no address in the same arm can be used twice')
    arm_length = 2*length+1
    n = 1+3*arm_length+int(oriented)
    rows = [list(range(n)) for _ in range(3)]
    cuts = []
    for i, row in enumerate(rows):
        arm = list(range(1+i*arm_length, 1+(i+1)*arm_length+int(i == 2 and oriented)))
        seq = [0] + arm
        for a, b in zip(seq, seq[1:]+[0]):
            row[a] = b
        cuts.append(arm[1:2*length:2])
    rows.append(rows[0].copy())
    m = max(1, (length-1).bit_length())
    for i in (1, 2):
        for digit, site in enumerate(cuts[i]):
            source = site
            word = f'{digit:0{m}b}'
            if oriented:
                word = '00'+''.join('01' if b == '0' else '10' for b in word)+'11'
            for bit in word:
                bead = fresh(rows)
                switch(rows, 3, source, bead)
                inner = fresh(rows)
                switch(rows, 1+int(bit), bead, inner)
                source = bead
    expected_size = 12*length+10+16*length*(m+2) if oriented else 12*length+8+8*length*m
    assert len(rows[0])*2 == expected_size
    assert decode(rows, oriented) == []
    if check_sphere:
        sphere(rows)
    for j, triple in enumerate(triples):
        sites = [cuts[i][a] for i, a in enumerate(triple)]
        v = fresh(rows)
        for i, x in enumerate(sites):
            switch(rows, i, x, v)
        if check_sphere:
            sphere(rows)
        for i, expected in ((1, {3}), (2, {1, 3}), (0, {1, 2})):
            a = sites[i]-1
            assert joint(rows, i, a, v) == expected
            if i == 1:
                _, ids = components(rows)
                assert ids[a] != ids[v]
            switch(rows, i, a, v)
            if check_sphere:
                populations = None
                if i == 0 and oriented:
                    half = 2*length*(m+2)
                    populations = [j+2, 2*length+2+half, 2*length+3+half, j+2+2*half]
                sphere(rows, populations)
        assert decode(rows, oriented) == sorted(triples[:j+1])
    return len(rows[0])*2


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('L', type=int)
    parser.add_argument('triples', type=json.loads)
    parser.add_argument('--regina', action='store_true', help='recognize the sphere at all four intermediate states per write')
    parser.add_argument('--oriented-names', action='store_true', help='use balanced words with recoverable colours and bipartition')
    args = parser.parse_args()
    size = check(args.L, args.triples, args.regina, args.oriented_names)
    print(f'{len(args.triples)} writes decoded, {size} tetrahedra, sphere recognition {args.regina}')
