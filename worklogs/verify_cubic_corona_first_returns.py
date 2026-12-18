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


def check_local_stars(edges):
    r = 1 + max(u for u, _ in edges)
    s = 1 + max(v for _, v in edges)
    m = len(edges)
    h = m + r
    n = h + s
    u_stars = [[i for i, edge in enumerate(edges) if edge[0] == u] + [m + u] for u in range(r)]
    v_stars = [[h + v] + [i for i, edge in enumerate(edges) if edge[1] == v] for v in range(s)]
    u = cyclic_perm(u_stars, n)
    v = cyclic_perm(v_stars, n)
    # Relabel A as the initial run so the independent first-return routine can be reused.
    def on_leaves(perm):
        renamed = [(perm[(i + h) % n] - h) % n for i in range(n)]
        return first_return(renamed, s)

    choices = []
    for star in u_stars:
        local_u = [u[i] for i in star]
        rank = {j: k for k, j in enumerate(star)}
        local_u = [rank[i] for i in local_u]
        local = []
        for f in permutations(range(len(star))):
            if len(cycles(f)) + len(cycles(after(local_u, f))) == len(star) + 1:
                local.append([star[i] for i in f])
        choices.append(local)
    count = 0
    for images in product(*choices):
        f = list(range(n))
        for star, image in zip(u_stars, images):
            for i, j in zip(star, image):
                f[i] = j
        d = on_leaves(after(v, f))
        e = on_leaves(after(v, after(f, u)))
        assert len(cycles(d)) + len(cycles(e)) == s + len(set(labels(d, e)))
        for beta in permutations(range(s)):
            t = f[:h] + [h + v for v in beta]
            vt = after(v, t)
            assert on_leaves(t) == list(beta) == on_leaves(after(u, t))
            assert on_leaves(vt) == after(d, beta)
            assert on_leaves(after(u, vt)) == after(e, beta)
            count += 1
    mixed = 0
    rng = Random(40531)
    samples = permutations(range(h)) if h < 8 else (rng.sample(range(h), h) for _ in range(12000))
    for image in samples:
        fu = after(image, u[:h])
        o = len(set(labels(image, u[:h])))
        if len(cycles(image)) + len(cycles(fu)) + r != h + 2 * o:
            continue
        f = list(image) + list(range(h, n))
        d = on_leaves(after(v, f))
        e = on_leaves(after(v, after(f, u)))
        rank = s + len(set(labels(d, e))) - len(cycles(d)) - len(cycles(e))
        assert rank <= 2 * (r - o)
        mixed += int(r > o)
    return count, mixed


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
    examples = (
        ((0, 0), (1, 0), (1, 1), (2, 1), (2, 2)),
        ((0, 0), (0, 1), (0, 2), (0, 3)),
        ((0, 0), (1, 0), (2, 0), (3, 0), (1, 1), (1, 2)),
    )
    runs = [check_local_stars(edges) for edges in examples]
    local = sum(count for count, _ in runs)
    mixed = sum(count for _, count in runs)
    print(f'{local} local-star registrations checked against the three literal leaf returns')
    print(f'{mixed} mixed-star permutations checked against the cycle-rank bound')


if __name__ == '__main__':
    main()
