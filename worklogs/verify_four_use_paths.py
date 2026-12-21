"""Exhaust local cycle turns and compare path consistency with brute force."""

from collections import Counter
from itertools import combinations, permutations, product

from verify_opposite_return_cuts import no_k4

states = range(3)
perms = tuple(permutations(states))
stats = Counter()


def groups(names):
    first, *others = names
    for partner in others:
        yield {x: int(x not in (first, partner)) for x in names}


def local(loads):
    # Label each individual turn by one unique number.
    ports = [[] for _ in loads]
    arcs = []
    for i, j in combinations(range(3), 2):
        k = 3 - i - j
        for _ in range((loads[i] + loads[j] - loads[k]) // 2):
            ports[i].append(len(arcs))
            ports[j].append(len(arcs))
            arcs.append((i, j))
    assert list(map(len, ports)) == list(loads)
    options = [list(groups(r)) if len(r) == 4 else [dict.fromkeys(r, 0)] for r in ports]
    for sel in product(*options):
        links = [((i, sel[i][k]), (j, sel[j][k])) for k, (i, j) in enumerate(arcs)]
        omit = set()
        if loads in ((4, 4, 4), (4, 3, 3)):
            for i, v in enumerate(loads):
                if v < 4:
                    continue
                neighbors = {(sel[i][a], sum(arcs[a]) - i) for a in ports[i]}
                if len(neighbors) > 2:
                    omit.add(i)
        if loads in ((4, 4, 0), (4, 4, 2)):
            common = set(ports[0]) & set(ports[1])
            if len({sel[0][a] ^ sel[1][a] for a in common}) > 1:
                omit.add(0)
        for i, v in enumerate(loads):
            if v == 4 and i not in omit:
                links.append(((i, 0), (i, 1)))
        no_k4(links)
        stats["local"] += 1
        stats["repairs"] += len(omit)


def walk(path):
    n = len(path)

    def image(x):
        for g in path:
            x = g[x]
        return x

    for a, b in product((None, 0, 1, 2), repeat=2):
        cost = int(None not in (a, b) and image(a) != b)
        exact = min(
            (a is not None and w[0] != a)
            + (b is not None and w[-1] != b)
            + sum(w[i + 1] != g[w[i]] for i, g in enumerate(path))
            for w in product(states, repeat=n + 1)
        )
        assert exact == cost
        stats["paths"] += 1
    if n >= 2:
        cost = int(all(image(i) != i for i in states))
        exact = min(
            sum(w[(i + 1) % n] != g[w[i]] for i, g in enumerate(path))
            for w in product(states, repeat=n)
        )
        assert exact == cost
        stats["cycles"] += 1


def main():
    for x, y, z in product(range(5), repeat=3):
        if x >= y >= z and x <= y + z and (x + y + z) % 2 == 0:
            local((x, y, z))
    for n in range(4):
        for path in product(perms, repeat=n):
            walk(path)
    print(stats)


if __name__ == "__main__":
    main()
