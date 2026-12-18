"""Verify the five-phase identity words, free eliminations, decoder and native tables."""

from verify_double_colour_black_splices import triangulation
from verify_rectangle_return_group import doubled, filled_group
from verify_three_and_four_block_triads import walk
from verify_two_cyclic_return_splittings import after, components

FRAMES = (
    (0, 1, 2, 3, 4, 5),
    (2, 0, 1, 5, 4, 3),
    (0, 3, 4, 5, 1, 2),
    (2, 3, 1, 4, 5, 0),
    (0, 4, 2, 1, 3, 5),
)
TREE = {1, 4, 7, 8, 10, 13, 14, 19, 20}
PIVOTS = (
    (9, 29), (12, 17), (3, 16), (17, 6), (23, 24), (10, 5), (14, 3),
    (15, 12), (5, 15), (18, 9), (6, 18), (22, 28), (11, 11), (4, 23),
    (16, 27), (21, 30), (8, 25), (2, 26), (13, 2),
)


def local(turn):
    return [6*j + frame[(i // 3)*3 + turn[i % 3]]
            for j, frame in enumerate(FRAMES) for i in map(frame.index, range(6))]


def invert(word):
    return [-i for i in reversed(word)]


def reduce_word(word):
    result = []
    for i in word:
        if result and result[-1] == -i:
            result.pop()
        else:
            result.append(i)
    return result


def evaluate(word, images):
    return reduce_word(i for j in word for i in
                       (images[j] if j > 0 else invert(images[-j])))


def certificate():
    p = [(i+6) % 30 for i in range(30)]
    r, t = local((1, 0, 2)), local((2, 1, 0))
    triad = [2*j + frame.index(i)//3 for j, frame in enumerate(FRAMES) for i in range(6)]
    reached = {0}
    for _ in range(9):
        for e in TREE:
            ends = {triad[e-1], triad[p[e-1]]}
            if ends & reached:
                reached |= ends
    assert len(reached) == 10
    rows = []
    for move in (list(range(30)), r, t, after(r, t)):
        step = after(move, p)
        for i in range(6):
            row = []
            j = i
            for _ in range(5):
                row.append(j+1)
                j = step[j]
            assert j == i
            rows.append(row)
    images = {e: [] if e in TREE else [e] for e in range(1, 31)}
    for index, pivot in PIVOTS:
        word = evaluate(rows[index], images)
        while word and word[0] == -word[-1]:
            word = word[1:-1]
        assert sum(abs(j) == pivot for j in word) == 1
        pos = next(j for j, letter in enumerate(word) if abs(letter) == pivot)
        rest = word[pos+1:] + word[:pos]
        replacement = rest if word[pos] < 0 else invert(rest)
        change = {e: [e] for e in images}
        change[pivot] = replacement
        images = {e: evaluate(w, change) for e, w in images.items()}
    assert {abs(i) for word in images.values() for i in word} == {21, 22}
    residual = {k: evaluate(w, images) for k, w in enumerate(rows)}
    assert {k: w for k, w in residual.items() if w} == {
        0: [-21], 1: [-21, 22, 21, -22, 21], 7: [-21, 22, 21, -22],
        19: [-21, 22, 21], 20: [-22],
    }
    return images, r, t


def check(l, m, expected, sphere):
    images, r, t = certificate()
    n = len(l)
    p = []
    for i in range(30):
        word = [j//abs(j)*(abs(j)-20) for j in images[i+1]]
        p.extend(n*((i+6) % 30) + target for target in walk((l, m), word))
    r, t = ([n*j+i for j in perm for i in range(n)] for perm in (r, t))
    # Replace the reference P by PT and exchange the roles of R and S.
    a, b, c = after(p, t), after(t, after(r, t)), r
    size = len(a)
    assert len(components(a, b, c)) == 1
    assert walk([a], [1]*5) == list(range(size))
    assert all(a[i]//(6*n) == (i//(6*n)+1) % 5 for i in range(size))
    colors = [(r[i] == i, t[i] == i) for i in range(size)]
    for _ in range(3):
        step = [(colors[i], colors[p[i]], colors[r[i]], colors[t[i]]) for i in range(size)]
        colors = [step.index(value) for value in step]
    assert colors == [n*(i//n) for i in range(size)]
    assert [[p[n*edge+i] % n for i in range(n)] for edge in (20, 21)] == [l, m]
    x, y = after(a, b), after(a, after(b, after(c, b)))
    assert x == after(p, after(r, t)) and y == p
    unit = list(range(size))
    swap = doubled(unit, unit, True)
    alpha, beta = doubled(x, b, True), doubled(c, y, True)
    last = after(swap, alpha)
    tri = triangulation([list(range(2*size)), swap, beta, last])
    assert tri.size() == 120*n and tri.isSphere() == sphere
    native = filled_group(dict(a=swap, b=beta, c=last), ('a', 'b', 'c', 'bA', 'cA', 'cB'))
    pure = filled_group(dict(l=l, m=m), ('l', 'm', 'lmLM'))
    assert str(pure.abelianisation()) == expected
    assert native.abelianisation() == pure.abelianisation()
    if sphere:
        native.simplify()
        assert native.countGenerators() == 0


if __name__ == '__main__':
    check([0], [0], '0', True)
    check([1, 0, 2], [2, 1, 0], '0', True)
    check([1, 2, 0], [1, 2, 0], 'Z_3', False)
    print('Verified 19 free eliminations, all 24 returns, the inverse and three face tables.')
