"""Check all native short words and the forest in the staggered power-cell chart."""

from itertools import product
from random import Random

from verify_alternating_guard_returns import variable
from verify_phase_inflated_height_clocks import matchings


def verify(mate, other, k, power, style):
    m = len(mate)
    n = k * m
    c = [(j + 1) % n for j in range(n)]
    order = [mate] * k
    if power:
        assert k == 4
        order = [mate, mate, other, other]
    a = [k * order[((j-1) % n) % k][((j-1) % n) // k] + ((j-1) % k) for j in range(n)]
    if power:
        output = [other[mate[i]] for i in range(m)]
        pi = list(range(n))
        for i, t in enumerate(output):
            pi[4*i+1], pi[4*t+3] = 4*t+3, 4*i+1
    else:
        pi = [j if j % 2 == 0 else k * (j // k) + (j % k + 2) % k for j in range(n)]

    def transport(role, j):
        return role, {'a': a, 'c': c, 'x': pi}[role][j] if role in 'acx' else j

    def raw(phase):
        return {p: transport(*q) for j in range(n) for p, q in variable(j, phase).items()}

    def at(table, start):
        row = [start]
        while table[row[-1]] != start:
            row.append(table[row[-1]])
        return row

    b, h1, h2 = (raw(phase) for phase in ('B', 'H1', 'H2'))
    for i in range(m):
        for u in range(1, k - 1, 2):
            j = k * i + u
            t = pi[j]
            s = a[t]
            assert pi[s] == s and a[s] == j
            assert at(b, ('a', j)) == [('a', j), ('d', j), ('x', t),
                                         ('a', s), ('d', s), ('x', s)]
            assert at(h2, ('a', j)) == [('a', j), ('x', t), ('d', t),
                                         ('a', s), ('x', s), ('d', s)]
        for u in range(0, k, 2):
            j = k * i + u
            assert at(h1, ('d', j)) == [('d', j), ('x', j)]
    if not power:
        return

    omitted = {0}
    edges = []
    rng = Random(style)
    for i in range(m):
        j, s = 4*i+1, 4*mate[i]+2
        t = pi[j]
        omitted.add(s if (style == 1 or style == 2 and rng.randrange(2)) else j)
        pin = t if rng.randrange(2) else j
        pred = ('d', pi[pin])
        assert h1[pred] == ('x', pin)
        assert at(h1, ('d', j)) == [('d', j), ('x', t), ('d', t), ('x', j)]
        edges.append((j, t))
    for j in range(n):
        if j in omitted:
            continue
        pred = a.index(j)
        assert b['x', pred] == ('a', j)
        edges.append((pred, j))
    assert len(edges) == n-1
    graph = [set() for j in range(n)]
    for j, t in edges:
        graph[j].add(t)
        graph[t].add(j)
    seen = {0}
    stack = [0]
    while stack:
        nxt = graph[stack.pop()] - seen
        stack.extend(nxt)
        seen.update(nxt)
    assert len(seen) == n

    h3 = {p: transport(*q) for j in range(n)
          for p, q in variable(j, 'H3' if j % 4 in (1, 2) else 'H2').items()}
    for i in range(m):
        start = 4*i+1
        row = at(h3, ('a', start))
        assert [j for role, j in row if role == 'y'] == [start, 4*mate[i]+1]
        assert len(row) == 10


if __name__ == '__main__':
    count = 0
    for m in (2, 4, 6):
        patterns = list(matchings(list(range(m))))
        for mate in patterns:
            for k in (4, 6, 8):
                verify(mate, mate, k, False, 0)
                count += 1
        for mate, other, style in product(patterns, patterns, (0,1,2)):
            verify(mate, other, 4, True, style)
            count += 1
    print(f'{count} checks of early height words, owner rows and station forests')
