"""Verify the fixed simple patch and its word and phase substitutions."""

from collections import deque
from random import Random

from verify_schreier_fibre_forests import cycles, inv, reduce_word


def grid():
    black = [(a, b) for a in range(4) for b in range(6) if (a + b) % 2 == 0]
    white = [(a, b) for a in range(4) for b in range(6) if (a + b) % 2]
    rows = [[] for _ in range(4)]
    for a, b in black:
        neighbours = (
            ((a + (-1) ** a) % 4, b),
            ((a - (-1) ** a) % 4, b),
            (a, (b + (-1) ** b) % 6),
            (a, (b - (-1) ** b) % 6),
        )
        for row, v in zip(rows, neighbours):
            row.append(white.index(v))
    return rows


def join(old, b, patch, w):
    n = len(old[0])
    kept = [j for j in range(len(patch[0])) if j != w]
    renumber = {j: n + i for i, j in enumerate(kept)}
    return [
        [v for i, v in enumerate(p) if i != b]
        + [p[b] if v == w else renumber[v] for v in q]
        for p, q in zip(old, patch)
    ]


def clock(table):
    n = len(table[0])
    back = inv(table[0])
    return [((j + 1) % 3) * n + back[k] for j in range(3) for k in table[j + 1]]


def simple(table):
    return all(len(set(images)) == 4 for images in zip(*table))


def faces(table):
    n = len(table[0])
    for c in range(4):
        for d in range(c + 1, 4):
            back = inv(table[d])
            step = [back[k] for k in table[c]]
            for cyc in cycles(step):
                yield [
                    a
                    for i in cyc
                    for a in (1 + c * n + i, -(1 + d * n + step[i]))
                ]


def cyclic_reduce(word):
    word = reduce_word(word)
    while len(word) > 1 and word[0] == -word[-1]:
        word = word[1:-1]
    return word


def check_patch(patch):
    n = len(patch[0])
    assert n == 23 and simple(patch)
    w = 0
    origin = inv(patch[0])[w]
    back = inv(patch[0])
    states = set()
    lengths = []
    for j in range(3):
        i, phase, length = origin, j, 0
        while True:
            assert (i, phase) not in states
            states.add((i, phase))
            length += 1
            target = patch[phase + 1][i]
            if target == w:
                break
            i, phase = back[target], (phase + 1) % 3
        assert phase == j
        lengths.append(length)
    assert len(states) == 3 * n and lengths == [10, 19, 40]

    adj = [[] for _ in range(2 * n)]
    deleted = set()
    for colour, row in enumerate(patch):
        for i, j in enumerate(row):
            edge = 1 + colour * n + i
            if j == w:
                deleted.add(edge)
            else:
                adj[i].append((n + j, edge))
                adj[n + j].append((i, edge))
    reached, tree, queue = {0}, set(), deque([0])
    while queue:
        i = queue.popleft()
        for j, edge in adj[i]:
            if j not in reached:
                reached.add(j)
                tree.add(edge)
                queue.append(j)
    assert len(reached) == 45
    rows = [
        cyclic_reduce(a for a in word if abs(a) not in tree)
        for word in faces(patch)
        if not deleted.intersection(map(abs, word))
    ]
    assert len(rows) == 56
    certificate = (
        7, 4, 10, 2, 5, 9, 6, 8, 11, 17, 33, 27, 41, 25, 31, 34, 28, 26, 29, 21,
        18, 35, 23, 20, 19, 22, 46, 40, 43, 42, 39, 74, 13, 36, 16, 45, 75, 80,
        85, 14, 37, 60, 91, 89,
    )
    assert set(certificate) == set(range(1, 4 * n + 1)) - tree - deleted
    for edge in certificate:
        assert any(len(word) == 1 and abs(word[0]) == edge for word in rows)
        rows = [cyclic_reduce(a for a in word if abs(a) != edge) for word in rows]
    assert not any(rows)


def cyclic_origin(word):
    word = tuple(word)
    return min(word[j:] + word[:j] for j in range(len(word)))


def check_substitution(old, b, patch):
    n = len(old[0])
    fine = join(old, b, patch, 0)
    m = len(fine[0])
    old_black = [i for i in range(n) if i != b] + [b] * len(patch[0])
    attachment = n - 1 + inv(patch[0])[0]
    embedded = [
        j * m + (attachment if i == b else i - int(i > b))
        for j in range(3) for i in range(n)
    ]
    target = set(embedded)
    fine_clock = clock(fine)
    assert {len(c) for c in cycles(fine_clock) if not target.intersection(c)} == set()
    for i, successor in enumerate(clock(old)):
        k = fine_clock[embedded[i]]
        while k not in target:
            k = fine_clock[k]
        assert k == embedded[successor]
    projections = []
    for word in faces(fine):
        projected = []
        for a in word:
            colour, source = divmod(abs(a) - 1, m)
            if fine[colour][source] < n:
                edge = 1 + n * colour + old_black[source]
                projected.append(edge if a > 0 else -edge)
        if projected:
            projections.append(cyclic_origin(projected))
    assert sorted(projections) == sorted(cyclic_origin(word) for word in faces(old))
    assert all(len({row[i] for row in fine}) == 4 for i in range(n - 1, m))


def main():
    g = grid()
    patch = join(g, 0, g, 0)
    check_patch(patch)
    rng = Random(90341)
    for n in (1, 2, 3, 4, 6, 9):
        for _ in range(15):
            table = [rng.sample(range(n), n) for _ in range(4)]
            check_substitution(table, rng.randrange(n), patch)
    print("Verified the 44 singleton eliminations and all phase paths.")
    print("Projected every face and clock first return through 90 substitutions.")


if __name__ == "__main__":
    main()
