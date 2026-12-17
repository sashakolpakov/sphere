"""Check the explicit two alternating matchings and the four kinds of links."""

from itertools import permutations


def rotations(block_permutation, width):
    groups = len(block_permutation)
    size = groups * width
    if size < 3 or width < 1 or sorted(block_permutation) != list(range(groups)):
        raise ValueError("a block permutation on at least three total sites is required")
    landing = [
        width * block_permutation[i // width] + i % width for i in range(size)
    ]
    origin = [0] * size
    for i, j in enumerate(landing):
        origin[j] = i

    def p(i, corner):
        return 8 * (i % size) + corner

    def r(i, corner):
        return p(i, corner) + 4

    def q(i, corner):
        return 8 * size + 4 * i + corner

    a = []
    b = []
    for square in range(3 * size):
        a.extend(4 * square + j for j in (1, 0, 3, 2))
        b.extend(4 * square + j for j in (3, 2, 1, 0))
    c = list(range(12 * size))

    def install(walk):
        for first, second in zip(walk, walk[1:] + walk[:1]):
            c[first] = second

    install([slot for i in range(size) for slot in (p(i, 0), r(i, 0))])
    for i in range(size):
        install([p(i, 3), q(i, 0), r(i, 3)])
        install([p(i, 2), p(i, 1), r(i - 1, 1), r(i - 1, 2), q(origin[i], 2)])
    for start in range(0, size, width):
        install([q(i, 3) for i in reversed(range(start, start + width))])
    return a, b, c


def cycles(p):
    used = set()
    representatives = []
    for s in range(len(p)):
        if s in used:
            continue
        representatives.append(s)
        while s not in used:
            used.add(s)
            s = p[s]
    return representatives


def link_genera(f, g):
    """Euler characteristic per transitive component of two named rotations."""
    n = len(f)
    inverse = [0] * n
    for i, j in enumerate(f):
        inverse[j] = i
    h = [inverse[j] for j in g]
    orbit = [-1] * n
    chi = []
    for i in range(n):
        if orbit[i] >= 0:
            continue
        component = len(chi)
        pending = [i]
        orbit[i] = component
        for s in pending:
            for t in (f[s], g[s]):
                if orbit[t] < 0:
                    orbit[t] = component
                    pending.append(t)
        chi.append(-len(pending))
    for permutation in (f, g, h):
        for s in cycles(permutation):
            chi[orbit[s]] += 1
    assert all(x <= 2 and x % 2 == 0 for x in chi)
    return sorted((2 - x) // 2 for x in chi)


def check(p, width):
    a, b, c = rotations(p, width)
    size = len(p) * width
    assert link_genera(a, b) == [0] * (3 * size)
    assert link_genera(a, c) == [0]
    assert link_genera(b, c) == [0] * (size + 1)
    assert link_genera([a[z] for z in b], [a[z] for z in c]) == [0] * size + [len(p)]


if __name__ == "__main__":
    count = 0
    for groups in range(1, 7):
        for width in (1, 2, 3):
            if groups * width < 3:
                continue
            for p in permutations(range(groups)):
                check(p, width)
                count += 1
    print(f"Checked all four link families on {count} native tables.")
