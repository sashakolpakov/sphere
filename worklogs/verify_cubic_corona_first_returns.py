"""Check both induced permutations, the cyclic intervals, and native characters."""

from itertools import permutations, product
from random import Random


def cycles(p):
    unseen = set(p)
    result = []
    while unseen:
        i = min(unseen)
        word = []
        while i in unseen:
            unseen.remove(i)
            word.append(i)
            i = p[i]
        result.append(word)
    return result


def cyclic_perm(order, n):
    result = list(range(n))
    for word in order:
        for i, j in zip(word, word[1:] + word[:1]):
            result[i] = j
    return result


def after(p, q):
    return [p[i] for i in q]


def first_return(p, h):
    result = []
    for i in range(h):
        j = p[i]
        while j >= h:
            j = p[j]
        result.append(j)
    return result


def labels(u, d):
    names = list(range(len(u)))
    for i in range(len(u)):
        for j in (u[i], d[i]):
            a, b = names[i], names[j]
            if a != b:
                names = [a if name == b else name for name in names]
    return names


def verify(stars, beta, cuts, h, targets, u):
    s = len(stars)
    n = h + s
    assert sorted(targets) == sorted(set(range(n)) - {row[k] for row, k in zip(stars, cuts)})
    t = list(targets) + [stars[j][cuts[j]] for j in beta]
    v = cyclic_perm(stars, n)
    rows = [t, after(u, t), after(v, t), after(u, after(v, t))]
    f, uf, g, ug = [first_return(row, h) for row in rows]
    assert uf == after(u, f) and ug == after(u, g)
    arms = []
    mixed = 0
    for orbit in cycles(beta):
        left = [i for j in reversed(orbit) for i in stars[j][1:cuts[j] + 1]]
        right = [i for j in orbit for i in stars[j][cuts[j] + 1:]]
        arms.extend([left, right])
        if left and right and all(cuts[j] in (0, len(stars[j]) - 1) for j in orbit):
            mixed += 1
            character = [0] * n
            for j in orbit:
                character[h + j] = int(cuts[beta[j]] > 0) - int(cuts[j] > 0)
            assert max(character) == 1
            assert all(sum(character[i] for i in word) == 0 for row in rows for word in cycles(row))
    d = cyclic_perm(arms, h)
    assert after(d, f) == g
    component = labels(u[:h], d)
    for row in rows:
        for word in cycles(row):
            # Delete the A letters and check that the remaining potential word telescopes.
            sites = [i for i in word if i < h]
            for i, j in zip(sites, sites[1:] + sites[:1]):
                assert component[f[i]] == component[j]
    return mixed


def main():
    rng = Random(170731)
    count = mixed_count = 0
    for sizes in ((1, 1), (2, 1), (1, 1, 1), (1, 2, 2, 1)):
        s = len(sizes)
        h = 1 + sum(sizes)  # Also keep one singleton of V in H.
        n = h + s
        stars = []
        start = 0
        for j, size in enumerate(sizes):
            stars.append([h + j, *range(start, start + size)])
            start += size
        for beta in permutations(range(s)):
            for cuts in product(*(range(size + 1) for size in sizes)):
                free = sorted(set(range(n)) - {row[k] for row, k in zip(stars, cuts)})
                samples = permutations(free) if h <= 4 else [rng.sample(free, h) for _ in range(3)]
                for registration in samples:
                    u = rng.sample(range(h), h) + list(range(h, n))
                    mixed_count += verify(stars, beta, cuts, h, registration, u)
                    count += 1
    assert mixed_count > 0
    print(f'{count} registrations checked, including {mixed_count} mixed cycles')


if __name__ == '__main__':
    main()
