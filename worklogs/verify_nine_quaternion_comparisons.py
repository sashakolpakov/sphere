"""Verify the free quotient table and its binary dependence graph."""

from collections import defaultdict
from itertools import combinations

from verify_three_quaternion_returns import check_rectangles

SQUARES = {
    "AB": ("01", "23"),
    "AC": ("01", "02", "03", "12", "23"),
    "AD": ("01", "03", "12", "13", "23"),
    "BC": ("01", "03", "12", "13", "23"),
    "BD": ("01", "02", "03", "12", "23"),
    "CD": ("03", "12"),
}
RED = "ABCD"
BLUE = "0123"


def square_word(table, rows, cols):
    i, j = map(RED.index, rows)
    u, v = map(BLUE.index, cols)
    return (table[i][u], -table[j][u], table[j][v], -table[i][v])


def cyclic_class(word):
    letters = []
    for x in word:
        if x == 0:
            continue
        if letters and letters[-1] == -x:
            letters.pop()
        else:
            letters.append(x)
    while len(letters) > 1 and letters[0] == -letters[-1]:
        letters = letters[1:-1]
    if not letters:
        return ()
    inverse = [-x for x in reversed(letters)]
    return min(tuple(s[i:] + s[:i]) for s in (letters, inverse)
               for i in range(len(s)))


def binary_rank(words):
    pivots = {}
    for word in words:
        vector = 0
        for x in word:
            if x:
                vector ^= 1 << (abs(x) - 1)
        while vector:
            k = vector.bit_length() - 1
            if k not in pivots:
                pivots[k] = vector
                break
            vector ^= pivots[k]
    return len(pivots)


def check_dependence_graph(squares):
    ends = defaultdict(list)
    for fixed, moving, transpose in ((RED, BLUE, False), (BLUE, RED, True)):
        for pair in combinations(fixed, 2):
            label = "".join(pair)
            for triple in combinations(moving, 3):
                adjacent = [(label, "".join(p)) for p in combinations(triple, 2)]
                if transpose:
                    adjacent = [(v, u) for u, v in adjacent]
                if set(adjacent) <= squares:
                    for e in adjacent:
                        ends[e].append((label, triple))
    assert set(ends) == squares
    graph = defaultdict(set)
    for vertices in ends.values():
        assert len(vertices) == 2
        v, w = vertices
        graph[v].add(w)
        graph[w].add(v)
    assert len(graph) == 16 and all(len(ns) == 3 for ns in graph.values())
    seen = set()
    queue = [next(iter(graph))]
    while queue:
        v = queue.pop()
        if v not in seen:
            seen.add(v)
            queue.extend(graph[v] - seen)
    assert seen == set(graph)


def main():
    check_rectangles()
    squares = {(row, pair) for row, pairs in SQUARES.items() for pair in pairs}
    original = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 4, 5, 6), (0, 7, 8, 9))
    assert binary_rank(square_word(original, *s) for s in squares) == 9
    check_dependence_graph(squares)
    selected = [("AB", "01"), ("AB", "23"), ("AC", "01"),
                ("AC", "02"), ("AD", "01")]
    expected = [(1,), (3, -2), (4,), (5,), (7,)]
    assert [cyclic_class(square_word(original, *s)) for s in selected] == [
        cyclic_class(w) for w in expected]
    quotient = ((0, 0, 0, 0), (0, 0, 1, 1), (0, 0, 0, 2), (0, 0, 3, 4))
    words = {cyclic_class(square_word(quotient, *s)) for s in squares}
    expected = {cyclic_class((i, -j)) for i, j in combinations(range(5), 2)
                if (i, j) != (2, 3)}
    assert words == expected | {()}
    print("24 mother words, rank 9, connected cubic dependence graph, nine quotient comparisons")


if __name__ == "__main__":
    main()
