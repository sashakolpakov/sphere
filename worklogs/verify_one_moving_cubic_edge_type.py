"""Compare signed cubic circuit readings to the three turns on the recovered graph."""

from collections import Counter
from random import Random

from verify_cubic_four_copies import turn
from verify_positive_tree_branch_extension import cycles, inverse


def cyclic_word(word):
    return min(tuple(word[i:] + word[:i]) for i in range(len(word)))


def from_cover(x, y, marked):
    return tuple(
        2 * p[i] + (e ^ marked[p[i]])
        for i in range(len(x))
        for e, p in enumerate((x, y))
    )


def from_graph(tau, j):
    n = len(j)
    prev = inverse(tau)
    colour = [-1] * n
    for v in range(n):
        if colour[v] >= 0:
            continue
        colour[v] = 0
        todo = [v]
        while todo:
            a = todo.pop()
            for b in (j[a], prev[j[tau[a]]]):
                if colour[b] < 0:
                    colour[b] = 1 - colour[a]
                    todo.append(b)
                assert colour[b] != colour[a]
    names = {v: i for i, v in enumerate(v for v in range(n) if v < j[v])}
    sheet = [names[min(v, j[v])] for v in range(n)]
    p = [[-1] * (n // 2) for _ in range(2)]
    marked = [False] * (n // 2)
    for v in range(n):
        p[colour[v]][sheet[v]] = sheet[tau[v]]
        marked[sheet[v]] = colour[v] ^ colour[prev[v]]
    got = from_cover(*p, marked)
    rename = [2 * sheet[v] + colour[v] for v in range(n)]
    assert all(got[rename[v]] == rename[tau[v]] for v in range(n))
    assert all(rename[v] ^ 1 == rename[j[v]] for v in range(n))
    return p[0], p[1], marked


def check(x, y, marked):
    n = len(x)
    p = (tuple(range(n)), x, y)
    rev = [inverse(a) for a in p]
    tau = from_cover(x, y, marked)
    prev = inverse(tau)

    def edge(v):
        return (v // 2 + 1) * (1 if v % 2 == 0 else -1)

    def move(state):
        sheet, local = divmod(state, 24)
        h, slot = divmod(local, 4)
        shore, col = divmod(h, 3)
        target = (rev if shore else p)[col][sheet]
        param = 2 if col == 0 and not marked[sheet] else 0
        h1, z = turn(3 * (1 - shore) + col, (param - slot) % 4)
        return 24 * target + 4 * h1 + z

    readings = Counter()
    for w in cycles(tuple(move(s) for s in range(24 * n))):
        if w[0] % 2 != (w[0] // 12) % 2:
            continue
        steps = []
        for state in w:
            sheet, local = divmod(state, 24)
            shore, col = divmod(local // 4, 3)
            if col == 0:
                continue
            start = rev[col][sheet] if shore else sheet
            u = 2 * start + col - 1
            arrow = (u, tau[u])
            steps.append(arrow[::-1] if shore else arrow)
        word = []
        for (_, v), (next_v, _) in zip(steps, steps[1:] + steps[:1]):
            assert v // 2 == next_v // 2
            if next_v != v:
                word.append(edge(v))
        if word:
            readings[cyclic_word(word)] += 1

    dest, triples = [], []
    for v in range(2 * n):
        word = []
        for rotation in (prev, tau, prev):
            v = rotation[v]
            word.append(edge(v))
            v ^= 1
        dest.append(v)
        triples.append(word)
    expect = Counter(
        cyclic_word([a for v in w for a in triples[v]]) for w in cycles(dest)
    )
    assert readings == expect


def main():
    rng = Random(15302)
    count = 0
    for n in range(1, 20):
        names = list(range(n))
        for scenario in range(24):
            x = rng.sample(names, n) if scenario % 3 else names.copy()
            y = rng.sample(names, n) if scenario % 4 else x.copy()
            marks = [rng.randrange(2) for _ in names]
            check(x, y, marks)
            darts = rng.sample(range(2 * n), 2 * n)
            j = [-1] * (2 * n)
            for a, b in zip(darts[::2], darts[1::2]):
                j[a], j[b] = b, a
            tau = rng.sample(darts, 2 * n)
            check(*from_graph(tau, j))
            count += 2
    print(
        f"Verified {count} exact circuit systems, including loops and coincident images."
    )


if __name__ == "__main__":
    main()
