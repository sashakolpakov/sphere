"""Check signed first-return words and their binary span against the flag tables."""

from itertools import combinations, permutations

from verify_alternating_guard_returns import cycles, rotation
from verify_phase_inflated_height_clocks import restrict


def matchings(sites):
    if not sites:
        yield ()
        return
    first, *rest = sites
    for i, mate in enumerate(rest):
        for tail in matchings(rest[:i] + rest[i + 1:]):
            yield ((first, mate),) + tail


def cyclic(word):
    return min(word[i:] + word[:i] for i in range(len(word)))


def crosses(pair, other):
    a, b = pair
    c, d = other
    return a < c < b < d or c < a < d < b


def span(rows):
    vectors = {0}
    for row in rows:
        vectors |= {row ^ v for v in vectors}
    return vectors


def phase_table(pairs):
    mate = {x: y for a, b in pairs for x, y in ((a, b), (b, a))}
    c = rotation([list(range(4 * len(pairs)))])
    e = {2 * i + phase: 2 * mate[i] + phase for i in mate for phase in (0, 1)}
    a = {c[i]: e[i] for i in c}
    return mate, c, a


def test_subsets(pairs):
    mate, c, a = phase_table(pairs)
    signed = {x: v for j, (p, q) in enumerate(pairs, 1)
              for x, v in ((p, j), (q, -j))}
    h = len(pairs)
    matrix = [sum(1 << j for j, other in enumerate(pairs)
                  if i == j or crosses(pair, other))
              for i, pair in enumerate(pairs)]
    spaces = {}
    for mask in range(1, 1 << h):
        sites = sorted(x for j, pair in enumerate(pairs) if mask >> j & 1 for x in pair)
        q = rotation([sites])
        pred = {v: k for k, v in q.items()}
        ell = {x: pred[mate[q[x]]] for x in sites}
        product = {x: mate[ell[x]] for x in sites}
        odds = {2 * x + 1 for x in sites}
        first_a, first_c = restrict(a, odds), restrict(c, odds)
        assert all(first_a[first_c[2 * x + 1]] == 2 * product[x] + 1 for x in sites)
        words = {}
        rows = []
        for orbit in cycles(product):
            word = tuple(v for x in orbit for v in (signed[x], -signed[q[x]]))
            words[frozenset(orbit)] = cyclic(word)
            vector = 0
            for v in word:
                vector ^= 1 << (abs(v) - 1)
            rows.append(vector)
        for orbit, word in words.items():
            opposite = frozenset(mate[x] for x in orbit)
            assert opposite.isdisjoint(orbit)
            assert words[opposite] == cyclic(tuple(-v for v in reversed(word)))
        kernel = {v for v in range(1 << h) if v & ~mask == 0
                  and all((row & v).bit_count() % 2 == 0 for j, row in enumerate(matrix)
                          if mask >> j & 1)}
        assert span(rows) == kernel
        spaces[mask] = kernel
        if mask == (1 << h) - 1:
            rank = h - (len(kernel).bit_length() - 1)
            assert rank == h + 1 - len(words) // 2
            assert sum(mate[q[x]] != q[mate[x]] for x in sites) <= 4 * (rank - 1)
    for mask, vectors in spaces.items():
        for smaller, other_vectors in spaces.items():
            if smaller & ~mask:
                continue
            for v in vectors:
                image = sum(((row & v).bit_count() % 2) << j for j, row in enumerate(matrix))
                assert all((image & w).bit_count() % 2 == 0 for w in other_vectors)


def test_seams(order):
    h = len(order)
    pairs = [(i, h + order[i]) for i in range(h)]
    _, c, a = phase_table(pairs)
    seam = (0, 2 * h)

    def check(sites, expected):
        active = set(sites) | set(seam)
        first_a, first_c = restrict(a, active), restrict(c, active)
        product = {x: first_a[first_c[x]] for x in active}
        assert {cyclic(tuple(o)) for o in cycles(product)} == set(expected)
        return first_c

    odds = [(2 * p + 1, 2 * q + 1) for p, q in pairs]
    for u, v in odds:
        check([u, v], [seam, (u, v)])
    for (u, v), (s, t) in combinations(odds, 2):
        if v < t:
            f = check([u, v, s, t], [seam, (s, t), (u,), (v,)])
            assert (f[u], f[v]) == (s, t)


if __name__ == "__main__":
    matched = subsets = 0
    for h in range(1, 6):
        for pairs in matchings(list(range(2 * h))):
            test_subsets(pairs)
            matched += 1
            subsets += (1 << h) - 1
    print(f"Verified {subsets} nonempty pair subsets on {matched} matchings.")
    for order in permutations(range(6)):
        test_seams(order)
    print("Verified both seam calculations for every permutation on six pairs.")
