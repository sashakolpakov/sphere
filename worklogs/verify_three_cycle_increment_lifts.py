"""Compile the cyclic increment family and check its unramified three-sheet lift."""

from argparse import ArgumentParser
from collections import Counter
from math import gcd


def cycles(permutation):
    unseen = set(range(len(permutation)))
    result = []
    while unseen:
        site = min(unseen)
        cycle = []
        while site in unseen:
            unseen.remove(site)
            cycle.append(site)
            site = permutation[site]
        result.append(cycle)
    return result


def set_cycle(permutation, cycle):
    for source, target in zip(cycle, cycle[1:] + cycle[:1]):
        permutation[source] = target


def inverse(permutation):
    result = [0] * len(permutation)
    for i, j in enumerate(permutation):
        result[j] = i
    return result


def compile_rows(r, centres):
    if r < 4 or gcd(r, 3) != 1 or len(centres) != r:
        raise ValueError("Use r >= 4 coprime to three and one centre per class")
    m = 3 * r
    s = []
    for i in range(r):
        s.extend((3 * ((i + 1) % r) + 1, 3 * ((i + 1) % r) + 2, 3 * ((i - 2) % r)))
    beta = [3 * ((3 * j) % r) + h for j in range(r) for h in (1, 2, 0)]
    position = {v: i for i, v in enumerate(beta)}
    x, y, potential = [], [], []

    def packet(values, reverse):
        size = len(values)
        start = len(x)
        for j in range(size):
            a = start + (j ^ 1)
            b = start + ((j + (1 if j % 2 else -1)) % size)
            x.append(b if reverse else a)
            y.append(a if reverse else b)
        potential.extend(values)
        return list(range(start, start + size))

    squares = [packet((v % 3, 0, -(v % 3), 0), False) for v in range(m)]
    gates = [[] for _ in s]
    for i, centre in enumerate(centres):
        if centre not in (0, 1, 2):
            raise ValueError("A centre must be one of the three local slots")
        u = 3 * i + centre
        for h in range(3):
            if h == centre:
                continue
            v = 3 * i + h
            a, b, c, d, e, f = packet((u % 3, v % 3, 0, -(s[v] % 3), -(s[u] % 3), 0), True)
            # P-port, U-gap port and Q-port indexed by each end of the edge.
            gates[u].append((v, a, f, e))
            gates[v].append((u, b, c, d))

    for i, ends in enumerate(gates):
        ends.sort(key=lambda item: (position[item[0]] - position[i]) % m)
        assert ends == sorted(ends, key=lambda item: (position[s[item[0]]] - position[s[i]]) % m)

    z = [-1] * len(x)
    for i, ends in enumerate(gates):
        set_cycle(z, [squares[i][0]] + [p for _, p, _, _ in reversed(ends)])
        set_cycle(z, [squares[s[i]][2]] + [q for _, _, _, q in reversed(ends)])
    for hub in cycles(s):
        ports = []
        for i in hub:
            ports.append(squares[i][1])
            ports.extend(u for _, _, u, _ in gates[i])
        set_cycle(z, ports)
    set_cycle(z, [squares[i][3] for i in beta])
    assert sorted(z) == list(range(24 * r))
    assert all((potential[z[i]] - potential[i]) % 3 == 0 for i in range(len(z)))
    return (x, y, z), potential


def three_lift(rows, potential):
    x, y, z = rows
    lifted = []
    for generator, use_voltage in ((x, False), (y, True), (z, False)):
        image = []
        for i, j in enumerate(generator):
            shift = potential[j] - potential[i] if use_voltage else 0
            image.extend(3 * j + (t + shift) % 3 for t in range(3))
        lifted.append(image)
    return lifted


def return_words(rows):
    """Yield one literal directed-edge walk per six-word Schreier return."""
    inverses = [inverse(row) for row in rows]
    for a, b in ((0, None), (1, None), (2, None), (0, 1), (0, 2), (1, 2)):
        first = rows[a] if b is None else [inverses[b][j] for j in rows[a]]
        for cycle in cycles(first):
            edges = []
            for i in cycle:
                edges.append((a, i, 1))
                if b is not None:
                    edges.append((b, first[i], -1))
            yield (a, b, len(cycle)), edges


def schreier_generators(rows):
    n = len(rows[0])
    parent = list(range(n))
    numbers = {}

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, row in enumerate(rows):
        for i, j in enumerate(row):
            u, v = root(i), root(j)
            if u == v:
                numbers[a, i] = len(numbers)
            else:
                parent[u] = v
    assert len(numbers) == 2 * n + 1, "the action must be transitive"
    return numbers


def betti_mod(numbers, returns, prime):
    basis = {}
    for _, edges in returns:
        vector = {}
        for a, i, sign in edges:
            j = numbers.get((a, i))
            if j is not None:
                vector[j] = (vector.get(j, 0) + sign) % prime
        vector = {j: v for j, v in vector.items() if v}
        while vector:
            pivot = max(vector)
            if pivot not in basis:
                scale = pow(vector[pivot], -1, prime)
                basis[pivot] = {j: v * scale % prime for j, v in vector.items()}
                break
            scale = vector[pivot]
            for j, v in basis[pivot].items():
                value = (vector.get(j, 0) - scale * v) % prime
                if value:
                    vector[j] = value
                else:
                    vector.pop(j, None)
    return len(numbers) - len(basis)


def check(r, centres):
    rows, potential = compile_rows(r, centres)
    cover = three_lift(rows, potential)
    parent_returns, child_returns = [list(return_words(rr)) for rr in (rows, cover)]
    # Every parent cycle lifts to three cycles of the original length.
    assert Counter(k for k, _ in child_returns) == Counter(k for k, _ in parent_returns for _ in range(3))
    for row in (rows[0], rows[1]):
        n = len(row)
        euler = len(cycles(row)) + len(cycles(rows[2])) + len(cycles([row[j] for j in rows[2]])) - n
        assert euler == 2 * (r + 1)
    for rr, returns, expected in ((rows, parent_returns, (0, 1)), (cover, child_returns, (0, 0))):
        numbers = schreier_generators(rr)
        assert tuple(betti_mod(numbers, returns, p) for p in (2, 3)) == expected


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("sizes", nargs="*", type=int, default=[4, 5, 7, 8])
    for size in parser.parse_args().sizes:
        for centre in (0, 1, 2):
            check(size, [(i + centre) % 3 for i in range(size)])
        print(f"r={size}: verified three centre patterns on {24 * size} and {72 * size} sheets")
