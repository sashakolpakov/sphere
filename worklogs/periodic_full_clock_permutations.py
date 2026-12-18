"""The two fixed modular permutations in the unrestricted four-family count."""

from collections import Counter

from verify_cycle_restriction_returns import cycles


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def common_full_cycle(u, v):
    """Join u-cycles using the tree factors of a shortest path from u to v."""
    z = list(u)
    predecessors = inverse(z)
    relative = [v[i] for i in predecessors]
    parts = cycles(u)
    forest = list(range(len(parts)))
    weight = [1] * len(parts)
    part = [0] * len(u)
    for k, orbit in enumerate(parts):
        for i in orbit:
            part[i] = k

    def root(i):
        while forest[i] != i:
            forest[i] = forest[forest[i]]
            i = forest[i]
        return i

    for orbit in cycles(relative):
        a = orbit[0]
        for b in orbit[1:]:
            left, right = root(part[a]), root(part[b])
            if left == right:
                continue
            if weight[left] < weight[right]:
                left, right = right, left
            forest[right] = left
            weight[left] += weight[right]
            x, y = predecessors[a], predecessors[b]
            z[x], z[y] = b, a
            predecessors[a], predecessors[b] = y, x
    assert len(cycles(z)) == 1
    return z


def fixed_pair(n):
    """Return (u,v) on 0,...,432n+5, with forward clock i -> i+1."""
    if n < 1:
        raise ValueError("input size must be positive")
    length = 72*n
    triples = [(0, 2, 1), (length, length+1, length+2)]
    for j in range(length):
        triples.extend([(j, j+1, j+3), (j, j+3, j+2)])

    # A dart (a,b) belongs to exactly one cyclically ordered triple (a,b,c).
    # The modular moves are the previous dart of that triple and reversal.
    previous = {}
    for a, b, c in triples:
        previous[a, b] = (c, a)
        previous[b, c] = (a, b)
        previous[c, a] = (b, c)
    darts = sorted(previous)
    index = {dart: i for i, dart in enumerate(darts)}
    u = [index[previous[dart]] for dart in darts]
    v = [index[b, a] for a, b in darts]
    s = inverse(common_full_cycle(u, v))
    order = cycles(s)[0]
    labels = inverse(order)
    return tuple(labels[u[i]] for i in order), tuple(labels[v[i]] for i in order)


def verify(n):
    u, v = fixed_pair(n)
    degree = 432*n + 6
    assert len(u) == len(v) == degree
    for p, width in ((u, 3), (v, 2)):
        assert all(len(orbit) == width for orbit in cycles(p))
        ps = [(j+1) % degree for j in p]
        assert len(cycles(ps)) + len(cycles(p)) == degree + 1
    mixed = [v[j] for j in u]
    assert Counter(map(len, cycles(mixed))) == {3: 2, 4: 2, 5: 2, 6: 72*n-3}


if __name__ == "__main__":
    for n in [1, 2, 7]:
        verify(n)
    print("Fixed modular pairs verified at degrees 438, 870 and 3030.")
