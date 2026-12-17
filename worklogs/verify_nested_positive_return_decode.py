"""Decode planted cyclic return intervals, without their raw lengths or discovery order."""

from itertools import permutations
from random import Random


def cycles(p):
    seen = set()
    words = []
    for i in range(len(p)):
        if i in seen:
            continue
        word = []
        while i not in seen:
            seen.add(i)
            word.append(i)
            i = p[i]
        words.append(word)
    return words


def inverse(p):
    result = [0] * len(p)
    for i, j in enumerate(p):
        result[j] = i
    return result


def certificates(p, t, v, rng):
    n = len(p)
    u = [t, [v[j] for j in t]]
    blocks = cycles(p)
    known = set()
    seeds = {}
    witnesses = {}
    intervals = []
    while len(known) < n:
        options = []
        for name, block in enumerate(blocks):
            if block[0] in known:
                continue
            for a in block:
                for family, perm in enumerate(u):
                    edges = {a}
                    j = perm[a]
                    while j in known:
                        edges.add(j)
                        j = perm[j]
                    if j in block:
                        options.append((name, family, a, j, edges))
        if options:
            name, family, a, b, edges = rng.choice(options)
            children = [c for c_fam, c in intervals if c_fam == family and c < edges]
            maximal = [c for c in children if not any(c < d for d in children)]
            k = len(edges) - sum(len(c) - 1 for c in maximal)
            witnesses[name] = (family, a, b, k)
            intervals.append((family, edges))
        else:
            name = rng.choice([j for j, block in enumerate(blocks) if block[0] not in known])
            a = blocks[name][0]
            seeds[name] = (a, t[a])
        known.update(blocks[name])
    assert sum(row[-1] for row in witnesses.values()) <= 2 * n + len(blocks)
    return seeds, witnesses, sum(len(edges) for _, edges in intervals)


def decode(p, q, v, seeds, witnesses):
    n = len(p)
    t = [-1] * n
    u_inv = [[-1] * n for _ in range(2)]
    jump = [{}, {}]

    def assign(i, j):
        while t[i] < 0:
            t[i] = j
            u_inv[0][j] = i
            u_inv[1][v[j]] = i
            i, j = p[i], q[j]
        assert t[i] == j

    v_inv = inverse(v)
    for start, destination in seeds.values():
        assign(start, destination)
    remaining = dict(reversed(list(witnesses.items())))
    while remaining:
        for name, (family, a, b, k) in list(remaining.items()):
            i = b
            for _ in range(k - 1):
                i = jump[family].get(i, u_inv[family][i])
                if i < 0:
                    break
            if i >= 0:
                assign(a, i if family == 0 else v_inv[i])
                jump[family][b] = a
                del remaining[name]
                break
        else:
            raise AssertionError('no certificate could be decoded')
    return t


def check(p, t, rng):
    n = len(p)
    v = [inverse(p)[(i + 1) % n] for i in range(n)]
    q, t_inv = [0] * n, inverse(t)
    for j in range(n):
        q[j] = t[p[t_inv[j]]]
    seeds, witnesses, _ = certificates(p, t, v, rng)
    assert decode(p, q, v, seeds, witnesses) == list(t)


def deep_nested_example(k):
    # A path through nested pairs, with the other permutation arbitrary.
    n = 2 * k
    p = list(reversed(range(n)))
    t = [(i + 1) % n for i in range(n)]
    q = [t[p[(i - 1) % n]] for i in range(n)]
    v = [p[(i + 1) % n] for i in range(n)]
    witnesses = {i: (0, i, n - 1 - i, 1 if i == k-1 else 3) for i in reversed(range(k))}
    assert decode(p, q, v, {}, witnesses) == t
    return k*k, sum(row[-1] for row in witnesses.values())


if __name__ == '__main__':
    rng = Random(18494)
    for n in range(1, 6):
        count = 0
        for p in permutations(range(n)):
            for t in permutations(range(n)):
                check(p, t, rng)
                count += 1
        print(f'{n} sites: {count} resolutions')
    for n in range(6, 25):
        for _ in range(40):
            check(rng.sample(range(n), n), rng.sample(range(n), n), rng)
    print('100 nested blocks: raw and recorded lengths', deep_nested_example(100))
