"""Check the rotated blue substitutions and the ordinary wreath action on paths."""

from random import Random

from verify_alternating_paired_products import back, read
from verify_positive_three_letter_return import inv
from verify_two_block_orders import build, circle, diagram, nc, paths, reduce


def check(order, mode, rng):
    d, links = diagram(len(order), order, mode)
    assert nc(circle(d, order), links)
    tab, e = paths(d, links)
    line, p, roles, letters, pos = build(d, order, tab, e)
    path = {j: [None] * k for j, k in e.items()}
    for (i, t), (j, k, sign) in tab.items():
        path[j][k - 1] = i * sign
    z = {}
    for j in pos.values():
        z["w", j] = -j - 1
        z["q", j] = j + 1
    for (i, t), (j, k, sign) in tab.items():
        y = abs(letters["I", i, t])
        z["B", j, k] = -y
        z["J", j, k] = y
    vals = {}
    for t, i in z.items():
        if i < 0:
            continue
        assert roles[t] == "q"
        a, b = line.index(p[t]), line.index(p[p[p[t]]])
        vals[i] = reduce(
            [
                z[x]
                for x in (line + line)[a + 1 : b + (len(line) if a > b else 0)]
                if x in z
            ]
        )
    for i in d:
        assert vals[pos[i] + 1] == [-pos[-i] - 1]
        r = vals[pos[-i] + 1]
        assert r[-1] == -pos[i] - 1
        assert r[:-1] == [z["J", i, k] for k in reversed(range(1, e[i] + 1))]
        subs = reduce([v for t in r[:-1] for v in vals[t]])
        assert subs == reduce(
            [(1 if a > 0 else -1) * (pos[-abs(a)] + 1) for a in reversed(path[i])]
        )

    size = 4
    pi = {i: tuple(rng.sample(range(size), size)) for i in d}
    labels = {i: [rng.randrange(6) for _ in range(size)] for i in d}
    choices = {}
    for a, b in links.items():
        if a not in choices:
            choices[a] = tuple(rng.sample(range(size), size))
            choices[b] = inv(choices[a])
    # Isolate the algebra of the lifts. These random permutations need not
    # give a noncrossing lifted matching.
    lifted = {}
    for x, y in links.items():
        for s, t in enumerate(choices[x]):
            lifted[x, s] = y, t
    step = {}
    for i, t in tab:
        for s, u in enumerate(pi[i]):
            a, b = (("E", i, t), s), (("I", i, t), u)
            step[a] = b, labels[i][s]
            step[b] = a, back[labels[i][s]]
    for j in d:
        for start in range(size):
            x, s = ("L", j), start
            word = []
            for edge in path[j]:
                s = choices[x][s]
                x = links[x]
                i = abs(edge)
                if edge > 0:
                    word.append(labels[i][s])
                    s = pi[i][s]
                else:
                    s = inv(pi[i])[s]
                    word.append(back[labels[i][s]])
                x = ("I" if edge > 0 else "E", i, x[2])
            s = choices[x][s]
            k = lifted[("L", j), start]
            result = 0
            while k in step:
                k, v = step[k]
                result = read([result, v])
                k = lifted[k]
            assert k == (("R", j), s) and result == read(word)


def check_chain(b):
    # Name each loop by the two port numbers it exchanges.
    from verify_two_block_orders import connect, cycles, successor

    link = {}
    blocks = []
    for j in range(b):
        connect(link, (j, 0), (j, 3))
        connect(link, (j, 6), (j, 7))
    for side, start, width in ((0, 0, 3), (1, 3, 5)):
        for j in range(b) if not side else reversed(range(b)):
            k = j + (1 if (j - side) % 2 == 0 else -1)
            if not 0 <= k < b:
                k = j
            connect(link, (j, start + 1), (k, start + 2))
            row = [(j, start + r) for r in range(width)]
            if k != j:
                cut = (1 if k < j else 0) if not side else (3 if k < j else 1)
                row = row[cut:] + row[:cut]
            blocks.append(row)
    order = [t for row in blocks for t in row]
    assert nc(order, link)
    r = {a: b for row in blocks for a, b in successor(row).items()}
    marks = [row[0] for row in blocks]
    d = {a: r[link[a]] for a in order}
    circuit = next(row for row in cycles(d) if marks[0] in row)
    visit = [u for u in circuit if u in set(marks)]
    assert successor(visit) == successor(marks[::-1])
    for t in order:
        assert d[t][1] == d[(0, t[1])][1]
    for side in [0, 1]:
        if len({u for j, u in marks if (u >= 3) == side}) == 1:
            assert len({u for j, u in marks if (u >= 3) != side}) == b


def main():
    for b in [1, 2, 3, 4, 5, 12, 51, 100]:
        check_chain(b)
    rng = Random(180252)
    for m in (2, 4, 6):
        keys = list(range(1, m + 1))
        check(keys, 0, rng)
        check(keys[::-1], 1, rng)
        check(rng.sample(keys, m), 2, rng)
    print(
        "Verified moving cuts, reversed path products and arbitrary sheet transports with noncommuting labels."
    )


if __name__ == "__main__":
    main()
