"""Verify the three physical digon passes and decode the resulting sphere.

python3 worklogs/verify_three_pass_shuffles.py ABBA BAAB BABA --regina
Supply three binary merge words of the same balanced length; 'A' takes the
first list and 'B' the second in each of the three passes.
"""

import argparse


def inverse(row):
    back = [0] * len(row)
    for i, x in enumerate(row):
        back[x] = i
    return back


def set_cycle(row, cycle):
    for x, y in zip(cycle, cycle[1:]+cycle[:1]):
        row[x] = y


def merge(word, first, second):
    queues = iter(first), iter(second)
    return [next(queues[int(bit == 'B')]) for bit in word]


def interchange(rows, moving, x, y):
    def digon(z):
        other = [(c, row[z]) for c, row in enumerate(rows) if c != moving]
        matches = [(a, b, wa) for i, (a, wa) in enumerate(other) for b, wb in other[:i] if wa == wb]
        (a, b, w), = matches
        return (a, b), w
    tx, kx = digon(x)
    ty, ky = digon(y)
    assert tx != ty and rows[moving][x] == ky
    row = rows[moving]
    row[x], row[y] = row[y], row[x]
    back = inverse(row)
    i, j = back[kx], back[ky]
    row[i], row[j] = row[j], row[i]


def rearrange(rows, moving, initial, target):
    current = initial[:]
    for at, x in enumerate(target):
        j = current.index(x)
        while j > at:
            interchange(rows, moving, current[j-1], x)
            current[j-1], current[j] = x, current[j-1]
            j -= 1


def decode(rows, h):
    zero, one, two, d = rows
    back_two = inverse(two)
    next_x = [back_two[y] for y in d]
    X_order = []
    x = next_x[h]
    while x != h:
        X_order.append(x)
        x = next_x[x]
    X = set(X_order)
    white_to_X = {two[x]: x for x in X}
    identity = {x: two[x] for x in X}
    for g in range(len(d)):
        if g not in X:
            w = zero[g]
            while w in white_to_X:
                w = zero[white_to_X[w]]
            identity[g] = w
    back = {w: x for x, w in identity.items()}
    assert len(back) == len(d)
    socket = back[two[h]]
    c_order = []
    while socket != h:
        c_order.append(socket)
        socket = back[two[socket]]
    words = [''.join('A' if zero[x] != identity[x] else 'B' for x in X_order)]
    sockets = [h] + list(reversed(c_order))
    for row in (one, zero):
        word = []
        for n, g in enumerate(sockets):
            if n:
                word.append('B')
            w = back[row[g]]
            while w != g:
                assert w in X
                word.append('A')
                w = back[row[w]]
        words.append(''.join(word))
    return words


def check(words, regina_test=False):
    s = len(words[0]) // 2
    if not s or any(sorted(w) != ['A']*s+['B']*s for w in words):
        raise ValueError('supply three equal-length balanced A/B words')
    Q = 3*s+1
    arms = [list(range(1+j*s, 1+(j+1)*s)) for j in range(3)]
    A, B, C = arms
    rows = [list(range(Q)) for _ in range(4)]
    for row, arm in zip(rows, arms):
        set_cycle(row, [0]+arm)
    set_cycle(rows[3], [0]+A+B+C)
    stages = [(3,A,B),(1,B,C[::-1]),(0,A,C[::-1])]
    for word, (c, first, second) in zip(words, stages):
        rearrange(rows, c, first+second, merge(word, first, second))
    assert decode(rows, 0) == words
    if regina_test:
        import regina
        tri = regina.Triangulation3()
        tetrahedra = [tri.newTetrahedron() for _ in range(2*Q)]
        for c, row in enumerate(rows):
            for x, y in enumerate(row):
                tetrahedra[x].join(c, tetrahedra[Q+y], regina.Perm4())
        assert tri.isSphere() and tri.countVertices() == 4
    return rows


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('words', nargs=3)
    parser.add_argument('--regina', action='store_true')
    args = parser.parse_args()
    rows = check(args.words, args.regina)
    print(f'three merge words decoded after physical moves on {2*len(rows[0])} tetrahedra')
