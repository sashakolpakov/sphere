"""Check the complementary planar maps and anonymous registration budgets."""

from itertools import combinations_with_replacement, permutations
from random import Random


def compose(left, right):
    return tuple(left[i] for i in right)


def inverse(p):
    q = [0] * len(p)
    for i, j in enumerate(p):
        q[j] = i
    return tuple(q)


def components(*generators):
    unseen = set(range(len(generators[0])))
    parts = []
    while unseen:
        sites = [unseen.pop()]
        for i in sites:
            for p in generators:
                j = p[i]
                if j in unseen:
                    unseen.remove(j)
                    sites.append(j)
        parts.append(sum(1 << i for i in sites))
    return tuple(parts)


def rank(rows):
    pivots = {}
    for v in rows:
        while v and v.bit_length() in pivots:
            v ^= pivots[v.bit_length()]
        if v:
            pivots[v.bit_length()] = v
    return len(pivots)


def check(h, exhaustive, draws, rng):
    actions = tuple(permutations(range(h)))
    d = tuple((i - 1) % h for i in range(h))
    di = inverse(d)
    cycles = {p: components(p) for p in actions}
    c = {p: len(rows) for p, rows in cycles.items()}
    corners = [(b, compose(di, b)) for b in actions
               if c[b] + c[compose(di, b)] == h + 1]
    cases = hits = 0

    def verify(t, binfo, minfo):
        nonlocal cases, hits
        b, bprime = binfo
        m, mprime = minfo
        td, tb, tm = (compose(t, j) for j in (d, b, m))
        p, q = c[t], c[td]
        genus = (h + 1 - p - q) // 2
        rows = cycles[t] + cycles[td]
        old_rank = p + q - 1
        assert rank(rows) == old_rank
        subs = []
        for page, primal, dual in ((tb, b, bprime), (tm, m, mprime)):
            s = len(components(t, primal))
            ss = len(components(td, dual))
            jump = c[page] - s - ss + 1
            assert rank(rows + cycles[page]) - old_rank == jump
            assert 0 <= jump <= genus
            subs.append((s, ss))
        cases += 1
        if rank(rows + cycles[tb] + cycles[tm]) != h:
            return
        hits += 1
        for page, primal, dual, (s, ss) in zip((tb, tm), (b, m), (bprime, mprime), subs):
            assert p + c[page] + c[primal] == h + 2 * s
            assert q + c[page] + c[dual] == h + 2 * ss
        budgets = []
        for endpoint, left, right, index in ((t, b, m, 0), (td, bprime, mprime, 1)):
            f = len(components(endpoint, left, right))
            nc = len(components(left, right))
            r1 = c[endpoint] - sum(sub[index] for sub in subs) + f
            r2 = nc - f
            assert 0 <= r1 <= c[endpoint] - 1
            other_cycles = q if index == 0 else p
            assert 0 <= r2 <= other_cycles - 1
            budgets.append(r1 + r2)
        conjugate_difference = compose(inverse(b), m)
        assert sum(budgets) == h + c[conjugate_difference] - c[tb] - c[tm]

    if exhaustive:
        for t in actions:
            for pair in combinations_with_replacement(corners, 2):
                verify(t, *pair)
    else:
        for _ in range(draws):
            verify(rng.choice(actions), rng.choice(corners), rng.choice(corners))
    return cases, hits


def main():
    rng = Random(6100041)
    results = [check(h, h <= 5, 1000, rng) for h in range(1, 9)]
    print(f'{sum(c for c, _ in results):,} four-page choices, including '
          f'{sum(c for _, c in results):,} with zero binary homology, passed.')


if __name__ == '__main__':
    main()
