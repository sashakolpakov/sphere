"""Recover a cubic endpoint reading from the reduced height indices and the physical arrows."""

from itertools import combinations, permutations

from verify_canonical_partial_clock import record


def build(roles, sigma, tau):
    m = len(sigma)
    starts = {r: [s for s, role in enumerate(roles) if role == r] for r in 'abg'}
    where = {s: (r, i) for r in 'abg' for i, s in enumerate(starts[r])}
    n = len(roles)
    t = [(s + 1) % n for s in range(n)]
    f = list(range(n))
    for i in range(m):
        a, b, g = (starts[r][j] for r, j in zip('abg', (i, sigma[i], tau[i])))
        f[a], f[b], f[g] = b, g, a
    slots = [None] * n
    active = set(starts['a'] + starts['b'])
    for s in range(n):
        if s in active:
            r, j = where[f[s]]
            slots[s] = ('A' if r == 'b' else 'D', j)
        else:
            slots[s] = ('G', where[s][1])
    edges = {slots[f[s]]: slots[t[s]] for s in active}
    mu = []
    for s in starts['b']:
        while roles[s] == 'b':
            s = t[s]
        mu.append(where[s][1] if roles[s] == 'a' else None)
    return edges, [mu[j] for j in sigma], record(t, f, active)[1]


def decode(roles, edges, lam):
    starts = {r: [s for s, role in enumerate(roles) if role == r] for r in 'abg'}
    where = {s: (r, i) for r in 'abg' for i, s in enumerate(starts[r])}
    pred = {target: source for source, target in edges.items()}
    sigma, tau = [[None] * len(lam) for _ in range(2)]
    n = len(roles)
    for step in range(1, n + 1):
        pos = (starts['g'][0] - step) % n
        if roles[pos] != 'a':
            continue
        i = where[pos][1]
        s = (pos + 1) % n
        run = 0
        while roles[s] == 'b':
            s = (s + 1) % n
            run += 1
        terminal, j = where[s]
        end = ('G', j) if terminal == 'g' else ('A', sigma[j])
        for _ in range(run):
            kind, j = pred[end]
            assert kind == 'G'
            end = ('D', j)
        kind, tau[i] = pred[end]
        assert kind == 'D'
        end = edges['G', tau[i]]
        run = 1
        while end[0] == 'D':
            end = edges['G', end[1]]
            run += 1
        s = starts['g'][end[1]] if end[0] == 'G' else starts['a'][lam[i]]
        r, sigma[i] = where[(s - run) % n]
        assert r == 'b'
    return tuple(sigma), tuple(tau)


if __name__ == '__main__':
    tested = 0
    for m in (1, 2, 3):
        points = set(range(3 * m))
        for active_a in combinations(sorted(points), m):
            for active_b in combinations(sorted(points - set(active_a)), m):
                roles = ['a' if s in active_a else 'b' if s in active_b else 'g' for s in sorted(points)]
                for sigma in permutations(range(m)):
                    for tau in permutations(range(m)):
                        edges, lam, _ = build(roles, sigma, tau)
                        assert decode(roles, edges, lam) == (sigma, tau)
                        tested += 1
    base = 'aabgggbab'
    for copies in (1, 2, 7, 21):
        # Put the cut after guard 5. The index lists, including the permutation
        # names, change under this rotation, so construct the replicated f first.
        order = [6, 7, 8, 0, 1, 2, 3, 4, 5]
        roles = ''.join(base[s] for s in order) * copies
        a_names = [2, 0, 1]
        b_names = [1, 2, 0]
        sigma = tuple(3 * j + b_names.index((1, 0, 2)[i]) for j in range(copies) for i in a_names)
        tau = tuple(3 * j + i for j in range(copies) for i in a_names)
        edges, lam, planar = build(roles, sigma, tau)
        assert planar and decode(roles, edges, lam) == (sigma, tau)
    print(f'Recovered both registrations in all {tested:,} numbered packets through three triples.')
    print('Verified the physical page and decoder for 1, 2, 7 and 21 copies of the cancellation example.')
