"""Compare actual lifted K3,3 square words with the two cubic rotations."""

from itertools import combinations
from random import Random


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def cyclic_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == -letter:
            stack.pop()
        elif letter:
            stack.append(letter)
    while len(stack) >= 2 and stack[0] == -stack[-1]:
        stack = stack[1:-1]
    if not stack:
        return ()
    return min(tuple(w[j:] + w[:j]) for w in (stack, [-x for x in reversed(stack)])
               for j in range(len(w)))


def first_words(starts, step):
    words = []
    unseen = set(starts)
    while unseen:
        i = next(iter(unseen))
        word = []
        while i in unseen:
            unseen.remove(i)
            i, letters = step(i)
            word.extend(letters)
        words.append(cyclic_word(word))
    return words


def verify(g, special):
    n = len(g[0][0])
    back = [[inverse(p) for p in row] for row in g]

    def edge(i, j, x):
        return 1 + n * (3 * i + j) + x

    squares = []
    for i, k in combinations(range(3), 2):
        for j, l in combinations(range(3), 2):
            def square(x):
                y = back[k][j][g[i][j][x]]
                z = back[i][l][g[k][l][y]]
                return z, (edge(i,j,x), -edge(k,j,y), edge(k,l,y), -edge(i,l,z))
            squares.extend(first_words(range(n), square))

    def around_chamber(site):
        i, j, x = site
        letters = []
        # Right turn, left turn, right turn, left turn in path order.
        for di, dj in ((-1, 0), (0, -1), (1, 0), (0, 1)):
            letters.append(edge(i,j,x) if di else -edge(i,j,x))
            if di:
                y = g[i][j][x]
                i = (i + di) % 3
                x = back[i][j][y]
            else:
                j = (j + dj) % 3
        return (i, j, x), letters

    all_edges = [(i,j,x) for i in range(3) for j in range(3) for x in range(n)]
    assert sorted(first_words(all_edges, around_chamber)) == sorted(squares)
    if not special:
        return

    # Collapse the normalized tree and identify the duplicate a arrows.
    def project(letter):
        index, x = divmod(abs(letter)-1, n)
        i, j = divmod(index, 3)
        if not i or not j:
            return 0
        colour = 1 if i == 1 else j + 1
        return (1 if letter > 0 else -1) * (1 + (colour-1)*n + x)

    projected = {cyclic_word([project(e) for e in s]) for s in squares}
    four = [list(range(n)), g[1][1], g[2][1], g[2][2]]
    inverses = list(map(inverse, four))
    expected = set()
    for a, b in combinations(range(4), 2):
        def compare(x):
            z = inverses[b][four[a][x]]
            return z, (1 + (a-1)*n + x if a else 0, -(1 + (b-1)*n + z))
        expected.update(first_words(range(n), compare))
    assert projected - {()} == expected - {()}


if __name__ == "__main__":
    rng = Random(32587)
    for n in range(1, 9):
        for _ in range(10):
            g = [[rng.sample(range(n), n) for _ in range(3)] for _ in range(3)]
            verify(g, False)
            for i in range(3):
                g[i][0] = g[0][i] = list(range(n))
            g[1][2] = g[1][1]
            verify(g, True)
    print("160 voltage tables agree on cyclic words, including 80 four-colour specializations.")
